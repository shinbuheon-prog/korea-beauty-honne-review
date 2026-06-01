# Codex 검증 의뢰 (2026-06-01)

> **의뢰자**: シン・ブホン (Shin Buheon) / クラスメソッドコリア株式会社
> **의뢰 목적**: Phase 0 (설계 확정) 완료 후 Phase 1 W2 (AI 동작 확인, 6/4-) 착수 직전 정합성 검증
> **사용 방법**: 본 파일을 Codex CLI / Web / API 에 첨부 또는 paste

---

## 프로젝트 개요

- **Repository**: https://github.com/shinbuheon-prog/korea-beauty-honne-review (private)
- **Live demo entry**: https://korea-beauty-honne-review.pages.dev/
- **1 페이지 brief**: https://korea-beauty-honne-review.pages.dev/mtg_briefing_jp.html
- **단계**: Phase 0 완료 + Phase 1 W2 직전
- **핵심 사상**: 한국 美容 클리닉 본음 리뷰의 AI 5 단계 진위 판별 + 11 항목 추출 + 待機場所·苦痛総合·はしご 분석
- **반영된 담당자 피드백**:
  - 5/28 Yi Natsumi CEO: 待ち時間 / 3 行 룰 / 영수증 대체 / 旅行者 병행
  - 5/29 Yi Natsumi CEO: 待機場所の苦痛さ / 訪問日時 比較 / はしご / 가격 + 待ち時間 敏感

## 작업물 통계

| 지표 | 수치 |
|---|---|
| Commit 누적 | 22 회 (5/28 ~ 6/1) |
| Git tracked 파일 | 49 |
| 전체 라인 수 | ~18,000 |

## 검증 영역 (우선도 순)

### A. 設計 정합성 (Critical)
**대상**:
- `framework_v1.md` (v1.3)
- `erd_v1.md`, `workflow_v1.md`, `interview_guide.md` (v1.3)
- `設計案_v1_担当者確認用_JP.md` (v1.1), `設計案_v1.2_確定差分_JP.md`, `設計案_v1.3_確定差分_JP.md`

**검증 질문**:
- 11 항목 + 待機場所 L1/L2/L3 + 訪問日時 + はしご 가 framework·ERD·워크플로우·인터뷰가이드 4 문서에서 모순 없는지
- 「苦痛総合 = 待ち時間 × 待機場所 pain_score」 신지표의 SQL·UX·문서 일관성
- v1.1 → v1.2 → v1.3 진화의 backwards compatibility

### B. AI 프롬프트 + 캘리브레이션 (Critical)
**대상**:
- `prompts/p1-1_truth_classifier_v1.md` (v2)
- `prompts/p1-2_ten_items_extractor_v1.md` (v2)
- `prompts/p1-3_labeling_guide.md`, `p1-4_sns_tone_manual.md`, `p1-5_reviewer_recruitment_copy.md`, `p1-6_reviewer_4_patterns.md`
- `prompts/calibration_set_n10.json`, `calibration_v1_3_patch.json`, `calibration_v1_2_additions.json`

**검증 질문**:
- P1-2 v2 의 待機場所 키워드 매칭 룰 누락 패턴
- N=15 ground_truth 라벨이 framework §2 시그널 + §3 충실도 룰과 100% 정합한지
- 큐레이터 일치율 70% 이상 게이트가 N=15 에서 실현 가능한지
- p1-3 의 Cohen's κ 가중치 계산 정확성

### C. Codex 작업 명세서 (High)
**대상**:
- `codex_tasks/c-1_nextjs_app_router_boilerplate.md`
- `codex_tasks/c-2_supabase_schema.md`
- `codex_tasks/c-2_v1_3_patch_wait_environments_hashigo.md`
- `codex_tasks/c-3_receipt_ocr_validator.md`
- `codex_tasks/c-4_auth_flow.md`

**검증 질문**:
- Supabase 마이그레이션 SQL 정확성 (외래키 / RLS 정책 / 인덱스)
- 신규 2 테이블 (wait_environments / hashigo_sessions) 의 reviews 와 관계 적합성
- Next.js 14 + Supabase + Bedrock 보일러플레이트 완전성
- 시크릿 평문 금지 룰 준수 (.env.example 의 모든 시크릿 환경 변수화)
- 누락된 결정 사항 (i18n 라이브러리 선택, OAuth 등록 절차, OCR provider 비용 추정)

### D. 데모 8 종 일관성 + UX (Medium)
**대상**: `demo/*.html` (11 파일 = 8 데모 + index + brief mirror + HOSTING)

**검증 질문**:
- 7 클리닉 데이터의 cross-demo 일관성 (clinics_jp / heatmap_jp / planner_jp)
- 苦痛総合 계산 알고리즘이 모든 페이지에서 동일 공식 사용
- 접근성 (semantic HTML, aria-label, keyboard nav)
- 모바일 반응형 + UTF-8 무손실

### E. 担당자 송부 자료 + 미팅 운영 (Medium)
**대상**: `_handoff/*.md`, `mtg_briefing_jp.html`

**검증 질문**:
- 30 분 아젠다 (残課題 5 件 × 4 분 + GO 3 + 질의 5) 시간 배분 현실성
- 송부 메시지 v3 톤·길이·情報量 적절성
- brief HTML 의 Mermaid 렌더 호환성
- 사전 자료 5-10 분 분량의 실제 검증

## 보고 형식 요청

각 영역 (A-E) 별:

1. **발견 사항**: 정합 / 부분 정합 / 미정합 (3 단계)
2. **우선 수정 권장**: Critical / High / Medium / Low (4 단계)
3. **구체적 수정 패치**: 가능한 경우 diff 형식
4. **선택**: 시간이 부족할 경우 A + B 만 우선

## 제약 사항 (반드시 준수)

- **Tier 3 무비용** 정책: Anthropic API / Cloud Vision OCR / Twilio SMS 모두 사용 안 함 (Max 구독료 외 비용 0 원)
- 11 항목·待機場所 3 단계 (L1/L2/L3)·はしご 패턴은 **담당자 직접 요청 사양**이므로 임의 변경 불가
- v1.3 표기 그대로 유지 (역사 추적)
- 시크릿 평문 저장 금지 (`.env`·settings 평문 NG, 환경 변수 ${VAR_NAME} 참조)
- 일본어/한국어 UTF-8 무손실 (mojibake 검증 필수)

## 부록: 전체 파일 트리

```
korea-beauty-honne-review/
├── framework_v1.md (v1.3, 본음 5 단계 + 11 항목)
├── 設計案_v1_担当者確認用_JP.md (v1.1 audit)
├── 設計案_v1.2_確定差分_JP.md
├── 設計案_v1.3_確定差分_JP.md ⭐
├── 설계안_v1_담당자확인용_KR.md
├── erd_v1.md (Mermaid ERD 10 테이블)
├── workflow_v1.md (Mermaid 워크플로우 5 종)
├── interview_guide.md (v1.3)
├── tech_stack_decision.md
├── CONTRIBUTING_template.md
├── README.md
├── .gitignore
├── prompts/
│   ├── p1-1_truth_classifier_v1.md (v2, 11 항목)
│   ├── p1-2_ten_items_extractor_v1.md (v2, 11 항목 + visited_at + はしご)
│   ├── p1-3_labeling_guide.md (Cohen's κ)
│   ├── p1-4_sns_tone_manual.md
│   ├── p1-5_reviewer_recruitment_copy.md
│   ├── p1-6_reviewer_4_patterns.md
│   ├── calibration_set_n10.json (v1.0, N=10)
│   ├── calibration_v1_3_patch.json (N=10 패치)
│   └── calibration_v1_2_additions.json (cal-011~015, N=5 추가, N=15 total)
├── codex_tasks/
│   ├── c-1_nextjs_app_router_boilerplate.md
│   ├── c-2_supabase_schema.md (8 테이블)
│   ├── c-2_v1_3_patch_wait_environments_hashigo.md (신규 2 테이블)
│   ├── c-3_receipt_ocr_validator.md
│   └── c-4_auth_flow.md
├── demo/ (8 데모 + index + brief + HOSTING)
│   ├── index.html (8 카드 그리드)
│   ├── v1_jp.html (메인데모)
│   ├── v1_en.html (영어판)
│   ├── clinics_jp.html (v1.3, 待機場所 + 苦痛総合)
│   ├── heatmap_jp.html (v1.3 NEW, 曜日×時間帯)
│   ├── planner_jp.html (v1.3 NEW, 旅行者 はしご)
│   ├── receipt_proof_jp.html (영수증 인증 모형)
│   ├── curator_jp.html (큐레이터 N=10)
│   ├── recruit_jp.html (모집 페이지)
│   ├── mtg_briefing_jp.html (단일 페이지 brief mirror)
│   └── HOSTING.md
├── scripts/
│   ├── w2_ai_test.py (deferred, 비용 절약)
│   └── README.md
└── _handoff/
    ├── 2026-05-28_v1.2_confirmation_request_jp.md
    ├── 2026-05-28_v1.2_gamma_slide_outline_jp.md
    ├── 2026-05-28_v1.2_presentation_prompts.md
    ├── 2026-05-28_v1.2_slack_message_jp.md
    ├── 2026-06_meeting_agenda_jp.md (v2, 30 分)
    ├── 2026-06-01_meeting_proposal_jp.md ⭐ (오늘 송부 예정)
    ├── codex_review_request.md (이 파일)
    ├── mtg_briefing_jp.html
    ├── presentation/v1.2_jp.html
    ├── phase_strategy_to_july_demo_jp.md
    └── sns_first_posts_w4_jp.md
```

---

검증 결과 보고서를 받으면 Phase 1 W2 (6/4-) 직전 또는 도중에 수정 패치 적용 예정입니다.
