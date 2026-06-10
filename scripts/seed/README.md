# データシーディング パイプライン (プロンプト⑦)

> ナツミさん提供の素材 (クリニック / インフルエンサー / 過去レビュー) を、
> デモ (`clinics_jp.html` / `monshin_jp.html` / `v1_jp.html`) のデータ構造に変換する骨格。
> **cost-free** (標準ライブラリのみ) / **非破壊** (HTML は触らず `_out/` に生成)。

## フォルダ構成

```
scripts/seed/
├─ templates/                  # 記入用テンプレート (コミット対象)
│   ├─ clinic_list_template.csv
│   ├─ influencer_list_template.csv
│   └─ reviews_template.csv
├─ input/                      # ナツミさん実データを置く場所 (gitignore)
│   ├─ clinic_list.csv
│   ├─ influencer_list.csv
│   └─ reviews.csv
├─ _out/                       # 生成物 (gitignore)
│   ├─ clinics.generated.js        → window.SEED_CLINICS
│   ├─ reviews.generated.js        → window.SEED_REVIEWS
│   ├─ influencers.generated.json
│   └─ _validation_report.txt
└─ seed_to_demo.py
```

## ワークフロー (4 ステップ)

1. **記入**: `templates/*.csv` をコピーし、`input/` に実データを記入
   (ファイル名は `clinic_list.csv` / `influencer_list.csv` / `reviews.csv`)
2. **変換**: `python scripts/seed/seed_to_demo.py`
   - `input/` が無ければ `templates/` をサンプルとしてデモ実行
3. **確認**: `_out/_validation_report.txt` で件数・警告・施術カバレッジを確認
4. **反映**: `_out/clinics.generated.js` 等をデモへ (下記)

## CSV 列の説明

### clinic_list — クリニック
| 列 | 必須 | 説明 |
|----|:--:|----|
| clinic_name | ✓ | 院名 (一意) |
| area | | エリア (江南 / 明洞 …) |
| official_url / line_url / instagram_url / kakao_url / phone | | 予約チャネル (③で表示) |
| japanese_support | ✓ | `◎`=医師対応 / `○`=スタッフ常駐 / `△`=通訳 / `×`=翻訳アプリ |
| main_procedures | ✓ | 施術名を `;` 区切り (例: `ボトックス;スキンブースター`) → 自動で procedure id にマッピング |
| notes | | 補足 |

### influencer_list — インフルエンサー
`name, platform, url, followers, focus_area, recommended_clinics(;区切り), notes`

### reviews — 過去レビュー (OCR or 手入力)
`clinic_name, procedure, price, rating(1-5), text, source_platform(IG/Q&A/ブログ/YouTube), source_url, visited_at(例 2026-05), wait_minutes`

## デモへの反映

生成された `SEED_CLINICS` / `SEED_REVIEWS` は既存の `CLINICS` / `REVIEWS` と同じ構造。
- **暫定 (Phase 1)**: `_out/*.generated.js` の配列を該当 HTML の `CLINICS` / `REVIEWS` に追記マージ
- **将来 (50件超で推奨)**: 各 HTML から `<script src="seed/_out/clinics.generated.js">` を読み、
  `(window.SEED_CLINICS || []).concat(CLINICS)` で結合する形に切替 (大量データの保守性↑)

> **空ページ防止目標**: クリニック **50 件**。レポートが 50 件未満なら警告が出る。

## レビュー画像の OCR (任意・cost-free)

過去レビューがスクショの場合:
- **推奨**: 手作業で `reviews.csv` に転記 (品質・個人情報マスキングを担保しやすい)
- **OCR 補助**: Tesseract (`tesseract-ocr` + `jpn` 言語データ) が入っていれば
  `tesseract img.png out -l jpn` でテキスト化 → `reviews.csv` に貼付。
  ※ Tesseract 未導入なら手作業を推奨 (有料 API は使わない方針)。
- **マスキング必須**: 投稿者名・URL・クリニック名の一部を `ぼかし` (framework v1.3 の個人情報規則)。

## クリニック公式サイトのスクレイピング (任意)

`official_url` から院名・施術・価格を自動取得したい場合の補助は別途検討 (多くのサイトが bot を弾くため、
**ナツミさん手入力 or 目視確認を一次ソース**とし、スクレイピングは補完に留める)。
