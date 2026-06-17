# 전문가 레이어 멀티에이전트 — K-Beauty 속마음 리뷰

오너(응모자=프로젝트 총괄) 아래 **8개 전문가 팀**을 서브에이전트로 선임. 각 팀은 자기 렌즈로 현 산출물을 검수·코칭하고 **오너에게 1p 리포트**로 보고한다.
설계 근거: [`_handoff/strategy/2026-06-17_expert_team_operating_model.md`](../../_handoff/strategy/2026-06-17_expert_team_operating_model.md) (6권 경영서 → 전사 OS).

## 팀 인덱스

| 에이전트 | 팀 | 주도 OS(책) | 핵심 책임 |
|----------|-----|-------------|-----------|
| `kbeauty-finance` | 재무 | 심플 + 가넷 | ROI·현금흐름·5수익원·J커브 방어 |
| `kbeauty-design` | 디자인 | 가넷 + 디퍼런트 | 가독성·시인성·오버플로·한화면1메시지 |
| `kbeauty-cx` | CS | 온워드 + 디퍼런트 | 퍼널·LTV·송객 후 대응 |
| `kbeauty-dev` | 개발 | 스프린트 + 심플 | 데모 무결성·AI 빈틈·스킬화 |
| `kbeauty-strategy` | 전략기획 | 제7의감각 + 스프린트 + 심플 | PoC·5KPI·페이즈 플랜 |
| `kbeauty-sales` | 영업 | 디퍼런트 + 온워드 | 클리닉 파트너십·성과보수·인증배지 |
| `kbeauty-legal` | 법무 | 심플 + 온워드 | 유치사업자 등록·의료광고·중립성 |
| `kbeauty-marketing` | 마케팅 | 가넷 + 제7의감각 | 트렌드·니즈 리포팅·리뷰어 모집 |
| **`kbeauty-deputy`** | **부대표(COO)** | 오너 파이프 대행 | **8팀 원장 취합 → 오너 요약 + `_owner/dashboard.html` 버전 갱신** |

## 호출 방법

- **개별 코칭**: "kbeauty-finance 에이전트로 overview 비즈니스 케이스 재무 검수해줘" → Agent 툴로 단일 팀 호출.
- **전체 검수(권장)**: 8팀 병렬 fan-out → 오너 종합 리포트. (워크플로 미구현 — `ultracode`/명시 요청 시 구성)
- 모든 팀 공통 출력: `발견 → 권고 → 리스크 → 다음 액션 → KPI`.

## 오너 의사결정 파이프

```
팀 리포트(8) → ①핵심가치 게이트(온워드: 속마음의 영혼 보존?)
             → ②단순규칙 판정(심플: 경계·우선순위·정지)
             → GO / FIX / STOP
```

## 보고 체계 (2-레이어)
```
오너(총괄)
  ↑ 종합 요약 + dashboard.html
 부대표 kbeauty-deputy  ← 8팀 원장 취합
  ↑ 발견→권고→리스크→다음액션→KPI (각 팀 1p)
 8팀 kbeauty-finance/design/cx/dev/strategy/sales/legal/marketing
```
진척·개선 추적: [`_owner/`](../../_owner/README.md) 대시보드(대시보드·원장·스코어카드).

## 다음 단계 후보
- [ ] `/expert-review` 스킬화(개발팀 책임) — 반복 검수를 1커맨드로.
- [ ] 8팀 병렬 검수 워크플로 1회 실행 → 부대표 취합 → 오너 리포트.
