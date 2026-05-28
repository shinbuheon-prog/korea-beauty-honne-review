# scripts/

Phase 1 작업용 스크립트 모음. Python 3.10+ 권장.

## 셋업

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install anthropic>=0.40.0
```

## 환경 변수

코드에는 시크릿 평문 작성 금지. 다음 환경 변수를 사전 설정 (memory feedback `secrets_no_plaintext`):

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

## 스크립트 일람

### `w2_ai_test.py` — W2 (6/4-6/10) AI 동작 확인

P1-1 (진위 판별) + P1-2 (10항목 추출) 프롬프트를 `prompts/calibration_set_n10.json` 10건에 적용 → ground_truth 와 일치율 측정.

**실행 예**:

```bash
# 전체 실행 (10건 × 2 프롬프트 = 20 호출)
python scripts/w2_ai_test.py

# Dry run (API 호출 없이 프롬프트 로드만 검증)
python scripts/w2_ai_test.py --dry-run

# P1-1 만 실행
python scripts/w2_ai_test.py --only=p1-1

# 특정 케이스만
python scripts/w2_ai_test.py --cases=cal-001,cal-005
```

**출력**:
- `scripts/_results/w2_ai_test_<UTC_ISO>.json` — raw results
- `scripts/_results/w2_ai_test_<UTC_ISO>.md` — markdown summary

**Phase 1 통과 게이트**:
- AI v1 ↔ ground_truth 일치율 ≥ 70% (framework v1.1 §8)
- 미달 시 mismatch 분석 → 프롬프트 시그널 임계값 조정 → 재테스트

**예상 비용** (10건 × 2 프롬프트, Sonnet 4.6):
- 시스템 프롬프트 캐싱 적용 시 약 $0.30-0.50 / 회 (최초)
- 캐시 적중 후 재실행 시 약 $0.10-0.15

## `_results/`

테스트 결과 JSON + Markdown 저장 디렉토리. .gitignore 에 등록 권장 (외부 공유 자료 아님).

## 향후 추가될 스크립트

| 시점 | 스크립트 | 역할 |
|---|---|---|
| W3 | `w3_demo_static_html.py` | calibration 10건을 정적 HTML 데모로 렌더링 |
| W5 | `w5_real_review_ingest.py` | SNS 모집으로 받은 real 리뷰를 AI 판정 → DB |
| W9-10 | `w9_curator_iaa.py` | 큐레이터 N=2 일치율 (Cohen's kappa) 계산 |
