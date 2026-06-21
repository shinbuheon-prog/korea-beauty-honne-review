# CLAUDE.md — K-Beauty 속마음 리뷰 워크스페이스

> 이 워크스페이스 전용 규칙. Desktop 루트 `CLAUDE.md`(공통)에 더해 적용.
> **본 파일은 「항상 적용되어야 할 규칙」만** — 상세 컨텍스트·이력·현황은 `PROJECT_CONTEXT.md`와 memory/에 위임.

## 0. 정체성 · 북극성
- **프로젝트**: 방한 외국인(일본 코어) 미용의료 이용자를 위한 AI 리뷰 검증 플랫폼(정체성=검증된 신뢰를 판다 / 송객·데이터·인증은 수익화 레이어 — 송객은 법적 리스크로 가변). 클래스메소드코리아 신규사업 · CAC2 C부문(창출).
- 🧭 **북극성 = [`PRODUCT.md`](PRODUCT.md)** (테이스트·스윗스팟·소명). **모든 산출물(BM·스펙·UX)은 이 정의에 정렬**. 판단이 흔들리면 「PRODUCT.md 스윗스팟에 맞나?」로 결정.

## 1. 세션 루틴
- **시작 시**: [`PROJECT_CONTEXT.md`](PROJECT_CONTEXT.md) 먼저 읽기(§1 경로·§2 정합규칙·§3 현황·§5 다음 태스크).
- **종료 시**: PROJECT_CONTEXT §3 현황·§4 이슈·§5 태스크 갱신.

## 2. 불변 규칙 (절대 위반 금지)
- **통화**: KR 문서 = 원화 우선 + 엔화 「N만엔」(¥ 금지) / JP 문서 = ¥ / 환산 ¥1≈9.5원. **예외**: 클리닉 시술가·영수증 등 원화 원천 금액은 「N만ウォン (約¥N万)」 병기 허용(`AGENTS.md` §1).
- **브랜딩**: KR = 「속마음」 / JP = 「本音(ホンネ)」. 한 문서 내 혼용 금지.
- **검증 수치 불변**: 90 / 70 / 41 · IAA ≥80% · AI↔검증자 일치율 ≥70%.
- **5KPI canonical**: 팬 1,000 · CVR ≥3% · LTV 6,000엔(CAC 6.7배) · 일치율 ≥70% · 리뷰 500-1,000.
- **Phase2 트리거 규칙 canonical**(「단순 3+」 표현 금지): **CVR·일치율 = 필수관문**(미충족 시 타 3개 달성해도 보류) / 필수관문 충족 + 잔여 3(팬·LTV·리뷰) 중 **2+ = 완전 GO · 1 = 조건부 GO**(1개월 연장 재측). **일치율<70% = 즉시 STOP**(위양성 차단).
- **framework v1.4**: 본음 5단계 · 11항목 · 待ち時間 band enum(under_30/30_60/60_120/over_120) · トータル所要時間 비수집.
- **PDF/PPTX 생성 금지**: 명시 요청("PDF 진행") 전까지. HTML이 마스터.
- **호칭**: 나츠미·나카자와·오모리·박 = さん / 변호사 = 변호사님.
- **법무 회색지대**: 「문제없음 / 리스크 0」 단정 금지. 「~로 설계했으나 확인 요청」.
- **중립성 방화벽**: 광고 순위 미판매. 구 BM(business_case_jp 광고판매·200만/4배)은 deprecated — 살아있는 문서에서 참조 금지.

## 3. 워크플로
- **github-over-notion**: 코드·문서는 commit→push 우선, Notion 자동저장 생략.
- **데모 HTML 수정 후**: 오버플로 0·콘솔 0 검증(preview DOM 측정 / 스크린샷 타임아웃 시 `preview_eval`).
- **사본 병존**(`demo/docs/` ↔ `_handoff/`): 수정 시 `scripts/check_doc_sync.sh`로 양쪽 동기화 확인.
- **외부 발신**(클리닉 영업·정보공개)은 🔴 게이트: 大森さん 합의 + 김앤장 회신 후. 내부 준비는 게이트 무관 진행.
- Read 훅이 1행만 반환할 때는 Bash `sed`/`grep`으로 우회.

## 4. 운영 — 8팀 멀티에이전트 + 교차벤더 검증
- **서브에이전트**: 8팀(`kbeauty-{finance,design,cx,dev,strategy,sales,legal,marketing}`) + 부대표(`kbeauty-deputy`).
- **단축 지시문**: 「검수 R{N}」(8팀 fan-out)·「{팀} 검수」·「{팀} 실무자 모드로 …」·「부대표 취합」·「대시보드 v{X} 갱신」·「Codex 검증 {항목}」·「교차검증 R{N}」.
- **품질 보증**: QA 5레이어 + **OpenAI Codex 교차벤더 검증**(`AGENTS.md`). 제출 전·수치·데모·스펙은 교차검증 통과 필수. 보존 경계(데이터 출처·이력)는 무지성 치환 금지(거짓 정합 방지).
- **검수 스킬**: `/spec-consistency-audit` · `/demo-integrity-check` · `/iaa-weekly-check`.

## 5. 포인터
| 무엇 | 어디 |
|------|------|
| 북극성(정체성) | [`PRODUCT.md`](PRODUCT.md) |
| 현황·경로·정합·이슈 | [`PROJECT_CONTEXT.md`](PROJECT_CONTEXT.md) |
| 운영 매뉴얼(조직·단축지시문·SOP) | [`_handoff/strategy/2026-06-17_team_operating_manual.md`](_handoff/strategy/2026-06-17_team_operating_manual.md) |
| Codex 교차검증 규약 | [`AGENTS.md`](AGENTS.md) |
| 행동·선호·피드백 | memory/(세션 간 자동 recall) |
