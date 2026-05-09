# S-Core 사이트 크롤러

`https://s-core.co.kr/` 의 콘텐츠를 SPA 렌더링까지 포함해서 마크다운으로 저장하기 위한 Playwright 기반 크롤러입니다.

## 설치

```bash
cd scraper
pip install -r requirements.txt
playwright install chromium
```

## 사용법

### 1. 큐레이션된 URL 목록으로 크롤 (권장 시작점)

```bash
# 한국어 메뉴 구조 (이미 일부는 ../content/kr 에 저장됨)
python crawl.py --urls urls_kr.txt --out ../content/kr --lang ko --skip-existing

# 영어 메뉴 구조
python crawl.py --urls urls_en.txt --out ../content/en --lang en --skip-existing
```

`--skip-existing` 옵션을 켜면, 이미 Cowork 세션에서 직접 저장된 md 파일은 건너뜁니다.

### 2. sitemap 전체 크롤 (전체 페이지 + 인사이트/뉴스룸/IR 등)

```bash
# 한국어 전체 (인사이트, 뉴스룸, IR, OS/DBMS/MW/CloudNative 글 포함)
python crawl.py --sitemap https://s-core.co.kr/wp-sitemap.xml \
                --out ../content/kr --lang ko --include-posts --rate 1.5

# 영어 전체
python crawl.py --sitemap https://s-core.co.kr/en/wp-sitemap.xml \
                --out ../content/en --lang en --include-posts --rate 1.5
```

### 3. 디버깅(브라우저 보면서)

```bash
python crawl.py --urls urls_kr.txt --out ../content/kr --no-headless --rate 0.5
```

## 출력 구조

URL 경로 그대로 디렉토리 트리로 저장됩니다.
예: `https://s-core.co.kr/sw-technology-service/오픈소스-sw/dbms_2026/`
→ `content/kr/sw-technology-service/오픈소스-sw/dbms-2026.md`

각 md 파일은 다음 frontmatter로 시작합니다:

```yaml
---
title: ...
url: https://s-core.co.kr/...
lang: ko
crawled_at: 2026-MM-DD
---
```

## 주의사항

- 사이트 정책에 따라 `--rate` 옵션으로 적절한 간격(권장 1~2초)을 두고 크롤하세요.
- WordPress sitemap에는 메일링/insight_email 게시물 수천 건이 포함되어 있습니다. 일반적으로 `--include-posts` 없이도 메인 콘텐츠 트리는 충분히 잡힙니다.
- Cowork 세션에서 사람이 직접 정리한 페이지(현재 `../content/` 아래)는 마크다운 형식이 더 정돈되어 있습니다. 자동 크롤 결과는 raw 텍스트에 가깝습니다 — 필요한 경우 수동 정리한 파일은 그대로 두고 새 페이지만 추가하는 것을 권장합니다 (`--skip-existing`).
