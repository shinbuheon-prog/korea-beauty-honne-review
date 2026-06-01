# scripts/

Phase 1 작업용 스크립트 모음. Python 3.10+ 권장.

## ⚠ 비용 정책 (2026-05-28 결정)

본 프로젝트는 **Max 구독료 외 추가 비용 0 원** 원칙 (memory: `feedback_kbeauty_no_api_cost`).

- `w2_ai_test.py` 는 Anthropic 유료 API 호출 → **현재 deferred** (사용자가 명시적 OK 시에만 실행)
- 대신 [demo/v1_jp.html](../demo/v1_jp.html) 에서 `calibration_set_n10.json` 의 `ground_truth` 를 "AI 가 도달해야 할 출력" 으로 간주하여 데모 직접 활용
- 본격 API 호출은 Phase 2 후반 (실제 Web 운영 단계) 또는 클라이언트 측 비용 부담 결정 후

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

### `export_calibration_n15.py` — 정식 N15 산출물 생성

기존 N=10 + v1.3 patch + 추가 5건을 병합하고 정합성을 검증한 JSON을 생성.

```bash
python scripts/export_calibration_n15.py
```

### `w9_curator_iaa.py` — 큐레이터 A/B 일치율 계산

정식 N=15 라벨 결과 2개를 비교하여 등급 단순 일치율, linear weighted kappa, 시그널 IoU, 11항목 충실도 오차를 산출.

```bash
python scripts/w9_curator_iaa.py --write-template scripts/_results/curator_labels_template.json
python scripts/w9_curator_iaa.py curator_a.json curator_b.json --output scripts/_results/curator_iaa.json
```

### `preflight_validate.py` — 비용 없는 공통 검증

```bash
python scripts/preflight_validate.py
```

### `build_curator_n15.py` — 정식 N15 큐레이터 화면 생성

연습용 [demo/curator_jp.html](../demo/curator_jp.html) UI와 정식 N15 병합 데이터를 결합하여 별도 runner를 생성.
`preflight_validate.py` 실행 시에도 최신 상태로 자동 재생성.

```bash
python scripts/build_curator_n15.py
```

### `w2_ai_test.py` — W2 (6/4-6/10) AI 동작 확인

P1-1 (진위 판별) + P1-2 (11항목 추출) 프롬프트를 기존 N=10 + v1.3 patch + 추가 5건에 적용 → N=15 ground_truth 와 일치율 측정.

**실행 예**:

```bash
# 전체 실행 (15건 × 2 프롬프트 = 30 호출)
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
- AI v1 ↔ ground_truth 일치율 ≥ 70% (framework v1.3 §8, N=15 중 최소 11 건)
- 미달 시 mismatch 분석 → 프롬프트 시그널 임계값 조정 → 재테스트

**예상 비용** (15건 × 2 프롬프트, Sonnet 4.6):
- 시스템 프롬프트 캐싱 적용 시 약 $0.30-0.50 / 회 (최초)
- 캐시 적중 후 재실행 시 약 $0.10-0.15

## `_results/`

테스트 결과 JSON + Markdown 저장 디렉토리. .gitignore 에 등록 권장 (외부 공유 자료 아님).

## 향후 추가될 스크립트

| 시점 | 스크립트 | 역할 |
|---|---|---|
| W3 | `w3_demo_static_html.py` | calibration 15건을 정적 HTML 데모로 렌더링 |
| W5 | `w5_real_review_ingest.py` | SNS 모집으로 받은 real 리뷰를 AI 판정 → DB |
| W9-10 | `w9_curator_iaa.py` | 큐레이터 N=2 일치율 계산 결과를 운영 데이터로 축적 |
