# 共有資料まとめ（2026-06-11 時点・最新版）

> Slack 添付用。「待ち時間」認識合わせ + 現在までのデモ・資料リンク。
> ※ ライブURLは GitHub から自動デプロイ。最新 push 反映を一度ご確認ください（問診/予約ページは今回新規）。

## ★ 添付メッセージ（最終版・そのまま貼り付け）

```
資料を添付します📎

▼ 機能アップデート紹介（スライド5枚・PDF添付）
　「問診 → 推奨 → 予約」の一気通貫と「待ち時間」の定義をまとめました。

▼ ライブデモ（最新版）
全体：https://korea-beauty-honne-review.pages.dev/index.html
・お悩み問診：https://korea-beauty-honne-review.pages.dev/monshin_jp.html
・相談予約フロー：https://korea-beauty-honne-review.pages.dev/booking_jp.html
・クリニック比較(待ち時間×待機場所)：https://korea-beauty-honne-review.pages.dev/clinics_jp.html
・待ち時間ヒートマップ：https://korea-beauty-honne-review.pages.dev/heatmap_jp.html
ソース(GitHub)：https://github.com/shinbuheon-prog/korea-beauty-honne-review

▼ 今回のアップデート要約
・お悩み問診 → AI が施術＋本音点の高いクリニックを推奨（日/英）
・施術カテゴリ検索／事前アンケート（在韓・在日の2フォーム）
・予約方法表示 ＋ 3-Step 相談予約フロー（本音点を運ぶ）
・問診データ分析（アルゴリズム高度化の入口）／日本語化・UI整理
・待ち時間＝受付〜施術開始(苦痛総合) ／ トータル所要＝プランナーで自動算出

ご確認よろしくお願いします🙏
```

## 🔗 ライブデモ（最新版）

**全体トップ**：https://korea-beauty-honne-review.pages.dev/index.html

**「待ち時間」まわり（今回の論点に直結）**
- 待ち時間 ヒートマップ（曜日×時間帯）：https://korea-beauty-honne-review.pages.dev/heatmap_jp.html
- 1日プランナー（はしご累計・トータル所要を自動算出）：https://korea-beauty-honne-review.pages.dev/planner_jp.html
- クリニック比較（**待ち時間 × 待機場所 = 苦痛総合**）：https://korea-beauty-honne-review.pages.dev/clinics_jp.html

**お悩み問診 → 予約フロー（今回の新規追加）**
- お悩み問診（症状→AI 施術/クリニック推奨）：https://korea-beauty-honne-review.pages.dev/monshin_jp.html
- 3-Step 相談予約フロー：https://korea-beauty-honne-review.pages.dev/booking_jp.html

**ソース全体（GitHub）**：https://github.com/shinbuheon-prog/korea-beauty-honne-review

## 📝 「待ち時間」の定義（認識合わせ）

- **待ち時間** ＝ ①受付〜施術開始まで（＝待たされている時間。苦痛のいちばん大きな部分）
  → 「待機場所の質（個室／大部屋／ロビー）」と掛け合わせて **"苦痛総合"** を算出。
- **トータル所要時間** ＝ ②受付〜退院までの滞在全体
  → **別概念**。1日プランナー（はしご）の累積計算に使用（フォームでは聞かず、プランナーで自動算出）。

**アンケート方針**：待ち時間＝任意（「受付〜施術開始」の一言を添える。◯分の代わりに `~30分 / 30〜60分 / …` の選択式でもOK）／ トータル所要＝フォームでは聞かない ／ 年齢＝任意。
（詳細：`framework_v1.md` の「待ち時間」項目 v1.4 明確化）

## 🆕 現在までのアップデート要約

| 区分 | 内容 |
|------|------|
| Sprint 1 | お悩み問診 + 2つの入口 + 施術カテゴリ検索 + 事前アンケート（居住地別）+ UI 圧縮 |
| Sprint 2 / Phase 2 | クリニック予約方法表示 + **3-Step 相談予約フロー** + 問診データ分析 |
| 品質 | 韓国語混在の除去（自然な日本語へ）・敬称統一 |

---
*この資料の元ファイル: `_handoff/comms/2026-06-11_share_materials_jp.md`*
