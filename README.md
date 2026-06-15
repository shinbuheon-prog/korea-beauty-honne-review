# 韓国美容 本音レビュー Platform

> 韓国美容クリニックの「本音」レビューを AI で識別・キュレーションする日本人向けプラットフォーム

## ステータス

**Phase 0 (2026-05-28)** — 担当者フィードバック反映済 / Phase 1 着手準備中

| Phase | 期間 | アウトプット |
|---|---|---|
| Phase 0 | 1 週間 | 設計案 v1.2 確定 / リポジトリ初期化 / 担当者送付 |
| Phase 1 | 3 ヶ月 | 真偽判別 AI v1 + 11 項目抽出 AI v1 + 初期レビュー 50-100 件 |
| Phase 2 | 3 ヶ月 | MVP Web (Next.js + Supabase + Bedrock) + 5 AI 機能統合 + 300 件 |
| Phase 3 | 3 ヶ月 | 公開 + 100-500 ユーザー獲得 + 5 段階精度測定 (N=200) |
| Phase 4 | 3 ヶ月 | 月 500 円課金テスト + デモ動画 + 累計 1,000 件 |

## コア概念

- **本音 5 段階** — ⭐⭐⭐⭐⭐ 検証本音 / ⭐⭐⭐⭐ 本音可能性高 / ⭐⭐⭐ 中立 / ⭐⭐ PR 疑い / ⭐ PR 確定
- **検証 11 項目** — 施術名・価格・痛み・相談・日本語対応・雰囲気・回復・再訪・注意点・**待ち時間**・**待機場所の質**
- **AI 5 役割** — 真偽判別 / 日本語キュレーション / 安全情報抽出 / 比較表生成 / 1 日コース診断

## ドキュメント

| 区分 | ファイル |
|---|---|
| 全体設計 (担当者原本) | [設計案_v1_担当者確認用_JP.md](設計案_v1_担当者確認用_JP.md) |
| 設計差分 (v1.2 確定) | [設計案_v1.2_確定差分_JP.md](設計案_v1.2_確定差分_JP.md) |
| 設計 (韓国語版) | [설계안_v1_담당자확인용_KR.md](설계안_v1_담당자확인용_KR.md) |
| AI 信頼等級 運用定義 | [framework_v1.md](framework_v1.md) (v1.1) |
| 技術スタック決定書 | [tech_stack_decision.md](tech_stack_decision.md) |
| インタビューガイド | [interview_guide.md](interview_guide.md) |
| レビュアー受け入れテンプレート | [CONTRIBUTING_template.md](CONTRIBUTING_template.md) |

### Phase 1 (Claude 直接) — prompts/

| ファイル | 役割 |
|---|---|
| [prompts/p1-1_truth_classifier_v1.md](prompts/p1-1_truth_classifier_v1.md) | 本音 5 段階 真偽判別 AI **v2** (v1.3 — 11 항목 기준) |
| [prompts/p1-2_ten_items_extractor_v1.md](prompts/p1-2_ten_items_extractor_v1.md) | **11 항목** + visited_at + はしご 추출 AI **v2** |
| [prompts/p1-3_labeling_guide.md](prompts/p1-3_labeling_guide.md) | キュレーター向けラベリングガイド + 一致率測定シート |
| [prompts/p1-4_sns_tone_manual.md](prompts/p1-4_sns_tone_manual.md) | X / Threads / Instagram 3 アカウントの運用基準 |
| [prompts/p1-5_reviewer_recruitment_copy.md](prompts/p1-5_reviewer_recruitment_copy.md) | 在住者 + 旅行者 並行リーチ 6 種募集コピー |
| [prompts/p1-6_reviewer_4_patterns.md](prompts/p1-6_reviewer_4_patterns.md) v1.3 | **レビュアー 4 パターン アプローチ** (LINE 자료 형식 차용) |
| [prompts/calibration_set_n10.json](prompts/calibration_set_n10.json) | キュレーター事前学習用 N=10 正解ラベリングセット (v1.0) |
| [prompts/calibration_v1_3_patch.json](prompts/calibration_v1_3_patch.json) | **v1.3 패치** — 10 케이스에 待機場所·visited_at·はしご 정답 라벨 추가 |
| [prompts/calibration_v1_2_additions.json](prompts/calibration_v1_2_additions.json) | **v1.2 추가 5 케이스** (cal-011~015 — L1/L2/L3 명시·はしご·visited_at) — N=15 강화 |
| [interview_guide.md](interview_guide.md) **v1.3** | Phase 1 W11-W12 의 5 名 컨셉 인터뷰 (11 항목 + 待機場所 + はしご + 데모 4 미리보기) |

### Phase 1 実行スクリプト — scripts/

| ファイル | Phase | 役割 |
|---|---|---|
| [scripts/w2_ai_test.py](scripts/w2_ai_test.py) | W2 (deferred) | P1-1 + P1-2 一致率測定 — **Anthropic 有料 API 必要、現在 deferred** (cost-free 方針) |

### 🚀 動くデモ — demo/ (cost-free, API 0 呼び出し, **12+ ページ** v1.4 / Phase 2)

| ファイル | カテゴリ | 役割 |
|---|---|---|
| [demo/index.html](demo/index.html) | エントリー | **8 デモ + ロードマップ** |
| [demo/v1_jp.html](demo/v1_jp.html) | 担当者/関係者 | メインデモ JP (10 件 + 5 段階 + 待ち時間 + 施術カテゴリ検索) |
| [demo/monshin_jp.html](demo/monshin_jp.html) **Sprint1** | エンドユーザー | **お悩み問診** 5 大悩み → AI 施術/クリニック マッチング (日/英) |
| [demo/booking_jp.html](demo/booking_jp.html) **Phase2** | エンドユーザー | **3-Step 相談予約** (日時 → 施術 → 確認・決済 mock) KoreaTravelEasy 連携 |
| [demo/survey_jp.html](demo/survey_jp.html) **Sprint1** | Korea メンバー | 居住地別 2 種 Google フォームへ分岐 (在韓/在日) |
| [demo/monshin_insights_jp.html](demo/monshin_insights_jp.html) **運営** | 運営者 | 問診ログ集計 → アルゴリズム高度化の入口 |
| [demo/v1_en.html](demo/v1_en.html) | 担当者/関係者 | メインデモ EN (海外ゲスト向け) |
| [demo/clinics_jp.html](demo/clinics_jp.html) v1.3 | 担当者/関係者 | クリニックマスター + **待機場所 L1-L3 + 苦痛総合** |
| [demo/heatmap_jp.html](demo/heatmap_jp.html) v1.3 | 担当者/関係者 | **曜日×時間帯 ヒートマップ** (担당자 ① 반영) |
| [demo/planner_jp.html](demo/planner_jp.html) v1.3 | 担当者/関係者 | **1 日プランナー** 旅行者 はしご (담당자 ② 반영) |
| [demo/receipt_proof_jp.html](demo/receipt_proof_jp.html) | 機能検証 | 領収書 認証 モックアップ (3 パターン + 加点) |
| [demo/curator_jp.html](demo/curator_jp.html) | キュレーター | N=10 subset 練習 + Cohen's κ / 正式判定は N=15 runner |
| [demo/curator_n15_jp.html](demo/curator_n15_jp.html) | キュレーター | framework v1.3 正式 N=15 判定 + IAA 集計用 JSON export |
| [demo/recruit_jp.html](demo/recruit_jp.html) | レビュアー | 在住者 + 旅行者 並行募集 + mailto |
| [demo/HOSTING.md](demo/HOSTING.md) | — | Cloudflare Pages / Netlify / Vercel 比較 |

**ローカル動作**: `demo/index.html` をブラウザで開けば即動作 (Google Fonts 以外 外部依存ゼロ)
**公開**: [demo/HOSTING.md](demo/HOSTING.md) で Cloudflare Pages (private repo + 無料) 推奨

### Phase 2 (Codex 委任) — codex_tasks/

| ファイル | Phase | 役割 |
|---|---|---|
| [codex_tasks/c-1_nextjs_app_router_boilerplate.md](codex_tasks/c-1_nextjs_app_router_boilerplate.md) | P2-1 | Next.js 14 App Router + TS strict + Tailwind + Supabase + Bedrock |
| [codex_tasks/c-2_supabase_schema.md](codex_tasks/c-2_supabase_schema.md) | P2-2 | Supabase 8 テーブル + RLS + Mermaid ERD |
| [codex_tasks/c-2_v1_3_patch_wait_environments_hashigo.md](codex_tasks/c-2_v1_3_patch_wait_environments_hashigo.md) | P2-2.1 | **v1.3 패치 마이그레이션** — wait_environments + hashigo_sessions + reviews 확장 |
| [codex_tasks/c-3_receipt_ocr_validator.md](codex_tasks/c-3_receipt_ocr_validator.md) | P2-6 | Tier 3: 証憑 upload + 手動確認 / 自動 OCR は予算承認後 |
| [codex_tasks/c-4_auth_flow.md](codex_tasks/c-4_auth_flow.md) | P2-3 | Tier 3: OAuth 3 + 居住国登録 / SMS OTP は有料 provider 承認後 |

### 設計ドキュメント (v1.3)

| ファイル | 役割 |
|---|---|
| [framework_v1.md](framework_v1.md) | v1.3 本音 5 段階 + **11 項目 (待機場所質追加)** + 訪問日時·はしご パターン |
| [設計案_v1_担当者確認用_JP.md](設計案_v1_担当者確認用_JP.md) | v1.1 原本 (audit 用) |
| [設計案_v1.2_確定差分_JP.md](設計案_v1.2_確定差分_JP.md) | v1.2 차분 (5/28 첫 担당자 피드백) |
| [設計案_v1.3_確定差分_JP.md](設計案_v1.3_確定差分_JP.md) | **v1.3 차분** (5/29 Yi Natsumi CEO 추가 피드백) — 担당자 정식 송부용 |
| [erd_v1.md](erd_v1.md) | **Mermaid ERD** 10 テーブル (待機場所 + はしご 신규) — MTG 자료 |
| [workflow_v1.md](workflow_v1.md) | **Mermaid 워크플로우** 5 종 (オンボーディング / キュレーター / 旅行者 はしご / AI シーケンス / 통계 갱신) |

### 担当者送付 (_handoff/) — v2 9 スライド拡張

| ファイル | 役割 |
|---|---|
| [_handoff/meetings/2026-06_meeting_agenda_jp.md](_handoff/meetings/2026-06_meeting_agenda_jp.md) | **認識合わせ MTG アジェンダ** (60 分 / LINE 4 패턴자료 형식 차용) |
| [_handoff/meetings/mtg_briefing_jp.html](_handoff/meetings/mtg_briefing_jp.html) | **MTG 단일 페이지 ブリーフィング** (9 섹션 + 임베디드 Mermaid + 데모 iframe 4 종) |
| [demo/mtg_briefing_jp.html](demo/mtg_briefing_jp.html) | (위와 동일 — Cloudflare Pages 공개 URL 용 mirror) |
| [_handoff/meetings/2026-06-01_meeting_proposal_jp.md](_handoff/meetings/2026-06-01_meeting_proposal_jp.md) | **미팅 제안 메시지 v3** (월요일 6/1 송부용 + 候補日 3 안 + 1 件 확인) |
| [_handoff/archive_v1/2026-05-28_v1.2_gamma_slide_outline_jp.md](_handoff/archive_v1/2026-05-28_v1.2_gamma_slide_outline_jp.md) | スライド構成案 (9 枚, Phase 0-4 + 7月デモ逆算反映) |
| [_handoff/strategy/phase_strategy_to_july_demo_jp.md](_handoff/strategy/phase_strategy_to_july_demo_jp.md) | **Phase 戦略 + 7 月デモ逆算 ソース文書** (NotebookLM/Gemini に追加) |
| [_handoff/comms/2026-05-28_v1.2_confirmation_request_jp.md](_handoff/comms/2026-05-28_v1.2_confirmation_request_jp.md) | 担当者送付メール/Chat 雛形 |
| [_handoff/archive_v1/2026-05-28_v1.2_presentation_prompts.md](_handoff/archive_v1/2026-05-28_v1.2_presentation_prompts.md) | 他ツール (Gemini / NotebookLM / ChatGPT / Gamma / Canva) 用プロンプト集 |
| [_handoff/comms/2026-05-28_v1.2_slack_message_jp.md](_handoff/comms/2026-05-28_v1.2_slack_message_jp.md) | Slack JP メッセージ (メイン/短縮 + デモ URL 4 件 + 返信パターン 4 種) |
| [_handoff/strategy/sns_first_posts_w4_jp.md](_handoff/strategy/sns_first_posts_w4_jp.md) | **W4 (6/18-) SNS 第 1 週 投稿 draft** (X 5 + Threads 3 + Instagram 2) |
| [_handoff/presentation/v1.2_jp.html](_handoff/presentation/v1.2_jp.html) | **インタラクティブ HTML プレゼン** (9 スライド · ミント×チャコール · 印刷で PDF 変換可) |

**HTML プレゼンの使い方**:
- ブラウザで開く → ←/→ キーまたは画面下のボタンで移動
- F キーでフルスクリーン
- P キーで PDF 印刷 (担当者送付用)
- GitHub Pages 有効化で公開 URL として共有可能

**発信元** (全資料共通):
- シン・ブホン (Shin Buheon)
- **クラスメソッドコリア株式会社**
- shin.buheon@classmethod.kr

## ライセンス

未定 (Phase 4 公開時に確定)
