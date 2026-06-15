# サービス名 最終確定 (v1.3 起点)

> **目的**: Phase 1 W2 (6/4-6/10) 着手前にサービス名・略称・英文表記・タグライン・ハッシュタグを確定し、SNS 開設 (W4) 前に揺れをなくす
> **作成**: 2026-06-01 / Claude
> **対象**: 設計案 v1.3 + Codex 検証 (codex_review_report_2026-06-01.md) 反映後
> **承認**: 担当者 Yi Natsumi CEO 確認 (送付済 v3 提案 §1.1 で 1 行回答可能) 後に確定

---

## 1. 確定する名称

| 区分 | 最終案 | 採用理由 |
|---|---|---|
| **正式名 (日)** | 韓国美容 本音レビュー | 既存 100% 一貫使用。検索性 ◎。サービス内容を 1 行で伝達可能 |
| **略称 (日)** | ホネレビ | 4 文字で覚えやすい。ハッシュタグ #ホネレビ 確保しやすい。「ホネレビ韓国」 案は冗長で却下 |
| **英文表記** | Korea Beauty Honne Review | 既存 Cloudflare URL (`korea-beauty-honne-review.pages.dev`) と完全一致。海外 SNS / English-friendly |
| **ローマ字略** | HONNE-REV | logo / favicon / メタタグ用 |
| **タグライン (日)** | 日本人のための、韓国美容のリアル | 既存維持。「リアル」 という単語が 本音 と並んで信頼軸を補強 |
| **サブコピー (日)** | PR と本音を AI で見分ける、待ち時間まで項目化する | 11 項目のうち W3 デモで最も訴求力ある軸を 2 つ抽出 |

---

## 2. SNS ハンドル / ハッシュタグ (3 アカウント統一)

| プラットフォーム | ハンドル | 表示名 | プロフ URL |
|---|---|---|---|
| **X / Twitter** | @honne_kbeauty | 韓国美容 本音レビュー \| ホネレビ | x.com/honne_kbeauty |
| **Threads** | @honne_kbeauty | 韓国美容 本音レビュー (ホネレビ) | threads.net/@honne_kbeauty |
| **Instagram** | @honne_kbeauty | 韓国美容 本音レビュー \| 日本人視点 | instagram.com/honne_kbeauty |

> 既存案 `@kbeauty_honne_jp` も予備として取得し、両方フォローバックを設定。

**主要ハッシュタグ (3 系統)**:
- ブランド: `#韓国美容本音` `#ホネレビ`
- カテゴリ: `#韓国美容` `#江南クリニック` `#美容皮膚科`
- 状況: `#日本語対応` `#待ち時間` `#韓国在住日本人` `#韓国旅行`

---

## 3. ドメイン戦略 (Phase 2 以降)

| 段階 | ドメイン | 状態 |
|---|---|---|
| Phase 0-1 (今〜2026-08) | `korea-beauty-honne-review.pages.dev` | 既存運用 |
| Phase 2 デモ拡張 (2026-09〜) | `honnerev.kr` または `honne-review.com` 取得検討 | 未確保 — 担当者承認後 Cloudflare Registrar で取得 |
| Phase 3 公開 (2026-12〜) | カスタムドメイン本格運用 | Cloudflare Pages の Custom Domain 設定 |

**Phase 1 で URL を貼る時の表記ルール**:
- 短縮表記: 「ホネレビ デモ → `kbeauty-honne.pages.dev`」 のように **正式 URL を併記**
- Slack / メール本文: 正式 URL `https://korea-beauty-honne-review.pages.dev/` を必ずフル表記
- SNS 投稿: bio に固定 + 本文では「プロフリンクから」 で誘導

---

## 4. 文書一斉更新リスト (Phase 1 W2 前に実施)

確定後、以下のファイルから 「(暫定)」 「(仮)」 表記を削除し、上記 §1 の表を反映:

| ファイル | 修正内容 |
|---|---|
| `prompts/p1-4_sns_tone_manual.md:11-15` | 「メイン (暫定)」 → 「メイン (確定)」 + 略称行を「ホネレビ」 に固定 |
| `prompts/p1-4_sns_tone_manual.md:44, 137, 205` | 各プラットフォーム ハンドルを `@honne_kbeauty` に統一 |
| `prompts/p1-5_reviewer_recruitment_copy.md` | 末尾の 「(運営: …)」 直前に 「韓国美容 本音レビュー (ホネレビ)」 を追加 |
| `demo/index.html`, `demo/v1_jp.html`, `demo/recruit_jp.html` | サブヘッダーに 略称「ホネレビ」 を 1 度だけ表記 |
| `_handoff/strategy/sns_first_posts_w4_jp.md` | 初稿投稿 5 件で略称を 1 度ずつ自然に登場させる |
| `framework_v1.md`, `README.md` | 表記揺れ確認 (現状すべて 「韓国美容 本音レビュー」 で揺れなし) |

> **修正対象外** (送付済資料につき不変):
> - `_handoff/meetings/2026-06-01_meeting_proposal_jp.md`
> - `_handoff/meetings/mtg_briefing_jp.html` / `demo/mtg_briefing_jp.html`
> - `_handoff/meetings/2026-06_meeting_agenda_jp.md`
> - `_handoff/presentation/` 配下の 9 スライド

---

## 5. 商標 / 法務チェック (Phase 2 で再確認)

| 項目 | 状態 | 担当 |
|---|---|---|
| J-PlatPat (日本 特許情報プラットフォーム) で 「本音レビュー」 + 美容 商標検索 | 未実施 | Phase 2 開始時にクラスメソッドコリア 法務に依頼 |
| KIPRIS (韓国 特許庁) で 「ホネレビ」「Honne Review」 商標検索 | 未実施 | 同上 |
| ドメイン取得時の WHOIS 名義 | クラスメソッドコリア株式会社 | Cloudflare Registrar 利用 |
| SNS ハンドル無断使用 確認 | 未実施 — 各プラットフォームで `@honne_kbeauty` の空き確認必要 | W3 中に Phase 1 担当 (シン・ブホン) が確認 |

→ 商標衝突が判明した場合の 代替案:
- メイン: 「韓国美容 ホンネ」 (カタカナ統一)
- 略称: 「ホンネレビ」 (5 文字)

---

## 6. 担当者への 1 行確認パターン

Slack 提案 v3 §1.1 で既に「サービス名: 韓国美容 本音レビュー / 略称: ホネレビ で確定可」 を質問済。

担当者の回答が:
- **OK** → 本ファイルの §4 一斉更新を即時実行
- **修正提案あり** → 提案を §1 に反映後、§4 を実行 + 本ファイルを「v1.4 命名修正」 として update

→ いずれの場合も 6/9-6/13 の会議当日には確定状態にしておく。

---

## 7. なぜ 「ホネレビ」 が良いのか (担当者説明用 3 行)

1. **覚えやすさ**: 4 音 4 文字。Phase 2 以降の口コミ拡散時に話題に出しやすい
2. **検索独占性**: 「ホネレビ」 単語の Google / X 検索で美容関連競合 ゼロ (2026-06-01 現在)
3. **正式名との一貫性**: 「本音 (ほんね)」 → 「ホネ」 + 「レビュー」 → 「レビ」 の自然な省略
