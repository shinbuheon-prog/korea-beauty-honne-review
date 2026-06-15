# Demo Hosting ガイド (cost-free)

> **目的**: `demo/` フォルダの HTML 3 ファイルを **無料で公開 URL 化** する
> **方針**: Max 구독료 외 비용 0원 (memory: `feedback_kbeauty_no_api_cost`)
> **更新**: 2026-05-28

---

## 0. 結論 (急ぐ場合)

**Cloudflare Pages を選んでください**.
- private GitHub repo のままで OK
- 無料 (個人 + 商用 OK)
- カスタムドメイン無料 (HTTPS 自動)
- 設定 5 分

**URL イメージ**: `https://kbeauty-honne.pages.dev/v1_jp.html`

---

## 1. オプション比較

| サービス | private repo | 月額 | 帯域 | カスタムドメイン | 速さ | 推奨度 |
|---|---|---|---|---|---|---|
| **Cloudflare Pages** ⭐ | ✅ OK | $0 | 無制限 | 無料 | ⚡ 最速 | **メイン推奨** |
| Netlify | ✅ OK | $0 | 100GB/月 | 無料 | ⚡ 速 | 代替 |
| Vercel | ✅ OK | $0 | 100GB/月 | 無料 | ⚡ 速 | 代替 |
| GitHub Pages (public) | ❌ 要 public | $0 | 100GB/月 | 無料 | 速 | 公開 OK なら最速設定 |
| GitHub Pages (private) | ✅ OK | **$4/月** (Pro 要) | 100GB/月 | 無料 | 速 | 有料 = NG |

→ 「private 保ちつつ無料」 = **Cloudflare Pages / Netlify / Vercel 三択**
→ 「public OK なら」 = GitHub Pages が最も近道

---

## 2. Cloudflare Pages セットアップ (推奨手順)

### Step 1: Cloudflare アカウント作成
1. https://dash.cloudflare.com/sign-up にアクセス
2. メール + パスワードで登録 (無料、クレジットカード不要)
3. 確認メール 認証

### Step 2: Pages プロジェクト作成
1. ダッシュボード → 左メニュー 「Workers & Pages」
2. 「Create application」 → 「Pages」 タブ → 「Connect to Git」
3. 「Connect GitHub」 → 認証
4. リポジトリ選択: `shinbuheon-prog/korea-beauty-honne-review`
5. ブランチ: `main`
6. **Build settings**:
   - Framework preset: **None** (静的 HTML)
   - Build command: (空白)
   - Build output directory: **`demo`**
   - Root directory: (空白)
7. 「Save and Deploy」

→ 1-2 分後 `https://<projectname>.pages.dev/` で公開

### Step 3: URL 確認

公開された URL のパス:
- `https://<projectname>.pages.dev/v1_jp.html` — メインデモ
- `https://<projectname>.pages.dev/recruit_jp.html` — レビュアー募集 (A 作成後)
- `https://<projectname>.pages.dev/curator_jp.html` — キュレーターキャリブレーション (B 作成後)
- `https://<projectname>.pages.dev/curator_n15_jp.html` — キュレーター正式 N=15 判定
- `https://<projectname>.pages.dev/index.html` — エントリーページ (作成後)

### Step 4: カスタムドメイン (オプション)

`kbeauty-honne.dev` のようなドメイン取得 (年 $9-15 程度 — これは別途有料):
1. Cloudflare の Registrar でドメイン登録 (中間マージン 0)
2. Pages の Custom domains で追加
3. 自動 HTTPS

→ **本デモ段階では `*.pages.dev` で十分** (URL 共有もしやすい)

---

## 3. Netlify セットアップ (代替)

1. https://app.netlify.com/signup (GitHub 認証で即登録)
2. 「Add new site」 → 「Import an existing project」 → GitHub 連携
3. リポジトリ選択
4. **Build settings**:
   - Build command: (空白)
   - Publish directory: `demo`
5. 「Deploy site」

→ `https://<random-name>.netlify.app/v1_jp.html` で公開

サイト名変更: Site settings → Change site name → `kbeauty-honne` → `https://kbeauty-honne.netlify.app/v1_jp.html`

---

## 4. Vercel セットアップ (代替)

1. https://vercel.com/signup (GitHub 認証)
2. 「Add New」 → 「Project」 → リポジトリ Import
3. **Configure**:
   - Framework Preset: Other
   - Root directory: `demo`
   - Build command: (空白)
   - Output directory: (空白)
4. 「Deploy」

→ `https://<projectname>.vercel.app/v1_jp.html` で公開

---

## 5. GitHub Pages セットアップ (public repo 化 が前提)

⚠️ リポジトリを public に転換する必要があります。**現在 private** なので、決断が必要です。

### Public 化 のリスク評価

| リスク | 内容 | 対策 |
|---|---|---|
| ⚠️ ソースコード露出 | プロンプト・スキーマ・設計案がすべて public | 「公開 OK 部分」 のみ別 repo に切り出す or private 維持 |
| ⚠️ 担当者送付物 露出 | `_handoff/` の Slack/メール案 が全世界閲覧可能 | private 維持を推奨 |
| ⚠️ クラスメソッドコリア 社内文書露出 | 設計案に社内決定 が含まれる場合 | コードレビュー必須 |
| ✅ デモ価値の共有 | デモが公開されるとプロモーション効果 | デモ URL のみ共有なら OK |

### 結論
- **本フェーズでは private 維持 + Cloudflare Pages 推奨**
- 「将来 OSS 化」 が選択肢に入る Phase 3 以降に GitHub Pages を再検討

### GitHub Pages 設定手順 (もし public 化する場合のみ)
1. リポジトリ Settings → General → Visibility → 「Change visibility」 → Public
2. Settings → Pages → Source: Deploy from a branch → main → `/demo` フォルダ
3. Save → 1-2 分後 `https://shinbuheon-prog.github.io/korea-beauty-honne-review/v1_jp.html` で公開

---

## 6. セキュリティ・プライバシー チェック (公開前必須)

### 6.1 露出してはいけないもの
- [ ] 連絡先メール (shin.buheon@classmethod.kr) — 公開予定 OK
- [ ] クライアント・担当者名 — 未公開維持 (private 部分)
- [ ] 領収書サンプル画像 — まだ未保存 だが将来注意
- [ ] レビュアー個人情報 — Phase 1 W4-W12 で別途 管理

### 6.2 デモ HTML で公開される情報
- ✅ サンプルレビュー本文 (calibration_set のものは 仮想データ)
- ✅ 「江南区・スキンクリニック」 等の クリニック 仮称 (実名なし)
- ✅ 待ち時間データ (仮想)
- ✅ AI 判定根拠 (デモ価値)

→ **calibration_set_n10.json 自体には実クリニック名 / 個人情報 ゼロ** なので公開しても安全

### 6.3 公開前チェックリスト
- [ ] HTML 内に実クリニック名 / 実医師名 が混入していないか
- [ ] 連絡先メール 表記が `shin.buheon@classmethod.kr` (正確) か
- [ ] 「Demo」 ラベルが明示されているか (実サービスと誤認させない)
- [ ] 担当者送付物 (`_handoff/`) は demo/ に混入していないか
- [ ] Cloudflare/Netlify は **`demo/` のみ deploy** で設定したか (repo 全体 deploy 禁止)

---

## 7. デモ URL を担当者送付メッセージに組み込む

Slack/メール送付時の文言 (HOSTING 設定後):

```
お疲れさまです、シン・ブホンです🙇‍♂️

設計案 v1.2 反映済の デモ画面 が動くようになりました🎯

🚀 デモ画面 (3 種)
- メインデモ: https://kbeauty-honne.pages.dev/v1_jp.html
- レビュアー募集: https://kbeauty-honne.pages.dev/recruit_jp.html
- キュレーター キャリブレーション: https://kbeauty-honne.pages.dev/curator_jp.html
- キュレーター 正式 N=15 判定: https://kbeauty-honne.pages.dev/curator_n15_jp.html

(以下、本日の連絡内容...)
```

---

## 8. 設定後の運用

### 8.1 自動デプロイ
GitHub main ブランチに push する度に自動的に Cloudflare Pages が再ビルド + デプロイ。所要 1-2 分。

### 8.2 プレビュー URL
PR ブランチ毎に preview URL が自動生成される (Cloudflare Pages デフォルト機能):
- `https://<commit-hash>.<projectname>.pages.dev/v1_jp.html`

→ Codex の各タスクで PR 作成時、preview URL で確認後 main マージ

### 8.3 アクセス解析
Cloudflare Pages の Analytics (無料) で:
- 訪問者数
- 国別 (日本 vs 韓国比率)
- 滞在時間
- ボタンクリック数 (有料 機能なし時 は別途 Google Analytics 無料追加可)

---

## 9. 次のステップ

1. Cloudflare Pages セットアップ (本書 §2) — 5-10 分
2. デモ 3 URL 取得 + 動作確認
3. Slack 送付メッセージ (`_handoff/comms/2026-05-28_v1.2_slack_message_jp.md`) を URL 込みで更新
4. 担当者送付 (Slack §A メッセージ + URL)
