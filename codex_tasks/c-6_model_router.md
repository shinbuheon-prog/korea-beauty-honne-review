# Codex Task C-6: 모델 라우터 (난이도·비용 게이팅)

> **상응 Phase**: P2 (검증 AI 고도화) · 설계: [`_handoff/product/2026-06-20_검증AI_고도화_RAG_라우터_메타프롬프트.md`](../_handoff/product/2026-06-20_검증AI_고도화_RAG_라우터_메타프롬프트.md)
> **목적**: 검증 작업을 난이도·신뢰도 기반으로 3단 라우팅 → 비용↓·큐레이터 부하↓·품질 유지.
> **단일 사실**: framework_spec.json(gates: ai_gt_agreement_min 0.70, curator_iaa_min 0.80).

## 1. 3단 라우팅 로직
```
입력 리뷰
  │
  ▼ [Tier 1] Haiku 스크리닝 (저비용·고속)
  │   conf ≥ 0.90 ───────────────▶ 확정 (사람·Sonnet 불필요)
  │   conf 0.50 ~ 0.90 ┐
  │   conf < 0.50      │ 또는 엣지 신호(Case D/E/F·needs_curator)
  ▼                    │
  [Tier 2] Sonnet 정밀 (RAG few-shot 주입)
  │   conf ≥ 임계(τ) ──▶ 확정
  │   미달 ─────────────────────────┐
  ▼                                 │
  [Tier 3] 큐레이터 HITL ◀───────────┘
```

## 2. Scope
### IN
- Tier 1 Haiku 분류기(p1-1 경량 버전) + confidence 산출.
- 라우팅 결정 함수: conf·엣지 신호 → tier 분기.
- Tier 2 Sonnet(c-5 RAG 결합).
- 임계값 설정(τ)·운영 조정 훅(주간 일치율 기반).
- 비용·분포 로깅(tier별 처리 비율).
### OUT
- 동적 모델 선택(타 벤더). 자동 임계 학습(Phase 3).

## 3. Acceptance Criteria
1. Haiku 스크리닝이 confidence(0~1) 반환.
2. 라우터가 conf·엣지 신호로 tier 1/2/3 정확 분기.
3. **전체 일치율 ≥70%(gates) 유지**하면서 Tier 1 처리 비율 ≥50% 달성(비용 절감).
4. needs_curator·엣지(Case D/E/F)는 conf 무관 Tier 3 직행.
5. 주간 일치율<70% 시 임계 τ 보수화(품질 우선) 알림.

## 4. 운영 규칙
- **품질 우선 원칙**: 비용 절감이 일치율 게이트를 깨면 임계 보수화. 게이트가 비용보다 우선.
- 엣지 케이스(framework Case D/E/F)는 항상 사람 — 자동화 안 함.

## 5. 게이트
- 🟢 지금: 본 스펙·임계 설계 확정.
- 🔴 Phase 2: Bedrock Haiku/Sonnet 실호출·라우팅 가동.

## 6. OSS 채용 옵션 (자체구현 대안 · Phase 2)
> 본 c-6(Haiku→Sonnet 3단 conf 라우팅)은 **LiteLLM**(MIT·셀프호스트)으로 자체구현 불필요:
> - 100+ LLM 통합 API(**Bedrock·Anthropic**), 라우팅·로드밸런싱·**폴백**·spend 추적·가드레일·virtual key.
> - 우리 3단 라우팅을 LiteLLM router 정책으로 선언, 비용추적·폴백을 표준화. CPU 경량(작은 인스턴스에 vLLM/API 앞단).
> 선택 기준: 라우터+비용관리를 한 번에. (리서치 참조)
