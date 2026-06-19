#!/usr/bin/env bash
# D3: demo/docs ↔ _handoff 사본 동기화 점검 (반복 사각 방지)
# 사용: bash scripts/check_doc_sync.sh   (워크스페이스 루트 기준)
cd "$(dirname "$0")/.." || exit 2

pairs=(
  "demo/docs/architecture_jp.md:_handoff/product/architecture_jp.md"
  "demo/docs/auxiliary_demo_jp.md:_handoff/product/auxiliary_demo_jp.md"
  "demo/docs/output_sample_kbeauty_clinic1_jp.md:_handoff/product/output_sample_kbeauty_clinic1_jp.md"
  "demo/docs/business_plan_5y_jp.md:_handoff/strategy/business_plan_5y_jp.md"
  "demo/docs/execution_plan_jp.md:_handoff/strategy/execution_plan_jp.md"
  "demo/docs/market_research_numbers_jp.md:_handoff/strategy/market_research_numbers_jp.md"
  "demo/docs/marketing_strategy_jp.md:_handoff/strategy/marketing_strategy_jp.md"
)

fail=0
for p in "${pairs[@]}"; do
  a="${p%%:*}"; b="${p##*:}"
  if [ ! -f "$a" ] || [ ! -f "$b" ]; then echo "? 누락: $a 또는 $b"; fail=1; continue; fi
  if ! diff -q "$a" "$b" >/dev/null 2>&1; then echo "⚠ 불일치: $a  ↔  $b  (수정 후 다른 쪽도 동기화 필요)"; fail=1; fi
done

if [ $fail -eq 0 ]; then echo "✅ 전 사본(7쌍) 동기화 OK"; else echo "→ 위 쌍을 동기화하세요: cp <정본> <사본>"; fi
exit $fail
