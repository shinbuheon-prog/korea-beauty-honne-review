# ⚙️ 개발팀 원장 (Ledger)
> 리드: Tech Lead · 에이전트: `kbeauty-dev` · OS: 스프린트+심플
> 담당: 데모 무결성·AI 빈틈·태스크 분해·스킬화 컨텍스트 고도화

## 상태: 🟢 (웹/앱/AI상담 구현 진행 · Codex 교차검증 정착)

## 검수 이력
### Round 1 — 2026-06-17
| 발견 | 심각도 | 조치 | 상태 |
|------|--------|------|------|
| AI 모델 표기 분열 (tech_stack Haiku 확정 ↔ 실装 Sonnet 4.6 전부) | P1 | Sonnet 4.6 主·Haiku 폴백으로 전 레이어 통일 | ✅ |
| framework 파일명 v1.3 ↔ 내용 v1.4(待ち時間 분리) | P2 | v1.4 승격·changelog 명기 | ✅ |
| 핵심 동선 3페이지 AI 한계/사람개입 미가시 | P2 | monshin 결과에 AI 한계 노트 | ✅ |
| 반복 검수 미자동화 | P2 | `demo-integrity-check`·`spec-consistency-audit` 스킬화 | ✅ |
| 데모 동선·링크·파라미터 무결 | — | 확인 양호 | ✅ |
| framework v1.4 待ち時間 분리가 erd/workflow 미반영 | 中 | — | ⬜ 이월 |

## 미해결 (다음 라운드)
- [ ] framework v1.4 待ち時間 2개념 분리 → `erd_v1.md`(reviews 필드)·`workflow_v1.md`(§5) 전파

## Round 2 — 2026-06-18 (中→上 격상)
- **framework v1.4 待ち時間 2개념(구간 enum) 미전파**: erd_v1.md(L73·235)·workflow_v1.md(L230 `total_minutes` 분단위 전제) → workflow 계산식이 구간 enum과 **모순**.
- 권고(위치·문구): erd L73 주석 교체·L235 v1.4 줄 추가 / workflow L230 구간중앙값(15/45/90/150) 매핑 / spec-audit에 `total_minutes` 안티패턴 추가.
- 유지✅: 모델 표기 Sonnet 4.6·AI 한계 노트·스킬 2종·데모 링크/파라미터 무결.
- 상태: 🟡 (명세 정합 1건 — 전파 대기)

## Round 3 고도화 — 프롬프트 정합·엣지 few-shot (2026-06-18)
- A1: prompts p1-1/p1-2 v1.4·wait_time band enum·spec-audit 프롬프트 버전 안티패턴(재발방지) 완료.
- few-shot 엣지케이스(Case D/E/F: S4 3↔4 경계·P2 2개 하한·부정키워드 「個室ではない」) 추가 = **큐레이터 큐=사람 10% 지점을 프롬프트 레벨로 명시**.
- 잔여(Phase 2 의존): IAA 다차원 게이트(w9_curator_iaa)·seed 동선 전체 확장·비용/성능 측정 훅 골격.

## Round 4 + 이후 — 웹/앱/AI상담 구현·Codex 정착 (2026-06-20~21)
- **웹페이지 W2-W4 구현**: `reviews_jp`(schema.org Review)·`clinics_jp`(MedicalClinic JSON-LD)·`sitemap`/`robots`. 배포 URL 구조 발견(Cloudflare 출력=demo→clean URL: `/reviews_jp` 등 `/demo/` 미포함) → SEO canonical/sitemap 경로 버그 수정.
- **웹앱 린**: GAS 11항목 수집(review type)·`review_form_jp`(framework v1.4 정합).
- **AI 상담사 콜드스타트 MVP-0**: 8팀 통합설계 → 신뢰 외피·온보딩 4배지·검증 꼬리표·8확인포인트. Codex `c-8` 가드레일(상담 응답 경계) 검증.
- **B2B 씨앗(§11)**: `clinic_intelligence` 집계 뷰 + `data_coverage`(11항목 충족률) 1지표 — materialized view·신규수집 0. Codex `c-9`(clinic_intelligence) 가드.
- **Codex 교차벤더 검증 정착**: AGENTS.md·`codex_tasks/verification`. 누적 10+회전 PASS(framework v1.4·재무·강남언니 5개년·판례·B2B전략). 검증 제외 경계(이력 스냅샷 보존)=무지성 치환 금지 규약화.

## KPI 워치
- AI 자동화율(목표 90%) · 데모 무결성(링크/파라미터/오버플로) · 검증 재현성(스킬화) · Codex 교차검증 PASS율 · `data_coverage`(11항목 충족률)
