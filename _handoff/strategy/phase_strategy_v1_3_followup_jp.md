# Phase 1 後続戦略 (v1.3 起点 / 2026-06-01 以降)

> **目的**: 既存 `phase_strategy_to_july_demo_jp.md` (v1.2 時点で凍結) を上書きせず、Codex 検証通過 + 担当者会議 (6/9-13) 直後から Phase 1 終了 (8 月末) までの **後続アクション** を新規にまとめる
> **作成**: 2026-06-01 / Claude
> **前提**: 設計案 v1.3 (11 項目 + 待機場所 + visited_at + はしご) 確定後 / Codex 検証反映済 / 担当者 Yi Natsumi CEO への提案 v3 送付済
> **基本方針**: Max 構読料以外 0 円 (Tier 3 無コスト維持) / 7 月中旬デモ目標 維持

---

## 1. 直近 14 日 アクションマップ (6/1 → 6/14)

| 日 | アクション | 担当 | 依存 | 完了条件 |
|---|---|---|---|---|
| 6/1 (月) | 担当者へ提案 v3 Slack 送付 | シン | — | 既送付済 ✅ |
| 6/1-6/3 | 担当者返信待ち中に Claude 側で本ドキュメント群作成 | Claude | — | 5 ファイル新規 (本書 + 3 件) ✅ |
| 6/2 (火) | preflight_validate.py 実行 → AI なしで N=15 整合性確認 | シン | calibration*.json | preflight 通過 |
| 6/3-6/4 | 担当者から会議日確定 + L1/L2/L3 OK サイン受領 | シン | 担当者返信 | 会議カレンダー確保 |
| 6/4 (木) | サービス名 確定反映 (`naming_decision_v1_3_jp.md` §4 一斉更新) | シン | 担当者 OK | p1-4 / index.html 修正完了 |
| 6/5 (金) | キュレーター 2 名候補 探索 開始 (在住日本人 LINE OC + Facebook) | シン | — | 候補 5 名以上抽出 |
| 6/6-6/8 (週末) | 一次連絡 DM 送付 (キュレーター候補 5 名) | シン | 候補リスト | 返信 3 名以上 |
| 6/9 / 11 / 13 のいずれか | 担当者 30 分会議 (事前 brief HTML 5-10 分) | シン + 担当者 | 提案 v3 返信 | L1/L2/L3 確定 + 6 オープン課題のうち 4 解決 |
| 6/10 (水) | 会議翌日に議事録 + 修正 framework v1.4 (もし出れば) 作成 | シン | 会議結果 | `_handoff/2026-06_meeting_minutes_jp.md` 新規 |
| 6/12 (金) | キュレーター 2 名 内定 + N=15 練習用 curator_n15_jp.html 共有 | シン | DM 返信 | 2 名内定 |
| 6/14 (日) | W2 終了レビュー: AI テストは依然 deferred、N=15 ground_truth を直接デモ活用継続 | シン | preflight 通過 | W3 移行可 |

> **クリティカルパス**: 担当者 OK サイン (6/3-6/4) → キュレーター候補 抽出 (6/5) → 会議実施 (6/9-13) → キュレーター 2 名 内定 (6/12)

---

## 2. Phase 1 残り 11 週間 (W3 → W12) 計画更新

`phase_strategy_to_july_demo_jp.md` の W1-W12 表は v1.2 時点の予定だった。本ドキュメントは v1.3 + Codex 検証反映後の差分のみ記載。

### 2.1 維持 (変更なし)

| Week | 期間 | 主目標 |
|---|---|---|
| W3 | 6/11-6/17 | デモ完成度向上 + 担当者会議結果反映 |
| W7 | 7/9-7/15 | **デモ会開催** (担当者 + 関係者 5-7 名) |
| W12 | 8/13-8/26 | Phase 1 終了 / Phase 2 着手判断 |

### 2.2 v1.3 追加 / 修正

| Week | 旧計画 | v1.3 後続 修正 |
|---|---|---|
| W2 (6/4-10) | AI テスト 実行 | **AI テストは Anthropic API 課金が発生するため deferred 継続**。preflight_validate.py + ground_truth 直接活用で 11 項目 + 待機場所の動作を 데모로 검증 |
| W3 (6/11-17) | サンプルデモ拡張 | **+ サービス名「ホネレビ」 一斉反映** / **+ 일본어 톤 polish 미적용 부분 (sns_first_posts_w4_jp.md) 점검** |
| W4 (6/18-24) | SNS 3 アカウント開設 | **+ ハンドル `@honne_kbeauty` 確保** (naming_decision §2) / **+ プロフィール画像作成 (Canva 무료)** |
| W5-W6 (6/25-7/8) | レビュアー 一次募集 (50 件目標) | **+ キュレーター 2 名 사전 학습 (curator_n15_jp.html N=15 라벨링) + IAA 측정 (w9_curator_iaa.py)**. キュレーター IAA ≥ 80% 통과해야 본 라벨링 진입 |
| W7 (7/9-15) | デモ会 | **+ デモ会で 待機場所 L1/L2/L3 + 苦痛総合 지표 시연** / **+ キュレーター 2 名 합격 결과 공유** |
| W8-W11 (7/16-8/12) | 본 라벨링 + 정확도 측정 | **+ N=200 측정에서 N=50 → N=200 으로 단계 확장** / **+ AI ↔ curator ↔ GT 3 면 일치율 추적** |
| W12 (8/13-26) | Phase 1 종료 평가 | **+ Phase 2 (Web 구축) 착수 가부 결정 1 페이지 사양 작성** |

---

## 3. リスクと対応策 (v1.3 후 추가)

| 리스크 | 발생 가능성 | 영향 | 대응책 | 트리거 |
|---|---|---|---|---|
| 担当者 회의에서 待機場所 L 분류가 NG | 中 | 中 | L1/L2/L3 외 4 段階案 (S-L1-L2-L3) 백업 준비 / framework v1.4 작성 | 회의에서 「3 段階では粗すぎる」 발언 |
| キュレーター 2 명 IAA < 80% | 中 | 高 | (a) framework v1.3 재학습 1 시간 / (b) 그래도 미달 시 캘리브레이션 N=15 の grade 분포 재구성 / (c) 큐레이터 교체 | W6 종료 시 측정 결과 |
| AI 테스트 deferred 가 데모회까지 영향 | 低 | 中 | ground_truth 가 정답 역할을 하므로 데모는 영향 없음. 단 W11 정확도 측정 단계에서 API 활성화 필요 → Phase 2 예산 조기 협の | W10 시점에 클라이언트 측 API 비용 부담 결정 미정 |
| サービス名 「ホネレビ」 가 商標 / SNS handle 衝突 | 低 | 中 | naming_decision §5 대체안 「韓国美容 ホンネ」 + 「ホンネレビ」 사전 준비 | 商標 검색 또는 X / IG 핸들 확보 시 |
| デモ会 7/15 까지 50 件 미달 | 中 | 中 | (a) 旅行者 セグメント 비율 ↑ (당초 30-40% → 50%) / (b) 데모회를 N=30-40 으로도 진행 (양보다 질 강조) | W6 종료 시 누적 < 25 件 |
| Codex 검증 보고서 §4 송부 메시지 요일 오류 미수정 | 既存 | 低 (이미 송부됨) | 회の 당일 「先週金曜の Slack で誤記がありました、正しくは 火/木/土 です」 と1 行追記で訂正 / 회의일이 결정되면 (월/수/금 3 안 중 어느 것이든) 实際 카렌더 등록 시 자동 정정 | 회의일 확정 시 |

---

## 4. Codex 検証で残った 미수정 항목 (의도적 미적용)

Codex 보고서 (codex_review_report_2026-06-01.md) の 권장 수정 중 다음은 **사용자 지시로 의도적 미적용**:

| 항목 | 보고서 위치 | 미적용 이유 | 향후 대응 |
|---|---|---|---|
| 송부 메시지 요일 오류 (月→火, 水→木, 金→土) | §4 Critical | `_handoff/meetings/2026-06-01_meeting_proposal_jp.md` 등 송부 자료 수정 금지 (사용자 지시) | 회の 일정 확정 시 카렌더 등록 단계에서 자동 정정 + 회の 모두에서 1 行 訂正 |

> Codex 가 제안한 그 외 모든 Critical / High / Medium 항목은 적용 완료.

---

## 5. 新規ファイル / 既存ファイル 마ップ (v1.3 後続)

```
workspace/
├ _handoff/
│  ├ phase_strategy_to_july_demo_jp.md          ← 既存 (v1.2 기준, 凍結 / NotebookLM 소스)
│  ├ phase_strategy_v1_3_followup_jp.md         ← 本書 (新規)
│  ├ naming_decision_v1_3_jp.md                 ← 新規 (サービス名 確定)
│  ├ japanese_polish_notes_v1_3.md              ← 新規 (일본어 톤 polish 기록)
│  ├ curator_n15_operations_jp.md               ← 新規 (큐레이터 N15 운영 절차)
│  ├ codex_review_report_2026-06-01.md          ← Codex 작성
│  ├ codex_review_request.md                    ← 既存
│  ├ 2026-06-01_meeting_proposal_jp.md          ← 既存 (修正禁止)
│  ├ 2026-06_meeting_agenda_jp.md               ← 既存
│  └ mtg_briefing_jp.html                       ← 既存 (修正禁止)
├ scripts/
│  ├ preflight_validate.py                      ← Codex 新規
│  ├ export_calibration_n15.py                  ← Codex 新規
│  ├ w9_curator_iaa.py                          ← Codex 新規
│  ├ build_curator_n15.py                       ← Codex 新規
│  ├ calibration.py                             ← Codex 新規 (공통 모듈)
│  └ w2_ai_test.py                              ← Codex 修正 (N=15 + eleven_items)
├ demo/
│  └ curator_n15_jp.html                        ← Codex 新規 (정식 N=15 큐레이터 화면)
└ framework_v1.md ~ codex_tasks/*               ← Codex 修正済
```

---

## 6. 7 月 デモ会 (W7) のシナリオ更新

기존 데모회 시나리오를 다음과 같이 v1.3 으로 확장:

### 6.1 데모회 アジェンダ (60 分 → 45 분 권장)

| 시간 | 내용 |
|---|---|
| 0-5 분 | Phase 1 W7 까지 진척 (1 페이지 슬라이드) |
| 5-15 분 | **데모 1**: v1_jp.html 에서 5 段階 + 11 項目 + 待機場所 시연 |
| 15-25 분 | **데모 2**: heatmap_jp.html / planner_jp.html 에서 苦痛総合 지표 시연 |
| 25-30 분 | **데모 3**: curator_n15_jp.html 에서 큐레이터 IAA 산출 시연 (실제 IAA 수치 발표) |
| 30-35 분 | **결과 보고**: 누적 레비유어 ○○ 명, 레비유어 ○○ 件, AI 정확도 deferred 상태 (Phase 2 API 활성화 후 측정) |
| 35-40 분 | Phase 2 (9 월〜) 착수 사양 1 페이지 발표 |
| 40-45 분 | Q&A |

### 6.2 데모회 통과 기준 (W7 종료 평가)

- ✅ 必須: 큐레이터 2 명 IAA ≥ 80% 결과 발표 가능 상태
- ✅ 必須: レビュー 30 件 이상 누적 (질 우선, 50 件 미달도 허용)
- ✅ 必須: 11 項目 + 待機場所 + 苦痛総合 の 3 つ全てがデモで 動く
- 推奨: 旅行者 セグメント 8 件 이상 (30% 비율 유지)
- 推奨: クリニック 7 곳 中 5 곳 이상에 L1/L2/L3 데이터 부착

---

## 7. Phase 2 (9 月〜) 着手 1 ページ プレビュー

Phase 1 종료 시 (8 月末) 발표할 Phase 2 사양の 핵심:

| 項目 | 内容 | 비용 영향 |
|---|---|---|
| Tech stack | Next.js 16 + Supabase + AWS Bedrock (Tokyo `jp.anthropic.claude-sonnet-4-6`) | Phase 2 부터 API 비용 발생 → 클래스메소드 코리아 또는 클라이언트 측 결정 필요 |
| 마이그레이션 | C-2 v1.3 patch (wait_environments + hashigo_sessions) 실행 | 0 円 (Supabase 무료 티어 内) |
| OCR | C-3 (Textract 일/한 미지원 확정) → 수동 큐레이터 검증으로 대체 / OCR 보조는 Phase 3 이후 | 0 円 |
| 인증 | C-4 OAuth Only (SMS OTP Phase 3) | 0 円 |
| AI 활성화 | Sonnet 4.6 with prompt caching | 약 $0.30-0.50 / 회 (15 件 1 회) — Phase 2 W1 부터 |

---

## 8. 메모리에 저장할 다음 결정

본 후속 전략을 메모리에 영구 보존할 키 사실:

1. **AI 테스트 deferred 유지**: Phase 2 시작 시점에 클라이언트 측 API 비용 부담 결정 필요. 그 전까지 ground_truth 가 정답 역할.
2. **사이즈 가이드**: N=15 (Phase 1 W2-W7 캘리브레이션) → N=50 (W11) → N=200 (Phase 3) 단계적 확장.
3. **데모회 통과 기준**: 「큐레이터 2 명 IAA ≥ 80% + レビュー 30 件 + 11 項目 데모 動作」 3 점이 핵심.
4. **송부 자료 수정 금지**: `_handoff/2026-06-01_*.md` 와 `mtg_briefing_jp.html` 는 회の 종료시까지 불변.

→ 별도 memory file 로 저장: `feedback_kbeauty_phase1_follow_through.md` (다음 세션부터 활용)
