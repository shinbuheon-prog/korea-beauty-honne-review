# 全体戦略 + 7 月デモ逆算プラン (JP) — NotebookLM/Gemini Source 用

> **目的**: AI ツール (NotebookLM / Gemini / Gamma 等) のソースに追加することで、生成されるスライド/音声に **「Phase 0 → 4 全体俯瞰 + 7 月デモ逆算」** を自動反映させる
> **言語**: 日本語
> **発信**: シン・ブホン (Shin Buheon) / クラスメソッドコリア株式会社 / shin.buheon@classmethod.kr
> **更新**: 2026-05-28

---

## 1. プロジェクト全体俯瞰 (12 ヶ月計画)

| Phase | 期間 | 主な目的 | アウトプット |
|---|---|---|---|
| **Phase 0** (今ここ) | 1 週間 (5/22-5/28) | 設計の確定 | 設計案 v1.2 / framework v1.1 / GitHub repo |
| **Phase 1** | 3 ヶ月 (6 月〜8 月) | AI とデータの準備 | 真偽判定 AI v1 + 初期レビュー 50-100 件 + キュレーター 2 名 |
| **Phase 2** | 3 ヶ月 (9 月〜11 月) | Web 版の構築 | Next.js + Supabase + AWS Bedrock 統合 / レビュー 300 件 |
| **Phase 3** | 3 ヶ月 (12 月〜翌 2 月) | 公開 + ユーザー獲得 | 公開 URL + アクティブ 100-500 名 + 精度測定 N=200 |
| **Phase 4** | 3 ヶ月 (3 月〜5 月) | 課金テスト + 拡大 | 月 500 円プランテスト + 累計 1,000 件 |

**12 ヶ月後の状態**: 日本人が韓国美容クリニックを選ぶ時の「最初に見る場所」 になっていることを目指す。

---

## 2. Phase 0 で完了したこと (2026-05-28 時点)

担当者ご確認待ちの裏側で、以下はすべて完了済:

### 2.1 設計文書
- `framework_v1.md` v1.1 — 本音 5 段階 + 検証 10 項目 (待ち時間追加)
- `設計案_v1.2_確定差分_JP.md` — 担当者フィードバック反映の確定差分
- 設計案 v1.1 原本 (audit 用)

### 2.2 AI プロンプト (Claude 直接作成)
- `prompts/p1-1_truth_classifier_v1.md` — 本音 5 段階 真偽判定 AI v1
- `prompts/p1-2_ten_items_extractor_v1.md` — 10 項目構造化抽出 AI v1
- `prompts/p1-3_labeling_guide.md` — キュレーター向けラベリングガイド + 一致率測定シート

### 2.3 開発委任仕様書 (Codex 用 Phase 2 準備)
- `codex_tasks/c-1_nextjs_app_router_boilerplate.md` — Next.js 14 + TypeScript + Tailwind + Supabase + Bedrock 骨格
- `codex_tasks/c-2_supabase_schema.md` — 8 テーブル + RLS + Mermaid ERD
- `codex_tasks/c-3_receipt_ocr_validator.md` — 領収書/予約メール/SNS スクショ OCR + 一致検証

### 2.4 リポジトリ
- GitHub private repository (https://github.com/shinbuheon-prog/korea-beauty-honne-review)
- 16 ファイル / commit b32edb4 まで進行

→ 「**担当者の GO サインさえあれば、明日から Phase 1 Sprint 開始可能**」 の状態。

---

## 3. 7 月中旬デモに向けた 7 週間逆算プラン

> **デモゴール**: 「動くもの」 を担当者 + 関係者にお見せする。サンプル 5-10 件のレビューが AI 判定を経て 5 段階で表示され、「待ち時間」 軸でクリニック比較できる Web デモ。

### Week 1 (5/28 〜 6/3) — 土台完成 ✅ **今週**
- 設計確定 / プロンプト v1 完成 / GitHub repo / 担当者送付資料完成
- **担当者から「待ち時間」設計 OK 取得** (Phase 1 着手条件)

### Week 2 (6/4 〜 6/10) — AI が動く
- 真偽判定 AI v1 を実際に Anthropic API で動作確認
- 10 項目抽出 AI v1 動作確認
- サンプル 5-10 件 (synthetic + 手動キュレート) で AI 判定テスト
- 出力フォーマット微調整 + プロンプトキャッシング設定

### Week 3 (6/11 〜 6/17) — デモ画面の試作
- 静的 HTML or Next.js 簡易版でレビュー一覧 UI
- 5 段階フィルタ + 待ち時間比較ビュー
- サンプルレビューに pre-computed 判定結果を埋め込み

### Week 4 (6/18 〜 6/24) — SNS 募集開始
- X / Threads / Instagram 3 アカウント開設
- 在住者 + 旅行者 両チャネル並行募集コピー投稿
- 最初の real レビュー 5-10 件収集着手

### Week 5 (6/25 〜 7/1) — リアルデータ統合
- 集まった real レビューを AI 判定 → デモに反映
- キュレーター (社内 1 名 + 外部 1 名候補) で初回ラベリング
- 一致率初測定 (N=10 caliblation)

### Week 6 (7/2 〜 7/8) — 仕上げ + リハーサル
- UX 微調整 / バグ修正
- デモストーリー作り (10 分プレゼン)
- 担当者プレビュー (内部 dry run)

### Week 7 (7/9 〜 7/15) — **デモ会** 🎯
- 担当者 + 関係者にお披露目
- フィードバック収集 → Phase 1 後半 (8 月) の方向修正
- 次マイルストーン (Phase 2 着手判断) の合意形成

---

## 4. デモのスコープ (7 月時点で動くもの)

### IN SCOPE
- Web 画面 (Next.js or 静的 HTML)
- サンプルレビュー 10-15 件 (synthetic 5 + real 5-10)
- AI 真偽判定 (5 段階) の結果表示
- 10 項目構造化結果の表示 (特に **待ち時間軸での比較**)
- クリニック 2-3 件の比較ビュー
- レスポンシブ (モバイルでも見られる)

### OUT OF SCOPE (Phase 2 以降)
- 認証 (OAuth / 電話認証)
- 領収書 OCR
- リアルタイム データベース (Supabase 統合は Phase 2)
- 多言語切替 UI
- 課金システム

→ 「**最小限だが、コンセプトの心臓部 (本音判定 + 待ち時間軸) は動く**」 の方針。

---

## 5. デモの語り口 (Storytelling)

担当者 + 関係者へのデモ説明 5 章:

1. **Why** — なぜこのサービスが必要か (情報過多の中の不信感)
2. **Insight** — 担当者からの 4 つのフィードバックがこう活きている
3. **Demo** — 実際に動かしてみる (3 件のサンプルレビュー → AI 判定 → 比較)
4. **What's Next** — Phase 2 (Web 版) で次に作るもの
5. **Ask** — 引き続きいただきたいフィードバック + 残り 5 つの質問への合意

---

## 6. リスクと対策

| リスク | 対策 |
|---|---|
| 6 月中の real レビュー集まらない | synthetic 中心でデモ実行可能な構造に設計 |
| AI 判定の精度が低い (一致率 < 50%) | プロンプト調整 + キュレーター手動補完 |
| Codex 連携の遅延 (Next.js boilerplate) | 静的 HTML demo fallback プラン (現 HTML プレゼンの応用) |
| 担当者から大幅変更要望 | 「待ち時間」設計のみ受領、それ以外は Phase 1 後半で対応 |
| 私 (1 名) のリソース限界 | Codex 委任 + AI ペアプロでカバー |

---

## 7. 12 ヶ月ロードマップから見た 7 月デモの位置

```
[Phase 0 完了] → [Phase 1 中盤] = 7月デモ → [Phase 1 完了] → [Phase 2 着手]
    5月末          7月15日             8月末            9月
                                                              ↓
                                                       Web 版本格構築
                                                              ↓
                                                       [Phase 2 完了]
                                                            11月末
                                                              ↓
                                                       [Phase 3 公開]
                                                            翌2月末
                                                              ↓
                                                       [Phase 4 課金]
                                                            翌5月末
```

→ **7 月デモは「Phase 1 中盤の節目」** であり、ここでの担当者フィードバックが **Phase 2 (Web 版本格構築) の方向性を決める** 重要なマイルストーン。

---

## 8. 連絡先

- **シン・ブホン (Shin Buheon)**
- **クラスメソッドコリア株式会社**
- shin.buheon@classmethod.kr
- GitHub: https://github.com/shinbuheon-prog/korea-beauty-honne-review (private)
