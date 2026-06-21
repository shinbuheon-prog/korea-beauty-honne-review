# Codex Task C-9: 클리닉 인텔리전스 집계 뷰 (B2B 세일즈 인텔리전스 씨앗)

> **상응 Phase**: PoC 씨앗(집계 1지표·게이트 무관) → Phase 2(B2B SaaS) · 설계: [`B2B_세일즈_인텔리전스_SaaS_전략세션`](../_handoff/strategy/2026-06-21_B2B_세일즈_인텔리전스_SaaS_전략세션.md)
> **벤치마크**: Sansan(데이터화 정밀도=해자)·Sales Marker(인텐트 신호). **신규 데이터 수집 0** — 기존 검증 마스터(c-2) 위 read-only 집계.
> **법무 게이트**: §11 씨앗(집계 뷰·data_coverage)은 게이트 무관. **인텐트 로그·라이선스 API·세일즈 추천은 의뢰서 쟁점4-d(R1 알선 경계)·6/22 회신 후**.

## 1. Scope
### IN (3계층)
- **L1 수집·검증**(현 PoC 그대로·무변경): `reviews(grade·items_jsonb·signals_jsonb·band·confidence)`·`receipts`. 큐레이터 IAA≥80% 통과분만.
- **L2 인텔리전스**(신규·얇은 집계층) — `clinic_intelligence` materialized view(클리닉당 1 row):
  - 검증리뷰수 / 본음비율 / 평균 grade(검증가중)
  - **`data_coverage` = 11항목 평균 충족률**(Sansan식 데이터화율 = 모방장벽)
  - 待ち band 분포·통증종합지표·시술별 만족도
  - `demand_signal`(인텐트) = 문진→추천 노출수 / 예약전환 〔🔴 인텐트 로깅은 게이트 후〕
- **L3 노출**(전부 read-only·집계치):
  - ① B2B 대시보드(클리닉용)
  - ② 데이터 라이선스 API(`/v1/intelligence`·집계만·원문 0)
  - ③ 세일즈 추천(**내부 영업 우선순위**: demand_signal↑ ∩ data_coverage↓)

### OUT (불변 규칙·법무)
- 광고비로 순위/노출 가중(중립성 붕괴) — **`clinic_intelligence`에 광고/결제 컬럼 자체를 두지 않음**(구조적 보장).
- 개인 PII(authors·receipts) L3 노출 — L1 격리.
- **「개별 환자/리드를 클리닉에 매칭·송객」**(R1 알선) — 데이터 상품과 송객 상품 방화벽 분리.

## 2. Acceptance Criteria
- [ ] `clinic_intelligence` 집계 뷰: 신규 수집 0·기존 `reviews` 위 materialized view.
- [ ] `data_coverage`(11항목 충족률) 산출·PoC부터 누적.
- [ ] L3 API: N≥k(예 k=5) 미만 셀 마스킹(재식별 방지)·원문 0건.
- [ ] 중립성: 광고/결제 컬럼 부재를 스키마로 증명. 순위에 demand_signal 미반영.
- [ ] 세일즈 추천 = "누구에게 SaaS 영업"(내부)이지 "누구를 상위 노출" 아님 — 문서·코드 분리.

## 3. 구현 단계
### 🟢 PoC 1순위 (게이트 무관·신규수집 0)
```sql
CREATE MATERIALIZED VIEW clinic_intelligence AS
  SELECT clinic_id,
         count(*) FILTER (WHERE grade>=4 AND status='published') AS honne_cnt,
         avg(filled_count)/11.0 AS data_coverage,        -- Sansan식 데이터화율
         mode() WITHIN GROUP (...) AS dominant_wait_band,
         jsonb_agg(...) AS procedure_satisfaction
  FROM reviews GROUP BY clinic_id;   -- 기존 마스터 위·0 신규수집
```
- 데모 카운터(「검증 통과 N / PR 비공개 N」·PRODUCT §3-3)를 이 뷰에서 산출 → B2C 신뢰 가시화 + B2B 토대 겸함.

### 🟡 MVP (게이트 후)
- `demand_signal`: 문진 STEP 고민키워드→추천 clinic_id 카운트(append-only 로그·익명).
- `sales_score = w1·demand_signal + w2·(1-data_coverage) - w3·already_partner`(룰베이스·LLM 불요).

### 🔵 Phase 2
- 라이선스 API(Next route·순수 SQL·k-익명·rate limit) — **LiteLLM 불요**.
- RAG 기반 Q&A(c-5·RAGFlow·pgvector). eval=DeepEval(인텔리전스 정확도 회귀).

## 4. 가드 (불변 규칙·법무 정합)
- **개인정보 방화벽**: L3는 `clinic_intelligence` 집계 row만. 소표본 k-익명 마스킹. (6/22 쟁점4-d ⓑ 확인 대상)
- **중립성 방화벽**: 광고/결제 컬럼 부재로 구조적 보장. 노출 순위에 demand_signal 미반영.
- **R1 알선 경계**(쟁점4-d ⓐ): 세일즈 추천=내부 우선순위, 개별 리드 송객 매칭 금지. **인텐트축(demand_signal)은 6/22 R1 적합 회신 후 가동**(미해소 시 data_coverage·집계만).

## 5. KPI
- `data_coverage` 평균(데이터화율·11항목 충족) · 검증 정밀도(일치율≥70% 불변·DeepEval) · PII/중립 가드 통과 · **신규수집 0**(린 보존).
