# Codex Task C-5: RAG 검증사례 검색 보조

> **상응 Phase**: P2 (검증 AI 고도화) · 설계: [`_handoff/product/2026-06-20_검증AI_고도화_RAG_라우터_메타프롬프트.md`](../_handoff/product/2026-06-20_검증AI_고도화_RAG_라우터_메타프롬프트.md)
> **목적**: 검증 DB(검증 완료 리뷰)+골든셋에서 유사 사례를 검색해 판정 프롬프트에 동적 few-shot으로 주입 → 「검증 자산의 복리」 구현.
> **단일 사실**: framework_spec.json(v1.4·11항목·gates).

## 1. Scope
### IN
- pgvector 확장 활성화(Supabase) + `reviews.embedding vector(1536)` + `golden_set` 테이블·embedding.
- 임베딩 파이프: 리뷰 본문 → Bedrock Titan Embeddings → 저장.
- 검색 함수: 신규 리뷰 임베딩 → 코사인 유사 **top-K(검증완료 + 골든셋)** 회수(라벨 포함).
- 프롬프트 주입: p1-1/p1-2에 「유사 검증 사례」 블록 동적 삽입(고정 few-shot 대체).
### OUT
- 임베딩 모델 파인튜닝(Phase 3). 멀티모달(이미지) 검색.

## 2. Acceptance Criteria
1. `reviews`·`golden_set`에 embedding 컬럼 + ivfflat 인덱스 생성.
2. 임베딩 함수가 리뷰 본문→1536차원 벡터 저장(Bedrock Titan).
3. 검색 함수가 신규 입력에 대해 top-K 유사 검증사례(라벨·시그널 포함) 반환.
4. p1-1 프롬프트에 유사 사례 주입 시 일치율이 고정 few-shot 대비 **하락하지 않음**(N=50 정답셋 회귀).
5. 검증 DB 증가 시 검색 품질 향상 측정 훅(주간).

## 3. 데이터모델
```sql
CREATE EXTENSION IF NOT EXISTS vector;
ALTER TABLE reviews ADD COLUMN embedding vector(1536);
CREATE INDEX idx_reviews_embedding ON reviews USING ivfflat (embedding vector_cosine_ops) WITH (lists=100);

CREATE TABLE golden_set (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  source text,                  -- calibration_n15 / n50 등
  body text NOT NULL,
  gold_grade text NOT NULL,     -- 본음 5단계 정답
  gold_signals jsonb,
  framework_version text NOT NULL,  -- 데이터 출처(v1.3/v1.4) 보존
  embedding vector(1536)
);
```

## 4. 주의 (보존 경계)
- golden_set.framework_version은 **데이터 출처**(거짓 정합 금지). N=50 재라벨 시 v1.4 승격.
- 검색 결과 라벨이 구버전 기준이면 가중치 낮춤(메타데이터 필터).

## 5. 게이트
- 🟢 지금: 본 스펙·데이터모델 확정.
- 🔴 Phase 2: Bedrock 임베딩 실호출·검색 가동(예산 승인 후).

## 6. OSS 채용 옵션 (자체구현 대안 · Phase 2)
> 본 c-5(pgvector RAG)는 표준 OSS로 가속 가능(셀프호스트=개인정보·중립·외부의존 최소 정합):
> - **RAGFlow**(Apache·Docker): RAG+Agent 결합 엔진. 검증 리뷰 인입→청킹→pgvector→검색·**근거 인용** 즉시 구축. 인용 표시가 핵심인 우리 검증 사업에 적합.
> - **LlamaIndex**(MIT): pgvector 인덱스·쿼리엔진·라우터. 경량 통합.
> 자체구현 vs 채용 의사결정은 예산 승인 시점에. (리서치: [`오픈소스_환경맥락_리서치`](../_handoff/product/2026-06-20_오픈소스_환경맥락_리서치.md))
