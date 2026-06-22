# 🧭 프로젝트 오너 대시보드 — K-Beauty 속마음 리뷰

> 오너(응모자=총괄)가 **8팀 전문가 검수의 진척·개선사항을 한 곳에서** 보는 대시보드.
> 갱신 방식: 매 검수 라운드 = `kbeauty-*` 서브에이전트 fan-out → 각 팀이 [`teams/`](teams/) 원장 갱신 → 본 대시보드·[`SCORECARD.md`](SCORECARD.md) 반영.
> 설계 근거: [운영모델](../_handoff/strategy/2026-06-17_expert_team_operating_model.md) · 팀 정의: [.claude/agents](../.claude/agents/README.md) · 머신 컨텍스트: [PROJECT_CONTEXT](../PROJECT_CONTEXT.md)

---

## 현재 라운드: **Round 4 + 이후** (2026-06-21 · 대시보드 v3.0) — 웹/앱/AI상담 구현·Codex 교차검증 정착·B2B 세일즈 인텔리전스 SaaS 전략세션
> R4(2026-06-20): 8팀 fan-out — P0 3(다국어 UI·법무 쟁점 개수, 본질 결함 아님·P0-1·2 반영)·P1 8 권고. 이후 웹 W2-W4·웹앱 린·AI상담 MVP-0·Codex 10+회전 PASS·B2B 전략세션. 최대 리스크=6/22 김앤장 R1·쟁점9 미회신(高). 상세 추이는 [SCORECARD](SCORECARD.md)·[reviews/](reviews/).

### 한 눈에 (P0/P1/P2 진척)
| 우선순위 | 정의 | 건수 | 진척 |
|---------|------|------|------|
| **P0** | 제출 차단·방어불가 | 5 | ✅ 5/5 완료 |
| **P1** | 신뢰 직격 | 5 | ✅ 5/5 완료 |
| **P2** | 운영 단계 개선 | 9 | ✅ 8 완료 · ⏸ 1 보류(business_case 재작성) |

> **종합 판정**: P0·P1 해소로 **외부 제출 차단 이슈 0**. 남은 것은 외부검토 대기·운영단계 보강.

### 팀별 상태 (신호등)
| 팀 | 에이전트 | 상태 | 핵심 미해결 |
|----|---------|------|------------|
| 재무 | `kbeauty-finance` | 🟡 | cac2_04 시간수치 통일·1院 유닛이코노미 분자 |
| 디자인 | `kbeauty-design` | 🟡 | marketing_strategy 슬라이드 4(+155px)·6 오버플로(기존) |
| CS | `kbeauty-cx` | 🟢 | 예약직전 신뢰요약 블록(선택) |
| 개발 | `kbeauty-dev` | 🟢 | framework v1.4 → erd/workflow 전파 |
| 전략기획 | `kbeauty-strategy` | 🟡 | PoC 핵심가설 1줄·확장서사 일원화 |
| 영업 | `kbeauty-sales` | 🟡 | 성과보수 단가 레인지·1호 proof 훅 |
| 법무 | `kbeauty-legal` | 🟡 | 개인정보·의료광고 **외부 전문가 검토**(설계는 반영) |
| 마케팅 | `kbeauty-marketing` | 🟡 | survey N=0 회수(나츠미 N=50) |

🟢 거의 완료 · 🟡 조치 중/외부대기 · 🔴 착수 전

### 다음 라운드 트리거
- **Round 5 트리거**: 6/22(월) Kim&Chang 법무 미팅(R1·쟁점9) / 김앤장 1차 회신 / 나츠미 설문 회수. 게이트: R1 적합 + 5KPI 3+/5 + 인텐트 로그 동작 → Phase2 SaaS 분기.
- 실행: 8팀 `subagent_type` fan-out → 각 팀 원장 갱신 → [SCORECARD](SCORECARD.md) 추이 업데이트.

---

## 보기 방식 (2-레이어)
- **🖥 시각 대시보드**: [`dashboard.html`](dashboard.html) — **시트형 탭(종합+8팀) + 상단 sticky 버전 배지**(2026.06.17·v1.0). 구글시트 "시트별+고정행" UX를 단일 HTML로(브라우저/preview로 열람). **부대표(`kbeauty-deputy`)가 원장을 취합해 종합 탭·버전 갱신**.
- **📝 원장(데이터 원천)**: `teams/*.md` — 에이전트가 쓰고 git diff가 깔끔한 텍스트 진실. HTML은 이 원장의 렌더 뷰.

## 폴더 구조
```
_owner/
  README.md              ← (이 파일) 오너 대시보드 안내
  dashboard.html         ← 🖥 시트형 탭 + 버전 배지 (부대표 취합 뷰)
  PERFORMANCE.md         ← 양면 5단계 사업수행 성과 트래커(KPI 퍼널·PM-0)
  SCORECARD.md           ← 라운드 간 신호등 추이
  teams/<팀>.md          ← 팀별 원장(발견→조치→상태 누적·데이터 원천)
  reviews/<날짜>_round-N.md ← 라운드 스냅샷
```

## 갱신 흐름 (부대표 롤)
```
8팀 kbeauty-* fan-out → 각 팀 teams/<팀>.md 원장 갱신
  → 부대표 kbeauty-deputy 취합 → dashboard.html 버전 갱신(v1.0→v1.1/v2.0) + 오너 종합 보고
```
버전: 같은 라운드 수정=마이너(v1.0→v1.1) · 새 라운드=메이저(v1.0→v2.0).
