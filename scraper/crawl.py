"""
S-Core 사이트 크롤러 (Playwright 기반 SPA 크롤링)

이 사이트는 SPA + 워드프레스 구조이므로, 정적 HTTP fetch로는 본문이 비어 있음.
브라우저 렌더링이 필요하므로 Playwright를 사용.

사용 방법:
    1. pip install playwright beautifulsoup4 lxml
    2. playwright install chromium
    3. python crawl.py --urls urls_kr.txt --out ../content/kr
       python crawl.py --urls urls_en.txt --out ../content/en
       python crawl.py --sitemap https://s-core.co.kr/wp-sitemap.xml --out ../content/kr   # 전체 자동 추출

옵션:
    --headless / --no-headless  : 브라우저 표시 여부 (기본 headless)
    --rate N                    : 페이지당 요청 사이 대기 (초). 서버 예의 차원에서 권장 1~2초
    --skip-existing             : 이미 저장된 md 파일은 다시 받지 않음 (재실행 시 빠름)
    --include-posts             : sitemap에서 인사이트/뉴스룸 등 글 컨텐츠도 함께 크롤링
"""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse, unquote
from typing import Iterable

try:
    from playwright.async_api import async_playwright, TimeoutError as PWTimeout
except ImportError:
    sys.stderr.write("playwright 미설치. 'pip install playwright' 후 'playwright install chromium' 실행하세요.\n")
    raise

try:
    import httpx  # for fetching sitemaps
except ImportError:
    httpx = None  # optional


SITE_HOST = "s-core.co.kr"


# ----------------------- URL 수집 -----------------------

async def fetch_sitemap_urls(sitemap_url: str, include_posts: bool) -> list[str]:
    """Sitemap 인덱스를 읽고 page 콘텐츠 위주의 URL 목록을 반환."""
    if httpx is None:
        raise RuntimeError("httpx가 필요합니다. pip install httpx")
    urls: list[str] = []
    async with httpx.AsyncClient(headers={"User-Agent": "Mozilla/5.0"}, timeout=20) as client:
        idx = (await client.get(sitemap_url)).text
        # 자식 sitemap URL들 추출
        children = re.findall(r"<loc>(.*?)</loc>", idx)
        for child in children:
            # 옵션: 인사이트/뉴스룸/메일링/IR 등을 포함할지
            slug = child.lower()
            if not include_posts and any(t in slug for t in (
                "post_insight", "post_newsroom", "post_recruitment",
                "post_ir", "post_mailing", "insight_email",
                "post_os-", "post_dbms-", "post_middleware-", "post_cloudnative-",
            )):
                continue
            try:
                child_xml = (await client.get(child)).text
            except Exception as e:
                print(f"[WARN] sitemap fetch fail: {child} ({e})")
                continue
            urls.extend(re.findall(r"<loc>(.*?)</loc>", child_xml))
    # 중복 제거 + 호스트 필터
    seen: set[str] = set()
    cleaned: list[str] = []
    for u in urls:
        if SITE_HOST not in u:
            continue
        if u in seen:
            continue
        seen.add(u)
        cleaned.append(u)
    return cleaned


def load_url_file(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")]


# ----------------------- URL → 파일 경로 -----------------------

SLUG_RE = re.compile(r"[^a-z0-9가-힣\-_]+")


def slugify_segment(seg: str) -> str:
    s = unquote(seg).strip().lower()
    s = SLUG_RE.sub("-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s or "index"


def url_to_path(out_dir: Path, url: str) -> Path:
    """URL을 디렉토리 트리로 변환. 마지막 세그먼트가 비어있으면 _index.md."""
    p = urlparse(url)
    parts = [seg for seg in p.path.split("/") if seg]
    # /en/ 접두사 제거 (호출자가 이미 lang 폴더로 분리한 가정)
    if parts and parts[0] == "en":
        parts = parts[1:]
    if not parts:
        return out_dir / "_home.md"
    *dirs, last = parts
    fname = slugify_segment(last) + ".md"
    if not last or last in ("",):
        fname = "_index.md"
    return out_dir.joinpath(*[slugify_segment(d) for d in dirs]) / fname


# ----------------------- 추출 로직 -----------------------

EXTRACT_JS = r"""
() => {
  // article 우선, 없으면 main, body
  const root = document.querySelector('article') || document.querySelector('main') || document.body;
  if (!root) return { title: document.title || '', text: '' };

  // 텍스트 노드 walker로 깨끗하게 추출
  const out = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    const t = (n.textContent || '').trim();
    if (t.length > 1) out.push(t);
  }

  // 헤더/네비/푸터 제거 (대부분 텍스트가 너무 짧거나 공통)
  return {
    title: document.title || '',
    url: location.href,
    text: out.join('\n'),
  };
};
""".strip()


def to_md(meta: dict, lang: str, source_url: str) -> str:
    title = (meta.get("title") or "").replace("에스코어 | ", "").replace("S-CORE | ", "").strip()
    body = (meta.get("text") or "").strip()

    fm_lines = [
        "---",
        f"title: {title}",
        f"url: {source_url}",
        f"lang: {lang}",
        f"crawled_at: {time.strftime('%Y-%m-%d')}",
        "---",
        "",
    ]
    return "\n".join(fm_lines) + f"# {title}\n\n" + body + "\n"


# ----------------------- 메인 크롤 -----------------------

async def crawl(urls: Iterable[str], out_dir: Path, lang: str, headless: bool, rate: float, skip_existing: bool):
    out_dir.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=headless)
        ctx = await browser.new_context(user_agent=(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ))
        page = await ctx.new_page()

        ok = 0
        fail = 0
        for i, url in enumerate(urls, 1):
            target = url_to_path(out_dir, url)
            if skip_existing and target.exists():
                print(f"[SKIP] {target.relative_to(out_dir)}")
                continue
            try:
                await page.goto(url, wait_until="networkidle", timeout=30_000)
                # 추가 안정화: 본문 컨테이너 대기
                try:
                    await page.wait_for_selector("article, main", timeout=8_000)
                except PWTimeout:
                    pass
                meta = await page.evaluate(EXTRACT_JS)
                md = to_md(meta, lang=lang, source_url=url)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(md, encoding="utf-8")
                print(f"[{i:3d}] OK {target.relative_to(out_dir)}")
                ok += 1
            except Exception as e:
                print(f"[{i:3d}] FAIL {url} → {e}")
                fail += 1
            await asyncio.sleep(rate)

        await browser.close()
        print(f"\nDone. ok={ok} fail={fail} dir={out_dir}")


# ----------------------- CLI -----------------------

def main():
    ap = argparse.ArgumentParser(description="S-Core SPA crawler")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--urls", help="줄바꿈 분리 URL 파일")
    src.add_argument("--sitemap", help="sitemap 인덱스 URL (예: https://s-core.co.kr/wp-sitemap.xml)")
    ap.add_argument("--out", required=True, help="출력 디렉토리 (예: ../content/kr)")
    ap.add_argument("--lang", default="ko", help="ko 또는 en")
    ap.add_argument("--headless", dest="headless", action="store_true", default=True)
    ap.add_argument("--no-headless", dest="headless", action="store_false")
    ap.add_argument("--rate", type=float, default=1.0, help="페이지당 대기 (초)")
    ap.add_argument("--skip-existing", action="store_true", help="이미 저장된 md는 건너뜀")
    ap.add_argument("--include-posts", action="store_true",
                    help="sitemap 모드에서 인사이트/뉴스룸/IR 등 글 컨텐츠 포함")
    args = ap.parse_args()

    if args.urls:
        urls = load_url_file(Path(args.urls))
    else:
        urls = asyncio.run(fetch_sitemap_urls(args.sitemap, include_posts=args.include_posts))
        # /en/ 자동 분리: lang 옵션으로 필터
        urls = [u for u in urls if (("/en/" in u) == (args.lang == "en"))]

    print(f"Crawling {len(urls)} URLs into {args.out}")
    asyncio.run(crawl(
        urls=urls,
        out_dir=Path(args.out),
        lang=args.lang,
        headless=args.headless,
        rate=args.rate,
        skip_existing=args.skip_existing,
    ))


if __name__ == "__main__":
    main()
