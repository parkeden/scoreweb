# S-Core 콘텐츠 트리 (s-core.co.kr 크롤링 결과)

`https://s-core.co.kr/` 의 사이트 구조와 본문을 마크다운으로 정리한 저장소입니다.

이 저장소는 두 가지 용도를 위해 만들어졌습니다:
1. **웹페이지 재구축 프로젝트의 입력 데이터** — 정돈된 구조의 콘텐츠 트리
2. **LLM Wiki** — 챗봇/검색 RAG 등에 인덱싱할 수 있는 깔끔한 텍스트 코퍼스

## 폴더 구조

```
.
├── content/
│   ├── kr/             # 한국어 페이지 (메뉴 구조 그대로)
│   └── en/             # 영어 페이지 (핵심 페이지만 선별)
└── scraper/
    ├── crawl.py        # Playwright 기반 SPA 크롤러
    ├── requirements.txt
    ├── urls_kr.txt     # 큐레이션된 한국어 URL 목록 (~70개)
    ├── urls_en.txt     # 큐레이션된 영어 URL 목록 (~46개)
    └── README.md       # 크롤러 사용법
```

## 콘텐츠 트리 (한국어, content/kr)

### 홈
- [_home.md](content/kr/_home.md) — 메인 페이지

### 회사정보 (company/)
- [s-core.md](content/kr/company/s-core.md) — 회사 개요 / 사업영역 / 주요 고객사
- [ceo.md](content/kr/company/ceo.md) — CEO 인사말 (대표이사 김장현)
- [history.md](content/kr/company/history.md) — 연혁 (2000~2025)
- [contact-us.md](content/kr/company/contact-us.md) — 연락처
- **leadership/**
  - [management-consulting.md](content/kr/company/leadership/management-consulting.md) — 매니지먼트 컨설팅 리더
  - [sw-technology-service.md](content/kr/company/leadership/sw-technology-service.md) — SW 테크놀로지 서비스 리더
  - [open-source-sw.md](content/kr/company/leadership/open-source-sw.md) — 오픈소스 SW 서비스 리더
  - [strategic-marketing.md](content/kr/company/leadership/strategic-marketing.md) — 전략마케팅 리더

### 매니지먼트 컨설팅 (management-consulting/)

**Data Consulting**
- [_index.md](content/kr/management-consulting/data-consulting/_index.md)
- [standard-information.md](content/kr/management-consulting/data-consulting/standard-information.md) — 기준정보 체계 (MDM·DQM)
- [data-based-innovation.md](content/kr/management-consulting/data-consulting/data-based-innovation.md) — 데이터 기반 혁신 (ODM)
- [data-governance.md](content/kr/management-consulting/data-consulting/data-governance.md) — 데이터 거버넌스

**Digital Process Optimization**
- [_index.md](content/kr/management-consulting/digital-process-optimization/_index.md)
- [intelligent-finance.md](content/kr/management-consulting/digital-process-optimization/intelligent-finance.md)
- [smart-factory-transformation.md](content/kr/management-consulting/digital-process-optimization/smart-factory-transformation.md)

**Digital Marketing Consulting**
- [_index.md](content/kr/management-consulting/digital-marketing-consulting/_index.md)
- [customer-experience.md](content/kr/management-consulting/digital-marketing-consulting/customer-experience.md)
- [consumer-insights-with-ai.md](content/kr/management-consulting/digital-marketing-consulting/consumer-insights-with-ai.md)
- [direct-to-customer-solution.md](content/kr/management-consulting/digital-marketing-consulting/direct-to-customer-solution.md)
- [integrated-digital-campaign.md](content/kr/management-consulting/digital-marketing-consulting/integrated-digital-campaign.md)

**Generative AI 플랫폼**
- [_index.md](content/kr/management-consulting/generative-ai-platform/_index.md)
- [ai-ready-data-platform.md](content/kr/management-consulting/generative-ai-platform/ai-ready-data-platform.md)
- [ai-powered-devops.md](content/kr/management-consulting/generative-ai-platform/ai-powered-devops.md)

### 소프트웨어 테크놀로지 서비스 (sw-technology-service/)

**AI Transformation 컨설팅**
- [_index.md](content/kr/sw-technology-service/ai-transformation-consulting/_index.md)
- [ax-capability-strategy.md](content/kr/sw-technology-service/ai-transformation-consulting/ax-capability-strategy.md) — AX 역량 진단 및 전략 수립
- [ai-governance-operating-model.md](content/kr/sw-technology-service/ai-transformation-consulting/ai-governance-operating-model.md) — AI 거버넌스 및 운영모델 혁신
- [vertical-agent-solution.md](content/kr/sw-technology-service/ai-transformation-consulting/vertical-agent-solution.md) — Vertical Agent/Solution 구축 지원

**Cloud Platform**
- [_index.md](content/kr/sw-technology-service/cloud-platform/_index.md)
- [cloud-management-platform.md](content/kr/sw-technology-service/cloud-platform/cloud-management-platform.md) — CMP
- [on-premise-cloud.md](content/kr/sw-technology-service/cloud-platform/on-premise-cloud.md) — On-Premise Cloud (IaaS·PaaS)

**Data Platform**
- [_index.md](content/kr/sw-technology-service/data-platform/_index.md)
- [mydata-platform.md](content/kr/sw-technology-service/data-platform/mydata-platform.md) — iMDP™
- [large-mail-processing.md](content/kr/sw-technology-service/data-platform/large-mail-processing.md) — 월 8억건 메시징 + CDC

**Dev Platform (개발 플랫폼)**
- [_index.md](content/kr/sw-technology-service/dev-platform/_index.md)
- [internal-developer-platform.md](content/kr/sw-technology-service/dev-platform/internal-developer-platform.md) — IDP
- [web-editor-cafenote.md](content/kr/sw-technology-service/dev-platform/web-editor-cafenote.md) — CafeNote®
- [deepscan-js-quality.md](content/kr/sw-technology-service/dev-platform/deepscan-js-quality.md) — DeepScan®

**오픈소스 오퍼링 (Open Source Offering)**
- [_index.md](content/kr/sw-technology-service/open-source-offering/_index.md)
- [os.md](content/kr/sw-technology-service/open-source-offering/os.md) — RHEL / Rocky / Alma
- [dbms.md](content/kr/sw-technology-service/open-source-offering/dbms.md) — EDB / MySQL / MariaDB
- [middleware.md](content/kr/sw-technology-service/open-source-offering/middleware.md) — JBoss / Tomcat / WildFly / Spring Boot
- [cloud.md](content/kr/sw-technology-service/open-source-offering/cloud.md) — OpenShift / Kubernetes / Redis / Kafka / DevOps
- [ai.md](content/kr/sw-technology-service/open-source-offering/ai.md) — Red Hat AI / Elastic Stack / RAG
- [governance.md](content/kr/sw-technology-service/open-source-offering/governance.md) — SCA/SBOM (Sonatype, FOSSID, Snyk, Clarity)

**오픈소스 전문서비스 (Open Source Pro Service)**
- [_index.md](content/kr/sw-technology-service/open-source-pro-service/_index.md)
- [consulting.md](content/kr/sw-technology-service/open-source-pro-service/consulting.md) — 오픈소스 컨설팅
- [license.md](content/kr/sw-technology-service/open-source-pro-service/license.md) — 라이선스(Subscription)
- [technical-service.md](content/kr/sw-technology-service/open-source-pro-service/technical-service.md) — Carepack + 온라인 통합지원
- [transition-build.md](content/kr/sw-technology-service/open-source-pro-service/transition-build.md) — 전환·구축
- [governance-service.md](content/kr/sw-technology-service/open-source-pro-service/governance-service.md) — 거버넌스 서비스

### Careers
- [career.md](content/kr/careers/career.md) — 직무 소개 및 채용 절차
- [people-culture.md](content/kr/careers/people-culture.md) — 기업문화 및 복리후생

### 기타 (etc/)
- [legal-notice.md](content/kr/etc/legal-notice.md) — 법적공지
- [oss-policy.md](content/kr/etc/oss-policy.md) — 오픈소스 정책 (ISO/IEC 5230, 18974)

## 콘텐츠 트리 (영어, content/en — 일부)

- [_home.md](content/en/_home.md) — Home
- [company/s-core.md](content/en/company/s-core.md) — Company Overview
- [company/contact-us.md](content/en/company/contact-us.md) — Contact

> 영어 사이트 전체(46개 페이지)는 `scraper/crawl.py`로 자동 추출 가능합니다.

## 미수록 / 참고

이번 세션에서는 메뉴 구조 위주 핵심 페이지만 정리되었습니다. 다음 콘텐츠는 `scraper/crawl.py` 로 추가 수집하실 수 있습니다:

- **/insight/** — 인사이트 아티클 (수십 건 이상)
- **/newsroom/** — 뉴스룸 보도자료
- **/etc/ir/** 및 IR 게시물
- **/docs/os, /docs/dbms, /docs/middleware, /docs/cloud-native** — 기술 자료
- **개별 OSS 카테고리 글 (post_os, post_dbms, post_middleware, post_cloudnative)**
- 영어 사이트 나머지 페이지

크롤러 사용법은 [scraper/README.md](scraper/README.md) 참고.

## 데이터 활용 팁

### 웹페이지 재구축용
- 각 md 파일의 frontmatter `url`이 원본 URL
- frontmatter `section`으로 카테고리 분류
- frontmatter `slug`로 URL slug 매핑
- 이미지·아이콘은 별도 추출 필요 (현재는 텍스트만 정리됨)

### LLM Wiki / RAG용
- 메뉴 구조에 따라 폴더가 잡혀 있어 청크 분할 시 컨텍스트 보존이 쉬움
- 각 페이지가 일관된 구조 (제목 → Why We Do → 제공 서비스 → 특장점 → 고객 사례)
- 임베딩 시 frontmatter는 메타데이터로, 본문(`#` 이하)을 청크로 사용 권장

## 출처

- 모든 콘텐츠의 저작권은 에스코어㈜ (S-Core Co., Ltd.)에 있습니다.
- 본 정리본은 사이트 분석/연구 목적으로 작성된 가공 데이터입니다.
- 원본: https://s-core.co.kr/ (KR), https://s-core.co.kr/en/ (EN)
- 크롤링 일자: 2026-05-09
