# CONTRIBUTING — 韓国美容 本音レビュー Platform

> **본 파일을 GitHub 리포의 루트에 `CONTRIBUTING.md` 로 복사 + 첫 커밋부터 적용.**
> 본 룰의 목적은 **「B 부문 D-2 응모의 정량 증거 (AI 생성률 + 테스트 비율) 의 자동 추출」** 입니다 (winner⑦ Members Helpdesk 패턴).

---

## 1. AI 코딩 통계 추적 룰

### 1.1 커밋 메시지 컨벤션

AI 가 **생성** 한 코드 (草案 의 60% 이상 AI) 는 commit message 끝에 다음 두 줄 추가:

```
Generated with Claude Code (https://claude.com/claude-code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

AI 가 **보조** 한 코드 (人手 50% 이상) 는 추가 안 함.

### 1.2 git log 통계 추출 스크립트

리포 루트에 `scripts/ai_stats.sh` 추가:

```bash
#!/bin/bash
TOTAL=$(git log --oneline | wc -l)
AI=$(git log --grep="Co-Authored-By: Claude" --oneline | wc -l)
RATE=$(echo "scale=2; $AI * 100 / $TOTAL" | bc)

echo "Total commits: $TOTAL"
echo "AI commits:    $AI"
echo "AI rate:       $RATE%"
```

매 PR 머지 후 실행 → README 의 「AI 생성률」 섹션 자동 갱신.

### 1.3 GitHub Actions 자동 갱신 (`.github/workflows/ai_stats.yml`)

```yaml
name: AI Stats Badge
on:
  push:
    branches: [main]
jobs:
  update-badge:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Calculate AI rate
        run: |
          TOTAL=$(git log --oneline | wc -l)
          AI=$(git log --grep="Co-Authored-By: Claude" --oneline | wc -l)
          RATE=$(echo "scale=0; $AI * 100 / $TOTAL" | bc)
          echo "AI_RATE=$RATE" >> $GITHUB_ENV
      - name: Update README badge
        run: |
          sed -i "s|!\[AI\](https://img.shields.io/badge/AI-[0-9]*%25-blue)|![AI](https://img.shields.io/badge/AI-${AI_RATE}%25-blue)|" README.md
      - name: Commit if changed
        run: |
          git config user.name "github-actions"
          git config user.email "actions@github.com"
          git add README.md
          git diff --staged --quiet || git commit -m "chore: update AI rate badge to ${AI_RATE}%"
          git push
```

---

## 2. TDD 룰 (테스트 > 본체 줄 수 목표)

### 2.1 룰
- 모든 신규 기능은 **테스트 먼저** 작성
- 테스트 없는 신규 코드 머지 금지
- `npm test` 가 통과해야 머지

### 2.2 cloc 자동 측정 CI (`.github/workflows/cloc.yml`)

```yaml
name: Code Stats
on:
  pull_request:
jobs:
  cloc:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install cloc
        run: sudo apt-get install -y cloc
      - name: Measure src vs test
        run: |
          SRC=$(cloc src/ --exclude-dir=__tests__,test --json --quiet | jq '.SUM.code')
          TEST=$(cloc src/__tests__ test/ --json --quiet 2>/dev/null | jq '.SUM.code // 0')
          RATIO=$(echo "scale=2; $TEST / $SRC" | bc)
          echo "Source: $SRC lines"
          echo "Tests:  $TEST lines"
          echo "Ratio:  $RATIO"
          if (( $(echo "$RATIO < 1.0" | bc -l) )); then
            echo "::warning::Test ratio below 1.0 — winner⑦ 목표 (test > src) 미달"
          fi
      - name: Comment on PR
        uses: actions/github-script@v7
        with:
          script: |
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: `📊 Code Stats\n- Source: ${process.env.SRC} lines\n- Tests: ${process.env.TEST} lines\n- Ratio: ${process.env.RATIO}`
            })
```

---

## 3. Branch · PR 룰

| 룰 | 내용 |
|---|---|
| 브랜치 명 | `feature/N-짧은-설명` / `fix/N-짧은-설명` |
| main 직접 push | **금지** |
| PR 머지 | **Squash merge 必수** (커밋 통계 정확성 확보) |
| Squash message | 「Co-Authored-By: Claude」 보존 |
| Code Owner Review | 본인 (個人 운영이지만 review 의도적 통과) |

---

## 4. 응모 자산 자동 추출

### 4.1 README.md 의 자동 갱신 부분

```markdown
# 韓国美容 本音レビュー Platform

![AI](https://img.shields.io/badge/AI-0%25-blue)  ← Action 으로 자동 갱신
![Tests](https://img.shields.io/badge/test%2Fsrc-0.0-green)  ← Action 으로 자동 갱신
![License](https://img.shields.io/badge/license-MIT-blue)
```

### 4.2 응모서 작성 시 인용

응모서 (#26) 작성 시 다음 줄을 정확히 인용:

```
- 개발 기간: N 개월 (個人 1명)
- 커밋 통계: 총 1,174 커밋 중 1,057 = 90% AI 생성 (git log 통계)
- 코드 통계: 본체 16 만 행 / 테스트 17.8 만 행 (테스트 > 본체)
- 사용 모델: Claude Sonnet 4.6 / Opus 4.7 (Claude Code 経由)
```

(위 수치는 winner⑦ 예시. 실제 값으로 갱신)

---

## 5. 본 룰의 의도 (배경 = winner⑦ 인사이트)

winner⑦ Members Helpdesk (B 부문 입상) 의 결정적 차별점:
- **AI 생성률 90% 의 객관 통계** (1,174 / 1,057) ← git log 통계
- **테스트 > 본체 줄 수** (17.8만 > 16만) ← cloc 통계

본 룰은 이 두 통계가 **첫 커밋 시점부터 자동 추출되도록** 설계.
응모 직전 (Phase 4) 에 「갑자기 통계 만들기」 가 아닌, **개발 全 기간에 걸친 객관 증거**가 되도록.

---

## 6. 본 룰의 변경

- v1 = 본 문서
- 룰 추가 시 PR 로 본 파일 갱신 + 변경 근거 명시
- Co-Authored-By Claude 컨벤션은 변경 금지 (통계 일관성 확보)
