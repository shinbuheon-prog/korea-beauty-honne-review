# Codex Task C-7: 메타프롬프트 빌드 (framework→프롬프트 자동 주입)

> **상응 Phase**: P2 (검증 AI 고도화·메타프롬프트 완전판) · 설계: [`_handoff/product/2026-06-20_검증AI_고도화_RAG_라우터_메타프롬프트.md`](../_handoff/product/2026-06-20_검증AI_고도화_RAG_라우터_메타프롬프트.md)
> **1차 완료**: `framework_spec.json`(single source) + `scripts/check_framework_sync.sh`(드리프트 게이트) + CI.
> **본 태스크**: 완전판 — spec → 프롬프트 정합 블록 **자동 주입(템플릿)** + 자가개선 루프.

## 1. Scope
### IN
- **프롬프트 템플릿화**: p1-1/p1-2의 시그널 표·11항목·band enum 부분을 `{{SPEC:...}}` placeholder로 추출.
- **build_prompts.py**: `framework_spec.json` → placeholder 치환 → 완성 프롬프트 출력(`prompts/_generated/`). framework 개정 = spec 갱신 → 빌드 → 자동 동기화.
- **자가개선 루프**: calibration 오답(AI↔정답 불일치) 케이스 → few-shot 후보 자동 생성 → **큐레이터 승인 게이트** → 프롬프트 반영.
### OUT
- 프롬프트 전면 LLM 생성(사람 검수 없는). 자동 배포(승인 게이트 필수).

## 2. Acceptance Criteria
1. `build_prompts.py`가 spec→프롬프트 정합 블록 주입, 결과가 `check_framework_sync.sh` PASS.
2. spec version 변경 → 빌드 → 프롬프트 자동 갱신 → 드리프트 0(주입 테스트로 입증).
3. 자가개선: 오답 케이스 → few-shot 후보 생성 → **큐레이터 승인 전 미반영**(HITL 게이트).
4. 생성 프롬프트가 수기 버전과 의미 동일(N=50 일치율 회귀 무변).

## 3. 자가개선 루프 (HITL 필수)
```
calibration 측정 → AI↔정답 불일치 케이스 수집
   → 메타프롬프트가 few-shot 후보 생성(왜 틀렸나 + 교정 예시)
   → 큐레이터 승인 ──승인──▶ 프롬프트 few-shot 반영 → 재측정
                  └─반려──▶ 폐기
```

## 4. 주의 (1차와 연속성)
- single source = `framework_spec.json`. 본 태스크는 그 spec를 프롬프트에 **주입**하는 빌드 레이어.
- 역사 표기(v1.3 신설/NEW)·calibration framework_version은 보존(드리프트 아님).
- 자가개선은 **반드시 큐레이터 승인**(HITL) — 자동 반영 금지(품질 거버넌스).

## 5. 게이트
- 🟢 지금: 1차(spec·드리프트 게이트·CI) 완료.
- 🔴 Phase 2: 템플릿화·build_prompts.py·자가개선 루프 구현.

## 6. OSS 채용 옵션 (자체구현 대안 · Phase 2)
> 본 c-7(메타프롬프트·드리프트)은 **Langfuse**(MIT·온프렘)로 확장:
> - **prompt registry**(SHA·태깅·side-by-side 비교)·버전관리·**드리프트 감시**·trace·eval·observability.
> - 우리 `framework_spec→프롬프트 주입`을 Langfuse 프롬프트 관리로, `check_framework_sync.sh`를 Langfuse eval로 보강. LiteLLM·OpenTelemetry 통합(c-6과 연계). 셀프호스트(Docker).
> (리서치 참조)
