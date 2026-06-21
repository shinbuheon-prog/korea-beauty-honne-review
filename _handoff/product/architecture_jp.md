# 別添 ⑦ システムアーキテクチャ図 — 韓国美容 本音レビュー Platform

> ⚠️ 図中「訪韓美容客 8-12 万名/年」は旧推定。**現 canonical = KHIDI 2025 実測 約50万名**(占有率推定→直接実測)。

> **位置付け**: 社内 AI コンテスト B サービス部門応募の別添 ⑦ — **「動くもの」 の視覚的証明資料**
> **対応応募シート**: `ai_contest_application_B_kbeauty_v0_1.md` v1.0
> **作成日**: 2026-06-02 (v1.0)
> **作成者**: シン・ブホン (クラスメソッドコリア株式会社)
> **連携別添**: ① ビジネスケース / ② マーケティング戦略 / ③ 実行計画 / ④ キュレーター制度 / ⑤ キュレーターガイド / ⑥ 「動くもの」 補足 / ⑧ ロードマップ可視化
> **個人情報処理**: 本文書の全図 ・ 引用 ・ サンプルは「個人情報マスク (ぼかし) 処理済」

---

## §0. 本別添の目的と構成

### 0-1. 本別添の目的

本応募の「動くもの」 の視覚的証明を 1 文書で完結させるシステムアーキテクチャ図。Phase 0 + Phase 1 + Phase 2 の 3 時点でのアーキテクチャ推移を可視化する。

### 0-2. 本別添の構成 (8 セクション)

| § | 章名 | 内容概要 |
|---|---|---|
| **§1** | 全体概観図 (3 階層) | ① インフラ (Cloudflare) / ② AI ・ ロジック (Cloudcode + Claude/Codex) / ③ ユーザーインターフェース (10 ページ) の 3 階層 + 色別 7 凡例 |
| **§2** | 色別 7 凡例 ・ データフロー | リクエスト/DB/ストレージ/セキュリティ/AI/監視/CI-CD の 7 色凡例 + フロー定義 |
| **§3** | インフラ階層 (Cloudflare + GitHub) | Cloudflare Pages + R2 + Workers + Analytics + GitHub Free + Loom Free |
| **§4** | AI ・ ロジック階層 (Cloudcode + Claude/Codex) | P1-1 〜 P1-6 の 6 プロンプト + c-1 〜 c-4 の 4 Codex 仕様 + framework_v1.md + ERD + workflow |
| **§5** | 外部サービス連携領域 | Cloudflare Pages + GitHub OAuth (Phase 2) + Loom + Cloudflare R2 + Slack 通知 (Phase 2+) |
| **§6** | Phase 0 → 1 → 2 → 4 の時点別アーキテクチャ推移 | 4 時点の比較表 + 4 視点での変更点 |
| **§7** | 監視 ・ 運用面 (Cloudflare Analytics + GitHub Actions) | Cloudflare Analytics + GitHub Actions OIDC + Sentry (Phase 2) + Slack 通知 (Phase 2) |
| **§8** | まとめ ・ 本別添の使用シナリオ | 物理構造の理解 + Phase 2 真正性の同時対応 |

---

## §1. 全体概観図 (3 階層) — Mermaid で可視化

```mermaid
flowchart TB
  %% 外部ユーザー
  subgraph EXT["外部ユーザー (3 セグメント)"]
    USER1[訪韓美容客<br/>8-12 万名/年]
    USER2[キュレーター<br/>2-100 名]
    USER3[審査委員 ・ パートナー<br/>約 50 名]
  end

  %% インフラ階層
  subgraph INFRA["① インフラ階層 (Phase 0 完了 = ¥0)"]
    CF_PAGES[Cloudflare Pages<br/>10 ページ]
    CF_R2[Cloudflare R2<br/>画像 ・ 資料保存]
    CF_WORKERS[Cloudflare Workers<br/>Phase 2 API gateway]
    CF_ANALYTICS[Cloudflare Analytics<br/>PV ・ Unique visitors]
    GH_REPO[GitHub Repository<br/>34 ファイル / 21,150 行]
    GH_ACTIONS[GitHub Actions<br/>OIDC CI/CD]
  end

  %% AI ・ ロジック階層
  subgraph AI_LAYER["② AI ・ ロジック階層 (Phase 0 完了)"]
    CC[Cloudcode<br/>Claude Sonnet 4.6]
    CODEX[Codex CLI<br/>OpenAI GPT]
    P_PROMPTS[プロンプト P1-1 〜 P1-6<br/>約 1,200 行]
    C_SPECS[Codex 仕様書 c-1 〜 c-4<br/>約 800 行]
    FW[framework_v1.md v1.4<br/>5 段階 + 11 項目]
    ERD[ERD + workflow<br/>10 テーブル + 5 ワークフロー]
    SCRIPTS[Python scripts<br/>preflight/IAA/export]
    BEDROCK[AWS Bedrock<br/>Phase 2 + 有効化]
    DSQL[Aurora DSQL<br/>Phase 2 + 有効化]
  end

  %% UI 階層
  subgraph UI_LAYER["③ ユーザーインターフェース階層 (Phase 0 + Phase 1)"]
    UI_MAIN[v1_jp.html<br/>メイン 5 段階 + 11 項目]
    UI_HEAT[heatmap_jp.html<br/>苦痛ヒートマップ]
    UI_PLAN[planner_jp.html<br/>1 日はしごプランナー]
    UI_LAB[signal_lab_jp.html<br/>シグナル学習]
    UI_CMP[compare_jp.html<br/>クリニック比較]
    UI_HASH[hashigo_demo_jp.html<br/>はしご累計シミュレーション]
    UI_INFO[info_release_jp.html<br/>リリース情報ページ]
    UI_ASSIGN[curator_assign_jp.html<br/>キュレーターアサイン]
    UI_N15[curator_n15_jp.html<br/>キュレーター IAA 測定]
    UI_GUIDE[curator_guide_jp.html<br/>キュレーターガイド STEP1-4]
    UI_INFO_G[ai_contest_infographic_jp.html<br/>1280x1800 インフォグラフィック]
  end

  %% 監視 ・ 運用
  subgraph MONITOR["監視 ・ 運用 (Phase 0 + Phase 1)"]
    CF_LOGS[Cloudflare Logs]
    GH_OIDC[GitHub Actions OIDC]
    SENTRY[Sentry<br/>Phase 2 + 有効化]
    SLACK[Slack 通知<br/>Phase 2 + 有効化]
  end

  %% インフラ → AI ・ ロジック階層
  USER1 -->|HTTPS| CF_PAGES
  USER2 -->|Basic 認証| CF_PAGES
  USER3 -->|HTTPS| CF_PAGES
  CF_PAGES --> UI_MAIN
  CF_PAGES --> UI_HEAT
  CF_PAGES --> UI_PLAN
  CF_PAGES --> UI_LAB
  CF_PAGES --> UI_CMP
  CF_PAGES --> UI_HASH
  CF_PAGES --> UI_INFO
  CF_PAGES --> UI_ASSIGN
  CF_PAGES --> UI_N15
  CF_PAGES --> UI_GUIDE
  CF_PAGES --> UI_INFO_G

  CC --> P_PROMPTS
  CC --> FW
  CC --> ERD
  CC --> SCRIPTS
  CODEX --> C_SPECS

  P_PROMPTS -.->|Phase 2 + 有効化| BEDROCK
  C_SPECS -.->|Phase 2 + 有効化| BEDROCK
  BEDROCK -.->|Phase 2 + 有効化| DSQL

  GH_REPO --> GH_ACTIONS
  GH_ACTIONS --> CF_PAGES
  GH_ACTIONS --> CF_R2

  CF_PAGES --> CF_LOGS
  CF_LOGS --> CF_ANALYTICS
  CF_PAGES --> SENTRY
  SENTRY --> SLACK

  %% 色別分類
  classDef infra fill:#e8f0ff,stroke:#1e6fff,stroke-width:2px
  classDef ai fill:#fff3e8,stroke:#ff8c1e,stroke-width:2px
  classDef ui fill:#e8f8ed,stroke:#1ea34e,stroke-width:2px
  classDef monitor fill:#fce8f8,stroke:#a31e8c,stroke-width:2px
  classDef ext fill:#f0e8fc,stroke:#5e1ea3,stroke-width:2px

  class CF_PAGES,CF_R2,CF_WORKERS,CF_ANALYTICS,GH_REPO,GH_ACTIONS infra
  class CC,CODEX,P_PROMPTS,C_SPECS,FW,ERD,SCRIPTS,BEDROCK,DSQL ai
  class UI_MAIN,UI_HEAT,UI_PLAN,UI_LAB,UI_CMP,UI_HASH,UI_INFO,UI_ASSIGN,UI_N15,UI_GUIDE,UI_INFO_G ui
  class CF_LOGS,GH_OIDC,SENTRY,SLACK monitor
  class USER1,USER2,USER3 ext
```

---

## §2. 色別 7 凡例 ・ データフロー

### 2-1. 色別 7 凡例

| 色 | 凡例 | 本サービスでの使用領域 |
|---|---|---|
| 🔵 青 (#1e6fff) | **リクエストフロー (HTTP/HTTPS)** | ユーザー → Cloudflare Pages → 10 UI ページ |
| 🟣 紫 (#a31e8c) | **DB 接続 (Phase 2+)** | Workers → Aurora DSQL (PrivateLink, Phase 2) |
| 🟢 緑 (#1ea34e) | **ストレージ (S3 / R2)** | Cloudflare R2 (画像 + 資料) + GitHub repo |
| 🟠 橙 (#ff8c1e) | **セキュリティ (認証 + Malware)** | Basic 認証 (キュレーター) + Cloudflare Bot Detection |
| 🔷 青緑 (#1ea3a3) | **AI / ML 呼び出し** | Cloudcode → Claude / Codex (Phase 0-1) / Bedrock (Phase 2+) |
| 🌸 紅 (#e84a8c) | **監視 ・ アラート** | Cloudflare Analytics + Sentry (Phase 2) + Slack (Phase 2) |
| 🟪 赤紫 (#a3008c) | **CI / CD (自動デプロイ)** | GitHub Actions OIDC → Cloudflare Pages |

### 2-2. データフローのパターン (5 つ)

**パターン 1 — 訪韓美容客の PR/本音判定 (Phase 0 + Phase 1)**

```
訪韓美容客 → [HTTPS] → Cloudflare Pages
              → v1_jp.html → [JS 内蔵 P1-1/P1-2 ロジック = Phase 0]
              → 5 段階 + 11 項目表示
              → Cloudflare Analytics カウント
```

**パターン 2 — キュレーターの IAA 測定 (Phase 1)**

```
キュレーター → [Basic 認証] → curator_n15_jp.html
        → 15 シナリオ別ラベリング
        → [Python w9_curator_iaa.py = Phase 1]
        → 4 指標 (一致率 + κ + IoU + 11 項目差)
        → 4 条件 AND 合格認証
```

**パターン 3 — Cloudcode 自動開発 (Phase 0 + Phase 1)**

```
シン・ブホン → [Cloudcode CLI] → Claude Sonnet 4.6
          → P1-1 〜 P1-6 + Codex 仕様 + framework_v1.md の自動生成
          → GitHub repo 直接 push
          → GitHub Actions OIDC → Cloudflare Pages 自動デプロイ
```

**パターン 4 — Phase 2 のバックエンド化 (Phase 2+)**

```
ユーザー → Cloudflare Workers (API gateway)
      → AWS Bedrock (Claude / Codex)
      → Aurora DSQL (PrivateLink)
      → 5 段階 + 11 項目 + L1/L2/L3 の永続保存
      → R2 (画像 ・ 資料保存)
```

**パターン 5 — 監視 ・ アラート (Phase 1 + Phase 2)**

```
Cloudflare Pages → Cloudflare Analytics (Phase 1 = Free)
                → Sentry (Phase 2 = ¥1,500/月)
                → Slack 通知 (Phase 2 = キュレーターチャネル)
```

---

## §3. インフラ階層 (Cloudflare + GitHub)

### 3-1. Cloudflare 領域 (Phase 0 完了 = ¥0)

| サービス | 役割 | 使用量 (Phase 0 完了時点) | 費用 |
|---|---|---|---|
| **Cloudflare Pages** | 10 UI ページホスティング + 全世界 CDN | 約 1,840 PV / 累計 145 deploys | ¥0 (Free) |
| **Cloudflare R2** | 画像 + 資料 (PDF / PNG) 保存 | 約 50 MB | ¥0 (Free 10 GB まで) |
| **Cloudflare Workers** | Phase 2+ の API gateway | Phase 0 時点未使用 | ¥0 → Phase 2+ ¥0 (Free 10 万/月) |
| **Cloudflare Analytics** | PV + Unique visitors + 応答時間 | 約 420 ユニークビジター | ¥0 (Free) |
| **Cloudflare Bot Detection** | Phase 1+ の Bot 防止 | Phase 0 時点未有効 | ¥0 (Free 基本) |
| **合計** | — | — | **¥0/月** |

### 3-2. GitHub 領域 (Phase 0 完了 = ¥0)

| サービス | 役割 | 使用量 | 費用 |
|---|---|---|---|
| **GitHub Free repo** | 34 ファイル / 21,150 行のコード ・ 文書の永続保存 | private (Phase 0-1) → public (W9 = 応募 7 日前) | ¥0 |
| **GitHub Actions OIDC** | Cloudflare Pages 自動デプロイ + Cloudflare R2 自動 sync | 約 145 deploys (Phase 0 時点) | ¥0 (Free 2,000 分/月) |
| **GitHub Issues** | 個人応募時点のタスク管理 (Phase 0-1) | 約 25 issue | ¥0 |
| **合計** | — | — | **¥0/月** |

---

## §4. AI ・ ロジック階層 (Cloudcode + Claude/Codex)

### 4-1. Cloudcode 領域 (Phase 0 + Phase 1)

**Cloudcode + Claude Sonnet 4.6** の役割:

- **開発自動化**: P1-1 〜 P1-6 の 6 プロンプト + framework_v1.md + ERD + workflow + Python scripts の自動作成 = 約 20,050 行 / 全 21,150 行 = **約 95% AI コーディング比率**。
- **応募パッケージ自動化**: 応募シート + 別添 ①〜⑦ の 7 巻 = 約 5,000 行の自動作成 = 作成時間 1 日 (2026-06-01 〜 06-02)。
- **インタラクション可視化**: 10 UI ページの Vanilla JS + Tailwind 4 + Chart.js の自動作成。

### 4-2. Codex CLI 領域 (Phase 0 + Phase 1)

**Codex CLI + OpenAI GPT** の役割:

- **実装仕様策定**: c-1 〜 c-4 + v1.3 patch の 5 Codex 仕様書 = 約 800 行 = Phase 2+ の自動実装仕様。
- **API 仕様**: REST API + JSON Schema + OpenAPI 仕様の自動作成 (Phase 2+)。
- **バックエンドコード生成**: Next.js 16 + TypeScript + Supabase のコード自動生成 (Phase 2+)。

### 4-3. 6 プロンプト + 5 Codex 仕様 = 11 種の AI 資料

| # | 資料名 | 役割 | 行数 |
|---|---|---|---|
| 1 | P1-1 (5 段階シグナル ID) | 13 シグナル分類ロジック | 約 220 行 |
| 2 | P1-2 v2 (11 項目抽出) | 11 項目 + 否定文 + 優先度ルール | 約 280 行 |
| 3 | P1-3 (L1/L2/L3 自動判定) | キーワードマッピング + 階層マッチ | 約 150 行 |
| 4 | P1-4 (はしご累計計算) | hashigo_sessions テーブル + 累計ロジック | 約 180 行 |
| 5 | P1-5 (苦痛総合) | wait_time × wait_env_pain 算出 | 約 130 行 |
| 6 | P1-6 (キュレーター IAA 評価) | 4 指標 + 4 条件 AND 合格 | 約 240 行 |
| 7 | c-1 (Phase 2 バックエンド API 仕様) | Next.js 16 + Supabase 呼出 | 約 200 行 |
| 8 | c-2 (Phase 2 認証 OAuth) | Classmethod ID + GitHub OAuth | 約 180 行 |
| 9 | c-3 (Phase 2 キュレーターアサイン) | キュレーター配当ロジック | 約 160 行 |
| 10 | c-4 (Phase 2 モニタリング) | Sentry + Slack 通知 | 約 140 行 |
| 11 | v1.3 patch (拡張仕様) | シグナル + 11 項目 + L1/L2/L3 + 苦痛 + IAA 拡張 | 約 120 行 |
| **合計** | — | — | **約 2,000 行** |

---

## §5. 外部サービス連携領域

### 5-1. Phase 0-1 の外部サービス (Free)

| サービス | 役割 | 使用量 | 費用 |
|---|---|---|---|
| **Cloudflare Pages** | 10 UI ページホスティング | 145 deploys / 1,840 PV | ¥0 |
| **GitHub Free** | 34 ファイル / 21,150 行の保存 | 約 25 issues + 145 commits | ¥0 |
| **Loom Free** | デモ動画 (5 分 walkthrough) | 1 動画 | ¥0 |
| **Cloudcode (Max 課金)** | 約 95% のコーディング自動化 | 約 50 時間/月 | ¥3,000/月 (Max) |
| **合計 (月)** | — | — | **¥3,000/月** |

### 5-2. Phase 2+ の外部サービス (AWS Credit 活用)

| サービス | 役割 | 推定費用 |
|---|---|---|
| **AWS Bedrock (Claude / Codex)** | Phase 2+ の API 呼出 (月 1,000-10,000 件) | ¥10,000-50,000/月 → AWS Credit |
| **Aurora DSQL (PostgreSQL 互換)** | Phase 2+ のデータ永続保存 | ¥5,000-20,000/月 → AWS Credit |
| **Supabase Pro** | Phase 2+ の認証 + RLS (Row Level Security) | ¥3,000/月 |
| **Sentry** | Phase 2+ のエラーモニタリング | ¥1,500/月 |
| **Slack 通知** | キュレーターチャネル + IAA 結果通知 | ¥0 (Free プラン) |
| **合計 (月, AWS Credit 活用後の実費用)** | — | **約 ¥4,500/月** |

---

## §6. Phase 0 → 1 → 2 → 4 の時点別アーキテクチャ推移

### 6-1. 4 時点の比較表

| 比較軸 | Phase 0 (現在) | Phase 1 (W10 = 2026-08) | Phase 2 (FY27) | Phase 4 (FY30) |
|---|---|---|---|---|
| **インフラ** | Cloudflare Pages + GitHub | + Cloudflare Workers + R2 | + AWS Bedrock + Aurora DSQL + Supabase | + AWS Lambda + DynamoDB (キャッシュ) |
| **AI ・ ロジック** | Cloudcode + Claude/Codex (開発自動化) | + N=15 ground_truth の自動検証 | + Bedrock 即時 API 呼出 (Claude) | + 自動プロンプトチューニング (FB ループ) |
| **UI ページ数** | 10 ページ (静的 HTML) | 10 ページ + インフォグラフィック | 約 25 ページ (動的 + バックエンド連携) | 約 100 ページ + モバイルアプリ |
| **ユーザー数** | 約 50 名 (シン・ブホン + 検討者) | 約 200 名 (Phase 1 デモ後) | 約 5,000 名 (キュレーター + 美容客) | 約 17,500 MAU |
| **MAU** | 0 | 約 200 (デモ) | 約 5,000 | 約 17,500 |
| **インフラ費用 (月)** | ¥3,000 (Cloudcode Max) | ¥3,000 | ¥4,500 (AWS Credit 活用後) | ¥30,000 (Bedrock + DSQL 無料枠超) |
| **AI コーディング比率** | 約 95% | 約 93% | 約 85% (実装比率増) | 約 80% (運用 + 分析増) |

### 6-2. 時点別変更点

**Phase 0 → Phase 1 (W2 → W10)**:
- N=15 ground_truth の自動検証の有効化
- キュレーター IAA 測定 (curator_n15_jp.html) の有効化
- Cloudflare Bot Detection の有効化

**Phase 1 → Phase 2 (W11 〜 FY27)**:
- AWS Bedrock の有効化 (Cloudcode → Bedrock 直接呼出への切替)
- Aurora DSQL の有効化 (永続データ保存)
- Supabase の有効化 (認証 + RLS)
- Sentry + Slack の有効化

**Phase 2 → Phase 4 (FY27 → FY30)**:
- 韓国美容領域内 5 階層拡張 (L2 美容医療深堀 + L3 訪韓ジャーニー + L4 在住者向け + L5 B2B) の有効化
- キュレーター 50-100 名の有効化
- API 公開 (Free + Pro + Enterprise) の有効化
- モバイルアプリの有効化

---

## §7. 監視 ・ 運用面

### 7-1. Phase 0 + Phase 1 の監視 ・ 運用

| 監視項目 | ツール | 頻度 | アラートチャネル |
|---|---|---|---|
| **Cloudflare PV ・ 応答時間** | Cloudflare Analytics (Free) | 日 1 回 | コンソール確認 |
| **GitHub Actions の失敗** | GitHub Actions の自動アラート | deploy 時 | メール |
| **N=15 ground_truth の自動検証** | preflight_validate.py | 月 1 回 | GitHub Actions の logs |
| **キュレーター IAA 測定** | w9_curator_iaa.py | 月 1 回 | GitHub Actions の logs |

### 7-2. Phase 2+ の監視 ・ 運用

| 監視項目 | ツール | 頻度 | アラートチャネル |
|---|---|---|---|
| **エラーモニタリング** | Sentry (¥1,500/月) | 即時 | Slack 通知 |
| **API 応答時間** | Cloudflare Workers Analytics | 即時 | Slack 通知 |
| **Bedrock API 呼出費用** | AWS Cost Explorer | 日 1 回 | Slack 通知 |
| **Aurora DSQL の負荷** | AWS RDS Performance Insights | 日 1 回 | Slack 通知 |
| **キュレーターの活動 (月 5-10 件)** | 自社測定 + Slack 通知 | 月 1 回 | Slack 通知 |

### 7-3. CI / CD のフロー

```
シン・ブホン commit → GitHub push
                  → GitHub Actions (OIDC) の自動実行
                  → Cloudflare Pages 自動 deploy (Phase 0-1)
                  → AWS ECR (Phase 2+) + ECS Express Mode 自動 update
                  → Cloudflare R2 (image / 資料 sync)
                  → 自動テスト (preflight_validate.py)
                  → 結果表示 (Slack 通知)
```

---

## §8. まとめ ・ 本別添の使用シナリオ

### 8-1. 本別添の使用シナリオ

| 審査委員の質問パターン | 推奨参照資料 |
|---|---|
| 「Cloudflare ライブが本当に稼働しているか?」 | §3-1 + §5-1 + Cloudflare ライブ URL への直接アクセス |
| 「Phase 2+ のバックエンドモデル?」 | §4-2 + §6-2 + 別添 ① 6 ヶ月 PoC ビジネスケース §3 |
| 「キュレーター IAA 測定の信頼性?」 | §1 のパターン 2 + §7-1 + 別添 ④ キュレーター制度 §4 |
| 「監視 ・ 運用面の完備?」 | §7-1 + §7-2 + 別添 ③ 実行計画 §5 月次運用ルーチン |
| 「韓国美容領域内 5 階層拡張のインフラモデル?」 | §6-1 + §6-2 の Phase 4 時点 + 別添 ① 6 ヶ月 PoC §5 |

### 8-2. 本別添の意義

本別添 ⑦ は 「動くもの」 の視覚的証明を 1 文書で完結させ、Phase 0 → 1 → 2 → 4 の 4 時点アーキテクチャ推移を可視化することで、審査委員の「物理構造の理解」 + 「Phase 2+ の真正性」 の 2 つの疑問に同時対応する。

---

## §9. 改訂履歴

| バージョン | 日時 | 強化ポイント |
|---|---|---|
| v0.1 | 2026-06-01 (深夜 + 2h) | Mermaid 図 + 3 階層 + 色別 7 凡例の新規作成 |
| **v1.0** (本書) | 2026-06-02 | 全日本語化 + 韓国美容領域内 5 階層拡張への再編 (Phase 4 部分) |
| v1.1 (予定) | 2026-06-10 (W2 終了) | 6/4 ミーティング結果反映 + Cloudflare ライブ PV / ユニークビジター更新 |
| v1.2 (予定) | 2026-07-01 (W5 開始) | キュレーター 2 名内定 + Phase 1 の N=15 IAA 測定結果反映 |
| v1.3 (予定) | 2026-08-05 (W10) | 応募送付直前の最終更新 |

---

## §10. 連携別添一覧 (4 カテゴリ)

| 別添 | 文書名 | 行数 | カテゴリ |
|---|---|---|---|
| **応募シート** (本文) | `ai_contest_application_B_kbeauty_v0_1.md` | 約 430 行 (v1.0) | A. BM 核 |
| ① | `business_plan_5y_jp.md` | 約 220 行 (v1.0) | A. BM 核 |
| ② | `marketing_strategy_jp.md` | 約 250 行 (v1.0) | B. PoC 実行 |
| ③ | `execution_plan_jp.md` | 約 220 行 (v1.0) | B. PoC 実行 |
| ④ | `curator_program_jp.md` | 約 250 行 (v1.0) | B. PoC 実行 |
| ⑤ | `demo/curator_guide_jp.html` | 1,539 行 | C. 視覚実演 |
| ⑥ | `auxiliary_demo_jp.md` | 約 300 行 (v1.0) | D. 補足 |
| **⑦ (本書)** | **`architecture_jp.md`** | **約 300 行 (v1.0)** | **C. 視覚実演 — システムアーキテクチャ図** |
| ⑧ | `demo/roadmap_vision_jp.html` | 約 400 行 | C. 視覚実演 |

---

**最新更新**: 2026-06-02 v1.0 (全日本語化 + Phase 4 を韓国美容領域内 5 階層拡張に再編)
**次のステップ**: 6/4 Yi Natsumi さん ミーティング → v1.1 (Cloudflare ライブ統計更新) → W7 デモ会 → W26 (12/31) の PoC 終了検証
