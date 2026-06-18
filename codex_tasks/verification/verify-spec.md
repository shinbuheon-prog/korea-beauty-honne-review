# [VERIFY-SPEC] 스펙 정합·버전 전파 교차검증

> Codex 외부검증역 태스크. **정형 탐지(grep) 기반.** 규약: [`../../AGENTS.md`](../../AGENTS.md)
> 트리거: "Codex 검증 스펙 {대상}" / 게이트: framework·prompt 개정 직후

## 입력
- 대상: `prompts/*`, `erd_v1.md`, `workflow_v1.md`, `codex_tasks/*`, framework 참조 문서 전체
- Claude의 주장: "framework v1.4 전 자료 전파 완료" ← **잔재를 grep으로 반증**

## 태스크 (정형 탐지)
1. **버전 잔재**: `grep -rn "v1\.3\|v1\.2"` → 구버전 잔존 시 REFUTED(결함② 재발 방지).
2. **금지 필드**: `grep -rn "トータル所要時間"` → v1.4에서 비수집인데 남아있으면 REFUTED.
3. **band enum 일관**: 待ち時間이 자유숫자(`\d+分`)가 아니라 **enum**(under_30/30_60/60_120/over_120)으로 통일됐는지 전 파일 확인.
4. **항목 수 정합**: 본음 5단계·11항목·5KPI가 자료 간 동일하게 기술되는지.
5. **prompt 캘리브레이션**: p1-1(truth_classifier)·p1-2(ten_items)의 few-shot·needs_curator 분기가 framework 정의와 일치하는지.

## 출력
- grep 히트 목록(파일:라인), 불일치 항목, `VERDICT`별 조치.

## 반드시 잡아야 할 패턴
- framework는 갱신됐는데 **하위 prompt·codex_task에 구버전 잔존**(결함②). 단일벤더가 「전파 완료」로 오인한 대표 케이스.
