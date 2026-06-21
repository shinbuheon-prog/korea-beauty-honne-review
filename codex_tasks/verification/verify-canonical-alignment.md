# [VERIFY-CANONICAL-ALIGNMENT] 8팀 뼈대 검증 후 캐노니컬 통일 5건 교차검증 (일회성)

> Codex 외부검증역 태스크. **REFUTE-first.** 규약: [`../../AGENTS.md`](../../AGENTS.md)
> 트리거: 「Codex 검증 캐노니컬」 / 게이트: 6/22 심사·제출 전 — 3문서(사업개요·사업계획서·응모서) 뼈대 정합 최종 관문

## 입력 (살아있는 문서)
- 사업개요 [`../../사업개요_K-Beauty속마음리뷰_2026-06.md`](../../사업개요_K-Beauty속마음리뷰_2026-06.md)
- 사업계획서 [`../../_handoff/strategy/business_plan_5y_jp.md`](../../_handoff/strategy/business_plan_5y_jp.md) (+ 사본 `demo/docs/`)
- 응모서 [`../../_handoff/cac2_C_submission/cac2_application_C_kbeauty_v0_1.md`](../../_handoff/cac2_C_submission/cac2_application_C_kbeauty_v0_1.md)
- framework [`../../framework_v1.md`](../../framework_v1.md) · ROI 시산 `_handoff/cac2_C_submission/cac2_04_roi_jp.md`
- canonical [`../../CLAUDE.md`](../../CLAUDE.md) §2
- Claude의 주장 ← **읽되 동의하지 말 것**

## 배경 (이번 통일 5건)
8팀 뼈대 검증 후 문서 간 분열 5건을 통일: ②트리거(필수관문 모델) ①데이터셋 N=(단계화) ④타깃 모수(글로스) ③LTV 주체(유저/클리닉) ⑤J커브(ⓐ하한/ⓑ비전 라벨).

## 태스크 (독립 재도출 — REFUTE-first)
**A. ② Phase2 트리거 — 3문서 일치**
1. CLAUDE.md §2 「CVR·일치율 필수관문 + 잔여 2+ 완전GO/1 조건부GO·일치율<70% 즉STOP」이 **사업개요·사업계획서·응모서·overview·README에서 동일**한가. **「단순 3+」 잔재**가 살아있는 문서에 남아 있으면 REFUTED(execution_plan·AI상담 등 2차 참조는 허용 단 CLAUDE 참조 명시).

**B. ① 데이터셋 N= — 단계·목적 구분**
2. framework §0/§8의 「예비 15(calibration)→본측정 50(P1)→확장 200(P3)」이 응모서(N=50=본측정)·사업계획서(N=15=예비)와 **단계가 어긋나지 않는가**. 「15=50」 같은 거짓 통일·일괄치환 흔적이 없는가.

**C. ④ 타깃 모수 — 글로스 정합**
3. 사업계획서 §1-1 「전체 미용 약50만 ⊃ L1 피부과 세그먼트」가 사업개요 50만(KHIDI 2025)과 정합하는가. **잔존 구 수치**: 사업계획서 L169·L188의 「¥120-180억·8-12만」이 현 canonical(시장 2,800~4,100억원)과 충돌하는 **미정정 세그먼트 수치**인지 — 정정 필요 여부 판정(이건 이번에 미처리·후속 후보).

**D. ③ LTV 주체 — 충돌 해소**
4. 응모서 ⑤ B2C가 「유저 LTV 분자 + 신뢰시그널·커뮤니티 삼역 / 클리닉 LTV와 별주체」로 정정돼, 사업계획서 LTV ¥6,000(B2C×12)과 **모순이 해소**됐는가. LTV/CAC 6.7배 canonical 불변인가.

**E. ⑤ J커브 — ⓐ/ⓑ 라벨**
5. 사업개요·overview J커브가 「ⓑ 到達목표(비전) / ⓐ 보수하한(Y3 1,800만엔)」로 라벨돼, roi_jp 2층(L109-127)과 정합하는가. ⓑ(10억엔)를 **약속처럼 단정**하지 않는가(비전 명시).

**F. canonical·통화**
6. 5KPI(90/70/41·팬1,000·CVR3%·LTV6,000·일치율70%·리뷰500-1,000)·강남언니(확정아님)·통화(원화우선·¥금지) 신규 오염 없는가.

## 출력 (AGENTS.md §2 스키마)
- 각 항목 `VERDICT / 독립 재도출(파일:행) / 원본 주장 / 근거 / 조치`.
- 「단순 3+」 잔재·N= 거짓통일·canonical 오염·비전 단정 1건이라도 = 전체 `REFUTED`.

## 반드시 잡아야 할 패턴 (few-shot)
- 트리거 「단순 3+」가 살아있는 핵심문서(개요·응모서·계획서·overview·README)에 잔존.
- N= 단계 라벨 없이 「15 vs 50」 단독 노출(분열 재현).
- 사업계획서 ¥120-180억 구 시장수치를 현 canonical인 양 방치(④ 후속 판정).
- J커브 10억엔을 「ⓑ 비전」 라벨 없이 약속처럼 단정.
