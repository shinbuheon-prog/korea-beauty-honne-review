# Codex 검증 보고서 (2026-06-01)

> **적용 상태 갱신**: 2026-06-01 권장 수정 적용 완료. 담당자 미팅 제안 자료는 Slack 에서 이미 확정되었으므로 사용자 요청에 따라 수정 대상에서 제외했습니다. 아래 내용은 최초 검증 시점の 발견 사항과 수정 근거를 보존합니다.

## 결론

현재 상태는 **Phase 1 W2 실행 전 수정 필요**입니다.

| 영역 | 판정 | 우선 수정 |
|---|---|---|
| A. 설계 정합성 | 부분 정합 | Critical |
| B. AI 프롬프트 + 캘리브레이션 | 미정합 | Critical |
| C. Codex 작업 명세서 | 미정합 | High |
| D. 데모 8 종 + UX | 부분 정합 | Medium |
| E. 담당자 송부 자료 + 미팅 운영 | 부분 정합 | High |

우선순위는 `B 실행 경로 수정 → A 기준 문서 정리 → E 송부일 수정 → C 구현 명세 보정 → D 데모 정리` 순서입니다.

---

## 최우선 발견 사항

### 1. W2 runner 가 v1.3 N=15 를 실행하지 않음

**판정**: 미정합  
**우선도**: Critical

`scripts/w2_ai_test.py` 는 여전히 `calibration_set_n10.json` 만 로드하고 `ten_items_filled` / `ten_items_filled_count` 를 검증합니다.

- `scripts/w2_ai_test.py:47`
- `scripts/w2_ai_test.py:188-201`
- `prompts/p1-1_truth_classifier_v1.md:100`
- `prompts/calibration_v1_3_patch.json:8`
- `prompts/calibration_v1_2_additions.json:7`

따라서 현재 runner 로 얻은 결과는 v1.3 の `待機場所`, `visited_at`, `hashigo_context`, N=15 gate 를 검증하지 못합니다.

**수정 패치 방향**:

```diff
- CAL_PATH = PROMPTS_DIR / "calibration_set_n10.json"
+ CAL_BASE_PATH = PROMPTS_DIR / "calibration_set_n10.json"
+ CAL_PATCH_PATH = PROMPTS_DIR / "calibration_v1_3_patch.json"
+ CAL_ADD_PATH = PROMPTS_DIR / "calibration_v1_2_additions.json"

- ai_count = parsed.get("ten_items_filled", {}).get("count")
- gt_count = ground_truth["ten_items_filled_count"]
+ ai_count = parsed.get("eleven_items_filled", {}).get("count")
+ gt_count = ground_truth["eleven_items_filled_count"]
```

`load_calibration_set()` 에서는 base 10 건에 patch 를 `review_id` 기준 merge 한 뒤 additions 5 건을 append 해야 합니다.

### 2. `cal-009` の `hashigo` 정답이 자기 설명과 모순

**판정**: 미정합  
**우선도**: Critical

`prompts/calibration_v1_3_patch.json:198-203` 은 `has_hashigo: true` 로 저장했지만 rationale 은 동일일 방문이 아니므로 `false` 재분류를 권장합니다.

```diff
- "has_hashigo": true,
+ "has_hashigo": false,
```

### 3. framework v1.3 안에 폐기된 10 항목 룰이 중복 잔존

**판정**: 미정합  
**우선도**: Critical

`framework_v1.md:181-195` 에 v1.1 시점の `### 3.1` 블록이 중복되어 있습니다. 앞の v1.3 룰 (`framework_v1.md:125-139`) 과 충돌합니다.

```diff
- ### 3.1 3행 리뷰 시작 룰 (투고 허들 다운)
- ...
- 목적: ... (충실도 ≥ 6/10 ...)
```

중복 블록 전체를 삭제하고 v1.3 블록만 유지해야 합니다.

### 4. 담당자 송부 메시지の 요일이 전부 틀림

**판정**: 미정합  
**우선도**: High

`_handoff/meetings/2026-06-01_meeting_proposal_jp.md:56-58` の 실제 요일은 다음과 같습니다.

| 날짜 | 문서 표기 | 실제 요일 |
|---|---|---|
| 2026-06-09 | 月 | 火 |
| 2026-06-11 | 水 | 木 |
| 2026-06-13 | 金 | 土 |

동일 오류가 단축본, reminder, 최종 체크에도 반복됩니다 (`:105`, `:160`, `:245`).

```diff
- ① 2026-06-09 (月)
- ② 2026-06-11 (水)
- ③ 2026-06-13 (金)
+ ① 2026-06-09 (火)
+ ② 2026-06-11 (木)
+ ③ 2026-06-13 (土)
```

---

## A. 설계 정합성

### 판정: 부분 정합

`11 항목 + 待機場所 L1/L2/L3 + visited_at + hashigo` の 큰 방향은 framework, ERD, workflow, interview guide 에 반영되어 있습니다. `苦痛総合 = 待ち時間 × pain_score` 도 설계안과 주요 데모에서 일치합니다.

### 수정 필요

1. **Critical**: framework 중복 10 항목 블록 삭제  
   `framework_v1.md:181-195`

2. **High**: ERD の 테이블 수와 실제 entity 수 불일치  
   `erd_v1.md:4` 는 10 테이블이라고 쓰지만 Mermaid 에는 9 entity 만 있습니다. base C-2 の `audit_logs` 가 ERD 에 없습니다. `audit_logs` 를 추가하거나 ERD 범위에서 제외한 이유를 명시해야 합니다.

3. **High**: nullable 관계の ERD cardinality 불일치  
   `erd_v1.md:24` の `REVIEWS }o--|| WAIT_ENVIRONMENTS` 는 review 마다 wait environment 필수라는 뜻입니다. SQL 과 설명은 nullable 입니다 (`erd_v1.md:221`, `codex_tasks/c-2_v1_3_patch_wait_environments_hashigo.md:138`).

```diff
- REVIEWS }o--|| WAIT_ENVIRONMENTS : "体験場所"
+ REVIEWS }o--o| WAIT_ENVIRONMENTS : "体験場所"
```

4. **High**: workflow 집계 컬럼 불일치  
   `workflow_v1.md:230` 은 `reviews.wait_minutes` 를 집계하지만 schema 에 해당 컬럼이 없습니다. 현재 저장 형식은 `items_jsonb.items.wait_time.value.total_minutes` 입니다.

5. **Low**: interview 기록 양식 잔존 문구  
   `interview_guide.md:216` の `10 항목 중` 을 `11 항목 중` 으로 변경해야 합니다.

### Backwards compatibility

v1.1 → v1.2 → v1.3 の 역사 문서는 보존되어 있습니다. 문제는 v1.3 실행 문서 안에 과거 규칙이 섞여 있다는 점입니다. 과거 audit 문서는 수정하지 않고 현재 기준 문서만 정리하는 것이 맞습니다.

---

## B. AI 프롬프트 + 캘리브레이션

### 판정: 미정합

### 수정 필요

1. **Critical**: P1-2 system prompt 가 11 항목 문서 안에서 10 항목 엔진으로 선언됨  
   `prompts/p1-2_ten_items_extractor_v1.md:18-21`, `:253-259`

```diff
- 10 항목 구조화 추출 엔진
+ 11 항목 구조화 추출 엔진
```

2. **Critical**: P1-1 테스트 예시가 폐기 필드명을 사용  
   `prompts/p1-1_truth_classifier_v1.md:170`, `:183`, `:198`

```diff
- ten_items_filled.count: 10/10
+ eleven_items_filled.count: 10/11
```

예시 본문에 待機場所 언급이 없으면 기대값은 10/11 입니다.

3. **Critical**: p1-3 라벨링 가이드 전체가 v1.1 / 10 항목 임계값  
   `prompts/p1-3_labeling_guide.md:3`, `:13`, `:36`, `:51`, `:158`

```diff
- S4 ≥ 4 + 10 항목 ≥ 8 → ⭐⭐⭐⭐
+ S4 ≥ 4 + 11 항목 ≥ 9 → ⭐⭐⭐⭐
```

4. **High**: P1-2 の 待機場所 키워드 룰이 일본어에 치우침  
   `prompts/p1-2_ten_items_extractor_v1.md:77-81`

한국어 입력도 지원하므로 최소한 다음 패턴을 추가해야 합니다.

```diff
+ L1: "개인실", "완전 개인실", "충전", "조용", "프라이빗"
+ L2: "대기실", "큰 방", "커튼", "다른 사람 목소리", "상담실"
+ L3: "로비", "칸막이 없음", "시끄럽", "잡음", "50명"
```

또한 `個室ではない` 같은 부정문과 L1/L2/L3 키워드 동시 등장 시 precedence 를 정의해야 합니다.

5. **High**: 상대 날짜를 ISO 로 바꿀 기준 시각 누락  
   P1-2 는 `先週月曜` 를 ISO 8601 로 추출하라고 하지만 (`:95-97`) runner 는 P1-2 에 `review_text`, `language` 만 전달합니다 (`scripts/w2_ai_test.py:148-154`). `posted_at` 또는 `reference_datetime` 을 전달해야 합니다.

6. **High**: 등급 precedence 가 불명확  
   짧은 PR 리뷰는 `N3-1` 과 `P2-*` 를 동시에 만족합니다. calibration の `cal-008` 은 grade 2 를 기대합니다. `P1 > P2 > N3 > S5 > S4` 같은 우선순위를 명시해야 합니다.

7. **Medium**: N=15 gate の 이산값 설명 오류  
   `prompts/calibration_v1_2_additions.json:256` 은 待機場所 정확도 `≥80%` 를 `3 명시 케이스 중 2 이상` 으로 설명합니다. 2/3 은 66.7% 이므로 `3/3` 또는 gate `≥66.7%` 중 하나로 수정해야 합니다.

### N=15 gate 실현 가능성

- AI ↔ GT `≥70%`: N=15 에서는 최소 **11/15 = 73.3%** 가 필요합니다.
- curator ↔ GT `≥80%`: N=15 에서는 최소 **12/15 = 80%** 가 필요합니다.
- 현재는 runner 와 GT merge 가 미구현이므로 실제 측정 불가입니다.

### Cohen's κ

`demo/curator_jp.html:864-897` の linear weighted kappa 계산식은 맞습니다. 다만 curator demo 는 10 항목 구버전이고 (`:688`) 통과 gate 를 70% 로 적용합니다 (`:913`). p1-3 の curator gate 80% 와 일치시켜야 합니다.

---

## C. Codex 작업 명세서

### 판정: 미정합

### 수정 필요

1. **High**: Next.js 버전 결정 충돌  
   `tech_stack_decision.md:25`, `:31` 은 Next.js 16 을 채택했지만 `codex_tasks/c-1_nextjs_app_router_boilerplate.md:1`, `:19` 는 Next.js 14 를 강제합니다. 하나로 확정해야 합니다.

2. **High**: Bedrock model ID 오류  
   `codex_tasks/c-1_nextjs_app_router_boilerplate.md:133` の `apac.anthropic.claude-sonnet-4-6` 은 AWS 공식 model ID 가 아닙니다. Tokyo/Osaka geo inference 는 `jp.anthropic.claude-sonnet-4-6` 입니다.

3. **High**: C-3 OCR 기본 권장이 요구 언어를 지원하지 않음  
   `codex_tasks/c-3_receipt_ocr_validator.md:44`, `:63`, `:67` 은 Textract 가 ja/ko 지원이라고 쓰지만 AWS 공식 FAQ 는 지원 언어를 English, Spanish, Italian, Portuguese, French, German 으로 안내합니다. 일본어/한국어 OCR gate 에 Textract 를 기본값으로 둘 수 없습니다.

4. **High**: Tier 3 무비용 정책과 OTP/OCR task 충돌  
   handoff 는 Anthropic API, Cloud Vision OCR, Twilio SMS 를 금지합니다. Supabase phone login 도 SMS provider 가 필요하므로 (`codex_tasks/c-4_auth_flow.md:21`, `:66-70`) SMS OTP 를 Phase 2 필수 gate 로 유지하면 무비용 정책을 충족할 수 없습니다.

   결정이 필요합니다.

   - Phase 1/Tier 3: OAuth 만 사용, phone verification 은 deferred 또는 mock
   - Phase 2 유료 허용 시점: SMS provider 와 OCR provider 예산 승인 후 활성화
   - OCR cost-free MVP: 업로드 + 수동 curator 검증, 자동 OCR 은 deferred

5. **High**: v1.3 활용 SQL の JSON path 오류  
   `codex_tasks/c-2_v1_3_patch_wait_environments_hashigo.md:222-223`, `:253` 은 `wait_time.total_minutes` 를 읽습니다. P1-2 schema 는 `items.wait_time.value.total_minutes` 입니다.

```diff
- r.items_jsonb->'wait_time'->>'total_minutes'
+ r.items_jsonb->'wait_time'->'value'->>'total_minutes'
```

6. **High**: seed SQL 이 실행 불가  
   `codex_tasks/c-2_v1_3_patch_wait_environments_hashigo.md:202-209` の `"..."`, `'[...]'` 는 유효한 uuid/jsonb seed 가 아닙니다. 실제 clinic UUID subquery 를 넣어야 acceptance criterion 을 만족합니다.

7. **High**: FK 만으로 cross-entity 정합성을 보장하지 못함  
   review 가 다른 clinic の `wait_environment_id`, 다른 author の `hashigo_session_id`, 다른 clinic の `procedure_id` 를 연결할 수 있습니다. INSERT/UPDATE validation trigger 또는 API transaction 검증을 추가해야 합니다.

8. **Medium**: RLS 요구는 있으나 구현 패턴이 부족  
   `curator_finalized_grade` 만 수정 허용 같은 column-level 제한은 RLS 만으로 해결되지 않습니다 (`codex_tasks/c-2_supabase_schema.md:180`). column grant, SECURITY DEFINER RPC, server-only service role 중 하나를 명시해야 합니다.

### 시크릿

실제 credential 패턴은 발견되지 않았습니다. `.env.example` の 변수명 placeholder 정책은 적절합니다.

---

## D. 데모 8 종 + UX

### 판정: 부분 정합

### 정합

- 7 clinic の `id`, `avg_wait`, L1/L2/L3, pain multiplier 는 clinics / heatmap / planner 에서 일치합니다.
- `苦痛総合 = avg_wait × pain_score` 는 clinics 와 planner 에서 동일합니다.
- 모든 demo HTML 은 UTF-8 strict decode 성공, `<meta charset="utf-8">`, viewport, mobile media query 를 포함합니다.
- local HTML link scan 은 통과했습니다.

### 수정 필요

1. **Medium**: heatmap の 표시 평균과 42 셀 평균이 다름  
   `demo/heatmap_jp.html:351-458`

| clinic | 표시 avg_wait | heatmap 셀 평균 |
|---|---:|---:|
| c-001 | 92 | 99 |
| c-002 | 47 | 50 |
| c-003 | 110 | 126 |
| c-004 | 175 | 185 |
| c-005 | 65 | 78 |
| c-006 | 145 | 162 |
| c-007 | 45 | 48 |

표시 평균을 matrix 에서 계산하거나 mock 데이터 생성 기준을 통일해야 합니다.

2. **Low**: `c-005` 이름 공백 불일치  
   `demo/clinics_jp.html:655`, `demo/heatmap_jp.html:416` 은 `明洞・観光客 向けクリニック`, `demo/planner_jp.html:417` 은 `明洞・観光客向けクリニック` 입니다.

3. **Medium**: 접근성 보완 필요  
   기본 semantic `<main>` 과 모바일 대응은 있습니다. 다만 동적 `×` 버튼은 accessible name 이 없습니다.

```diff
- <button class="remove-btn" data-remove="${i}">×</button>
+ <button class="remove-btn" data-remove="${i}" aria-label="削除">×</button>
```

대상 예: `demo/planner_jp.html:441`, `demo/heatmap_jp.html:570`, `demo/clinics_jp.html:860`.

---

## E. 담당자 송부 자료 + 미팅 운영

### 판정: 부분 정합

### 수정 필요

1. **High**: 송부 전 날짜 요일 수정  
   `_handoff/meetings/2026-06-01_meeting_proposal_jp.md:56-58`, `:105`, `:160`, `:245`

2. **Medium**: 20 분 협의표가 실제로는 25 분  
   `_handoff/meetings/2026-06_meeting_agenda_jp.md:130` 은 5 건 × 4 분이라고 쓰지만 `:136-140` 은 각 5 분입니다. 당일 30 분을 지키려면 각 4 분으로 고쳐야 합니다.

3. **Medium**: 사전 자료 5-10 분과 목록 합계 불일치  
   `_handoff/2026-06_meeting_agenda_jp:23-26` の 개별 시간 합계는 12 분입니다. 필수는 brief HTML 1 개 5 분, 나머지는 optional 로 분리하는 편이 현실적입니다.

4. **Low**: v3 비교표에 60 분 MTG 잔존  
   `_handoff/meetings/2026-06-01_meeting_proposal_jp.md:256`

```diff
- 「60 分 MTG, 候補日 3 안」
+ 「30 分 MTG, 候補日 3 안」
```

5. **Low**: brief Mermaid 는 local source 기준 호환 가능성이 높으나 실제 render 미검증  
   `demo/mtg_briefing_jp.html:11`, `:671`, `:736`, `:1050` 에 Mermaid 10 CDN + `startOnLoad` 설정이 있습니다. local mirror 와 `_handoff` mirror の SHA-256 은 동일했습니다. 실행 환경에서 CDN 로드와 실제 렌더를 브라우저로 한 번 확인해야 합니다.

### 송부 메시지 톤

v3 메인 버전은 정보량이 많습니다. 담당자가 URL 1 개, 일정 번호 1 개, L1/L2/L3 OK/NG 1 개만 답하면 되도록 구성한 점은 적절합니다. 실제 Slack 송부에는 B 단축 버전을 본문으로 쓰고 상세 설명은 thread 로 분리하는 편이 1.5 분 목표에 더 맞습니다.

---

## 검증 실행 기록

실행 완료:

- JSON parse: calibration JSON 3 파일 모두 성공
- Python syntax: `python -m py_compile scripts/w2_ai_test.py` 성공
- UTF-8 strict decode: workspace 50 파일 성공, U+FFFD 없음
- local demo link scan: 성공
- demo mirror hash: `demo/mtg_briefing_jp.html` 과 `_handoff/meetings/mtg_briefing_jp.html` 동일
- secret pattern scan: 실제 credential 패턴 없음
- 날짜 검증: PowerShell `Get-Date` 로 2026-06-09/11/13 요일 확인

미검증:

- Anthropic API 실행: Tier 3 무비용 정책 때문에 실행하지 않음
- Supabase migration: 아직 구현 파일이 없으므로 실행 불가
- live Cloudflare Pages: 현재 실행 환경에서 TLS receive 오류로 접속 검증 불가
- Mermaid 브라우저 렌더: local parser 미설치, live 접속 불가로 미검증

## 외부 공식 문서

- AWS Claude Sonnet 4.6 Bedrock model IDs: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-6.html
- Amazon Textract FAQ: https://aws.amazon.com/textract/faqs/
- Supabase Phone Login: https://supabase.com/docs/guides/auth/phone-login/twilio/
