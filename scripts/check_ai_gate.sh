#!/usr/bin/env bash
# L6 — AI 검증 게이트 무결성(API 무관·cost-free)
# 「AI↔검증자 일치율 ≥70% · 큐레이터 IAA ≥80%」 게이트가 spec·스크립트·골든셋에
# 보존됐는지 push/PR마다 회귀 감시. 실제 AI 일치율 측정(키·비용 필요)은 로컬 w2_ai_test.py로.
# 표준 대안: DeepEval(G-Eval) — scripts/w2_ai_test.py docstring 참조.
set -e
cd "$(dirname "$0")/.."
fail=0

# 1. framework_spec 게이트 임계 불변(0.70 / 0.80)
grep -q '"ai_gt_agreement_min": 0.70' framework_spec.json || { echo "❌ ai_gt_agreement_min 0.70 누락/변형"; fail=1; }
grep -q '"curator_iaa_min": 0.80'     framework_spec.json || { echo "❌ curator_iaa_min 0.80 누락/변형"; fail=1; }

# 2. 검증 파이프 스크립트 존재(일치율·IAA 측정기)
for s in scripts/w2_ai_test.py scripts/w9_curator_iaa.py scripts/calibration.py; do
  [ -f "$s" ] || { echo "❌ 검증 스크립트 누락: $s"; fail=1; }
done

# 3. calibration 골든셋 JSON 유효(ground_truth 원천)
for f in prompts/calibration_set_n10.json prompts/calibration_v1_3_patch.json; do
  python3 -c "import json,sys; json.load(open('$f',encoding='utf-8'))" 2>/dev/null \
    || { echo "❌ 골든셋 JSON 깨짐: $f"; fail=1; }
done

# 4. w2_ai_test 게이트 임계(≥70%)가 코드에 보존
grep -q "0.70\|0\.7\b\|≥ 70%\|>= 70" scripts/w2_ai_test.py || echo "::warning::w2_ai_test 게이트 임계 표기 확인 권장"

if [ $fail -eq 0 ]; then
  echo "✅ L6 AI 검증 게이트 무결성 OK — 일치율≥70%·IAA≥80%·파이프·골든셋 보존"
else
  echo "❌ L6 실패 — AI 검증 게이트가 훼손됨(검증 정밀도 회귀 위험)"
  exit 1
fi
