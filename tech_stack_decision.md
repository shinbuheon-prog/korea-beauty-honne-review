# 기술 스택 결정서 — 韓国美容 本音レビュー Platform

> **목적**: 12개월 個人 1명 개발 + B 부문 D-2 응모 (winner⑦ Members Helpdesk 패턴 모방) 의 기술 스택 확정
> **결정자**: 본인 (シン・ブホン)
> **다음 단계 의존성**: #4 (GitHub 리포) + #11 (MVP 골격) + #12 (Bedrock 통합) 의 전제

---

## 0. 평가 기준 (B 부문 D-2 요건)

| 기준 | 가중치 | 측정 |
|---|---|---|
| 個人 1명 12개월 운영 가능성 | ★★★ | 학습 곡선 + 보일러플레이트 양 |
| Claude Code 호환성 | ★★★ | 학습 데이터 풍부도 + AI 생성률 90% 목표 |
| 공개 데모 + Basic 인증 + 모크 로그인 | ★★ | Middleware 같은 1 줄 패턴 |
| git log 통계 추적 용이 | ★★ | Monorepo 단순성 + CI 친화 |
| 라이센스 費 최소 (SaaS 대체 메시지의 진정성) | ★★★ | 무료 티어 / 사용량 과금 |
| 일본어 + 한국어 동시 처리 | ★★ | i18n + AI 다국어 |
| Winner⑦ 패턴 일치도 (자기 회사 표준 스택) | ★★ | AWS / Bedrock 활용 |

---

## 1. 결정 가설

> **Next.js 14 (App Router) + Vercel + Supabase (Postgres + Auth + Storage) + Bedrock (Claude Haiku) + GitHub Actions**

---

## 2. 컴포넌트별 결정과 근거

### 2.1 프론트엔드: Next.js 14 (App Router) — 채택

| 대안 | 채택? | 근거 |
|---|---|---|
| **Next.js 14 App Router** | ✓ | App Router 안정성 / Vercel 1-click 배포 / C-1 명세와 일치 |
| SvelteKit | ✗ | Claude Code 호환성 △ / 보일러플레이트 적으나 학습 데이터 부족 |
| Astro | ✗ | 정적 사이트 中心 / 인터랙티브 부족 |
| Remix | ✗ | Vercel 친화도 △ |

**결정 근거**:
- C-1 구현 명세와 동일한 Next.js 14.x 로 버전 고정
- Server Components 로 Bedrock 호출의 키 노출 위험 0
- App Router 의 layout / loading / error 컴포넌트가 個人 개발에 친화

### 2.2 호스팅: Vercel — 채택

| 대안 | 채택? | 근거 |
|---|---|---|
| **Vercel** | ✓ | Next.js Native / Middleware 1줄 Basic 인증 / 무료 티어 100GB |
| AWS Amplify | ✗ | 클메 표준이지만 個人 운영 학습 비용 ↑ |
| Cloudflare Pages | ✗ | Workers 제약 / Bedrock 직결 시 추가 워크 |

**결정 근거**:
- 「공개 데모 URL + Basic 인증」 (winner⑦ 패턴) 을 Middleware 1줄로 실현:
  ```ts
  // middleware.ts
  export function middleware(req: NextRequest) {
    const auth = req.headers.get('authorization')
    if (auth !== 'Basic Y20tZXZhbHVhdG9yOmNtLWV2YWx1YXRvcg==') {
      return new NextResponse('Auth Required', { status: 401, headers: { 'WWW-Authenticate': 'Basic' } })
    }
  }
  ```
- 무료 티어로 12개월 운영 비용 ~$0 (라이센스 費 0 메시지의 진정성)

### 2.3 DB · 인증 · 스토리지: Supabase — 채택

| 대안 | 채택? | 근거 |
|---|---|---|
| **Supabase** | ✓ | Postgres + Auth + Storage 통합 / RLS 로 모크 로그인 격리 / 무료 500MB |
| Firebase | ✗ | NoSQL 이므로 「5段階 × 9 항목 매트릭스」 쿼리 약함 |
| AWS Amplify Data | ✗ | 個人 학습 곡선 ↑ |
| 自体 Postgres (RDS) | ✗ | 인증·Storage 별도 구축 工数 ↑ |

**결정 근거**:
- **Postgres** = 5段階×9 항목 매트릭스 SQL 쿼리에 최적 (예: ⭐⭐⭐⭐+ 이고 「가격」·「통증」 충실한 후기 검색)
- **RLS (Row-Level Security)** = 평가자 모크 로그인 시 「입문자」 「재방문자」 「여행자」 「평가자」 시점별 데이터 격리
- **pgvector 확장** = 향후 「N-gram 유사도」 기반 PR 검출 (벡터 검색)
- 무료 500MB = 리뷰 약 10,000 건 가능 (충분)

**우려·완화**:
- 무료 티어 500MB 초과 시 → Pro $25/月 으로 8GB. 12개월 후 활성화 시 받아들임.

### 2.4 AI: Bedrock (Claude Sonnet 4.6 主 · Haiku 폴백) — 필요 시 Anthropic 직접

> **Tier 3 무비용 단계**: 실제 Bedrock / Anthropic API 호출은 비활성. 아래 선택은 예산 승인 후 Phase 2 운영 기준.

| 대안 | 채택? | 근거 |
|---|---|---|
| **Bedrock + Claude Sonnet 4.6** | ✓ 主 | 한일 동시처리 정확도 · 11항목/5단계 판정 주력(prompts·workflow·codex 실装 기준) · 클메 AWS 프리미어 winner⑦ 패턴 |
| Bedrock + Claude Haiku | △ 폴백 | 대량 정형 추출(저위험)만 비용 절감용 폴백 |
| Anthropic API 직접 | △ | 응답 지연 짧으나 「AWS 표준 스택」 메시지 약화 |
| OpenAI GPT-4o-mini | ✗ | 일본어 처리 OK 이나 「자기 회사 다움」 0 |

**결정 근거**:
- winner⑦ 인사이트: 「AWS 12+ services 풀 활용 = 자기 회사 표준 스택 메시지」
- 일본어 정확도 = Claude 4.X(Sonnet 4.6)의 한일 동시 처리 강함 → 판정 품질이 IAA 게이트의 입력이므로 주력은 Sonnet
- 폴백: 대량 정형 추출 등 저위험 작업은 Haiku로 비용 절감

**비용 모델 (참고)**:
- Sonnet 4.6 主 + Haiku 폴백 혼합 기준, 리뷰 1,000건 처리 시 ~$2-5
- 12개월 운영 시 ~$50 미만 (SaaS 라이선스 대비 진정성 유지 — Tier3 현재는 호출 비활성·$0)

### 2.5 CI · 통계: GitHub Actions + git log + cloc — 채택

| 대안 | 채택? | 근거 |
|---|---|---|
| **GitHub Actions** | ✓ | 무료 / 매 PR git log + cloc 자동 측정 / README 배지 자동 갱신 |
| GitLab CI | ✗ | GitHub 가 표준 |
| CircleCI | ✗ | 무료 티어 제약 |

**결정 근거**:
- winner⑦ 의 「1,174 커밋 중 1,057 = 90% AI」 통계 자동 추출
- 매주 README 의 「AI 생성률」 「테스트 > 본체 비율」 배지 자동 갱신
- 응모서 자료가 항상 최신 상태 유지

---

## 3. 의존성 도식 (간이)

```
┌─────────────────┐
│ 일본인 사용자    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ CloudFlare DNS  │ (vercel.app 또는 自체 도메인)
└────────┬────────┘
         │
         ▼
┌─────────────────────────────┐
│ Vercel (Next.js 14)         │
│  ├─ Middleware: Basic 인증   │ ← 평가자 모드
│  ├─ App Router 페이지        │
│  └─ Server Actions           │ ← Bedrock 호출 (키 보호)
└──────┬──────────┬───────────┘
       │          │
       ▼          ▼
┌──────────┐  ┌─────────────────┐
│ Supabase │  │ AWS Bedrock     │
│  ├ Auth  │  │  └ Claude Haiku │
│  ├ DB    │  └─────────────────┘
│  └ Stor. │
└──────────┘
       │
       ▼
┌──────────────────┐
│ GitHub Actions   │
│  ├ git log 통계  │ → README 배지
│  └ cloc 통계     │ → README 배지
└──────────────────┘
```

---

## 4. 12개월 전체 비용 추정 (라이센스 費 진정성 확보)

| 항목 | 월 | 12개월 |
|---|---|---|
| Vercel Hobby | $0 | $0 |
| Supabase Free | $0 | $0 |
| Supabase Pro (Phase 3 부터) | $25 | $75 (3개월) |
| Bedrock Haiku | ~$0.50-2 | ~$10-25 |
| 도메인 (자체) | $1 | $12 |
| **합계** | | **~$100 미만** |

→ 「라이센스 費 0 + AWS 인프라 費만」 의 winner⑦ 메시지를 약 $100 으로 실현.

---

## 5. 기술 스택 확정 후 즉시 액션

1. [ ] GitHub 리포 생성 (`korean-beauty-honne-review`)
2. [ ] `npx create-next-app@latest --typescript --tailwind --app` 으로 초기화
3. [ ] Vercel 연결 + 첫 배포
4. [ ] Supabase 프로젝트 생성 + 환경 변수 설정
5. [ ] Bedrock 액세스 활성화 + 환경 변수 설정
6. [ ] `middleware.ts` 로 Basic 인증 (cm-evaluator / cm-evaluator) 1줄 적용
7. [ ] `CONTRIBUTING.md` 커밋 (다음 파일 [CONTRIBUTING_template.md](CONTRIBUTING_template.md))
8. [ ] 첫 PR : 「본 결정서를 코드 리포의 `docs/` 에 복사」 + Co-Authored-By Claude 컨벤션 첫 적용

---

## 6. 본 결정서의 변경 룰

- v1 = 본 문서
- 12개월 중 컴포넌트 변경 발생 시 v2 작성 (변경 근거 명시)
- winner⑦ 패턴은 「Aurora V2 → DSQL」 같은 개발 중 마이그레이션을 강점으로 사용. 본 기획안도 동일하게, 변경이 발생하면 「개발 중 마이그레이션 = AI 코딩 실용성 시그널」 으로 응모서에 명시.
