#!/usr/bin/env bash
# 메타프롬프트: framework single source(framework_spec.json) ↔ 하위 산출물 드리프트 검증
# Codex가 verify-spec에서 4회전 잡던 버전 드리프트를 상시 자동화.
# 사용: bash scripts/check_framework_sync.sh   (워크스페이스 루트 기준)
cd "$(dirname "$0")/.." || exit 2

SPEC=framework_spec.json
ver=$(grep -oE '"version":[[:space:]]*"v[0-9.]+"' "$SPEC" | grep -oE 'v[0-9.]+')
fail=0
echo "■ single source: $SPEC ($ver)"

# 1. framework 본체 헤더 버전 일치
if ! grep -q "「本音5段階」 $ver" framework_v1.md; then echo "⚠ framework_v1.md 헤더 ≠ $ver"; fail=1; fi

# 2. 살아있는 프롬프트의 기준참조가 구버전이면 드리프트 (역사 표기 'v1.3 신설/NEW'는 제외)
for f in prompts/p1-1_truth_classifier_v1.md prompts/p1-2_ten_items_extractor_v1.md prompts/p1-3_labeling_guide.md; do
  if grep -nE "framework v1\.(2|3)\b" "$f" >/dev/null 2>&1; then echo "⚠ $f: 구버전 기준참조(framework v1.2/1.3)"; fail=1; fi
done

# 3. wait_time band enum 정합 (p1-2 출력 스키마)
for b in under_30 30_60 60_120 over_120; do
  if ! grep -q "$b" prompts/p1-2_ten_items_extractor_v1.md; then echo "⚠ p1-2: band '$b' 누락"; fail=1; fi
done

# 4. deprecated total_minutes 가 출력 스키마(따옴표 키)로 잔존하면 드리프트 (legacy 금지 注記는 백틱이라 제외)
if grep -q '"total_minutes"' prompts/p1-2_ten_items_extractor_v1.md; then echo "⚠ p1-2: \"total_minutes\" 출력 스키마 잔존"; fail=1; fi

# 5. 11항목 키 정합 (p1-2 스키마에 핵심 키 존재)
for k in wait_environment wait_time revisit_intent; do
  if ! grep -q "\"$k\"" prompts/p1-2_ten_items_extractor_v1.md; then echo "⚠ p1-2: 항목 키 '$k' 누락"; fail=1; fi
done

if [ $fail -eq 0 ]; then echo "✅ framework $ver ↔ 프롬프트 정합 (드리프트 0)"; else echo "→ 드리프트 발견: framework_spec.json 기준으로 동기화하세요"; fi
exit $fail
