# 導入事例リサーチ → Honne 適用要素タスク化

> 類似BM・ベンチマーク7サービスの**導入事例/導入インタビュー(case study)**を調査し、Honne(韓国美容 本音レビュー)に**転用できる具体要素**をタスク化。
> 2026-06-15 / 出典は各行に明記。料金絶対額は各社非公開のため「課金方式」と公開数字で評価。

## 0. 調査対象と一次的な学び

| サービス | 種別 | 核心の学び(導入事例由来) |
|---|---|---|
| **Sansan** | 名刺データ資産化 | AI×人の二重チェックで**精度100%を売る**／CS伴走で**解約率0.60%**／初期取込+月額+CS運用支援の3層課金 |
| **Trustpilot** | 検証レビューB2B SaaS | **広告ROI言語**(CPC-35%/収益+180%)で導入決定／**自動レビュー招待**でゼロ立ち上げ摩擦を解消／レビュー分析を「経営の目」に |
| **Zocdoc** | 医療予約MP | **稼働率最大化**(空き枠を埋める)の言語／EHR連携で運用負荷を軽く |
| **강남언니** | 美容医療(日本進出) | **集客×運営効率(職員約50%減)のダブル訴求**／**CPV型・相談完了は無課金**(成果手前で止める) |
| **トリビュー** | 美容口コミ予約 | **85%が患者増・76%が満足**／**完全成果報酬(来院で課金)**／「数より質(意欲の強い患者)」 |
| **@cosme** | 口コミ→データ→EC | 受賞ロゴを**希少ライセンス商品化**(ランクイン0.3%)／生データでなく**クラスタ抽出・市場発見コンサル**で高単価 |
| **The RealReal** | 専門家鑑定再販 | 鑑定者の**"出自"を信頼の物語**に／**年次レポートで業界の評価基準を握る**／供給側はハンズオフ+手数料階層化(GMV81%がリピート委託者) |

## 1. 横断・適用要素マトリクス(優先度付き)

| # | 適用要素 | 出典事例 | Honne への落とし込み | 反映先 | 優先 |
|---|---------|---------|---------------------|--------|:--:|
| A | **成果報酬型課金(来院で課金・相談は無料)** | トリビュー/강남언니 | PoC課金を「本音検証レビュー経由で**来院した時だけ課金**、相談・問い合わせは無料」に。日本送客に懐疑的な韓国クリニックの初回障壁を下げる | 応募§5-2/3, 04ROI §5, partner_deck §7 | **P0** |
| B | **「数より質＋稼働率」で売る** | トリビュー/Zocdoc | 「検証済みだから来る人は本気」「空き枠を埋め稼働最大化」を営業コアに。安売り集客と差別化 | partner_deck §3·§7, 営業トーク | **P0** |
| C | **検証精度(AI×人IAA)を第一メッセージ化** | Sansan | 機能でなく**検証精度そのもの**を売る。IAA≥80%・二重チェックをKPIとして前面化 | 応募§3, partner_deck §4 | **P0** |
| D | **広告ROI言語で口説く＋1号事例を最優先で作る** | Trustpilot | 「Honne掲載でCPA改善」をフックに。PoCで**クリニック1号のCPA改善proof事例**を最優先で作る | PoC計画, partner_deck §11 | **P1** |
| E | **施術後の検証レビュー自動招待を標準機能化** | Trustpilot | 領収書認証レビューを「施術後に自動依頼」する動線をデモ/GASに。ゼロ立ち上げ摩擦を解消し件数を積む | demo(booking/monshin), GAS | **P1** |
| F | **集客に「運営データレポート」を抱き合わせ工数肩代わり** | 강남언니 | 本音/PR比率・来院転換・施術別の本音傾向を可視化し、レビュー運用・メニュー設計の工数を肩代わり=粘着性UP | 応募§5-1②, partner_deck §7 | **P1** |
| G | **本音認証バッジを希少ライセンス商品化** | @cosme | 取得難度の高い認証として設計し、広告・LP掲出権を有償ライセンス。希少性(取得率)を明示 | 応募§5-2, BM差別化§2① | **P1** |
| H | **年次「韓国美容 本音インデックス」レポート構想** | @cosme/RealReal | 生データ販売でなく、業界の評価基準を握るメディア/B2G武器に。最も模倣困難で高単価 | BM差別化§7-3, 04ROI §6, ロードマップ | **P2** |
| I | **キュレーター"出自"の物語化＋レビュアー経済(階層報酬・殿堂)** | RealReal/@cosme | 「元クリニック勤務/専門資格」のキュレーターを前面に。供給側は負担最小化+貢献度別の段階報酬・殿堂制度で継続供給 | 応募§5-1(堀注), BM差別化§3-4 | **P2** |
| J | **3層課金＋CS伴走を有償価値に(解約防止)** | Sansan | 初期取込+月額+**CS運用支援**の3層。伴走を有償の継続価値として正当化、チャーン抑制 | 応募§5, 04ROI §5 | **P2** |
| K | **検証データは"連携できる形"で売る(正規化マスタ)** | Sansan Data Hub/Zocdoc | クリニック名・施術名・本音スコアの**正規化マスタ**整備をデータライセンスの前提に。CRM/SFA連携可で企業課金されやすく | データライセンス設計, Phase2 | **P2** |

## 2. タスク一覧(このセッションで TaskCreate 登録)

- **P0** — A:成果報酬型課金へ再設計 / B:「質×稼働率」営業フレーム / C:検証精度を第一メッセージ化
- **P1** — D:1号CPA改善事例づくり計画 / E:施術後レビュー自動招待動線 / F:運営データレポート商品化 / G:認証バッジのライセンス商品化
- **P2** — H:年次本音インデックス構想 / I:キュレーター物語化+レビュアー経済 / J:3層課金+CS伴走 / K:正規化マスタ整備

## 3. 出典(主要)
- Sansan: [OCR精度](https://jp.corp-sansan.com/news/2020/dsoc_ocr.html) / [CS実行戦略(解約率0.6%)](https://jp.corp-sansan.com/news/2020/cs_execution_strategy.html) / [事例:エレコム](https://jp.sansan.com/case/elecom/) / [事例:三井住友カード](https://prtimes.jp/main/html/rd/p/000000594.000049627.html)
- Trustpilot: [Answer-4u(CPC-35%)](https://business.trustpilot.com/customer-stories/service-companies/customer-feedback-reduced-cost-per-click-by-35-for-answer-4u) / [ThriftBooks(収益+180%)](https://us.business.trustpilot.com/reviews/thrift-books-doubles-revenue-with-trustpilot) / [料金](https://business.trustpilot.com/pricing)
- Zocdoc: [TDS事例(予約80%が3日以内)](https://www.zocdoc.com/resources/case-studies/how-the-dermatology-specialists-fuels-growth-with-zocdoc/)
- 강남언니: [規模・職員50%減(cityhoppers)](https://www.cityhoppers.co/p/924) / [CPV課金(i-boss)](https://www.i-boss.co.kr/ab-7684-920) / [日本売上8倍(Newsis)](https://www.newsis.com/view/NISX20221212_0002119562)
- トリビュー: [85%患者増(PR TIMES)](https://prtimes.jp/main/html/rd/p/000000030.000047703.html) / [成果報酬・運用(CLIUS)](https://clius.jp/mag/2022/10/11/biyo-kuchikomi-tribeau/)
- @cosme: [for BUSINESS ランキングライセンス](https://business.cosme.net/service/ranking) / [データコンサル(Treasure Data)](https://www.treasuredata.co.jp/customers/tdcw2024scdigital/) / [EC+37%(日経xTREND)](https://xtrend.nikkei.com/atcl/contents/casestudy/00012/00027/)
- The RealReal: [鑑定処理+30%・手数料設計(matrixbcg)](https://matrixbcg.com/blogs/how-it-works/therealreal) / [2025 Resale Report](https://www.therealreal.com/resale-report-2025) / [Salesforce事例](https://www.salesforce.com/customer-stories/the-realreal/)

---
*v0.1 — 関連: `cac2_benchmark_bm_2026-06-15.md`, `cac2_bm_differentiation_2026-06-15.md`(§7 Sansan)。数値の一次確認が必要な項目はデック転用時に再検証。*
