# キュレーター 2 名 N=15 ラベリング 運用手順 (v1.3)

> **目的**: Phase 1 W5-W7 期間中に、人間キュレーター 2 名 (A / B) に正式 N=15 キャリブレーション セットを ラベリングしてもらい、相互一致率 (IAA) を測定して合格判定 → 本ラベリング (N=50) へ進める一連の作業を、ステップ by ステップで遂行可能にする
> **作成**: 2026-06-01 / Claude
> **対象**: Phase 1 担当 (シン・ブホン), キュレーター候補, 後続 Phase 2 担当者
> **依存ファイル**:
> - `prompts/p1-3_labeling_guide.md` (라벨링 가이드 + 측정 시트 형식)
> - `framework_v1.md` v1.4 (本音 5 段階 + 11 項目)
> - `prompts/calibration_set_n10.json` + `calibration_v1_3_patch.json` + `calibration_v1_2_additions.json`
> - `scripts/export_calibration_n15.py` (3 ファイル merge)
> - `demo/curator_n15_jp.html` (実作業 UI)
> - `scripts/w9_curator_iaa.py` (IAA 측정 계산기)
> - `scripts/build_curator_n15.py` (UI 재생성)
> - `scripts/preflight_validate.py` (사전 검증)

---

## 1. 全体フロー (W5 → W7)

```
W5 (6/25-7/1)        W6 (7/2-7/8)              W7 (7/9-7/15)
┌──────────────┐    ┌──────────────────┐    ┌────────────────┐
│ 1. 候補抽出 │ →  │ 4. 사전 학습     │ →  │ 7. IAA 結果     │
│ 2. 内定 2 名 │    │ 5. N=15 ラベリング│    │ 8. 본 라벨링 着手│
│ 3. オリエンテ│    │ 6. JSON 提出      │    │   (N=50)         │
└──────────────┘    └──────────────────┘    └────────────────┘
```

---

## 2. ステップ別 詳細

### Step 1: キュレーター 候補 抽出 (W5 月-水 / 6/25-6/27)

**책임자**: シン・ブホン

**候補プール**:
- 韓国在住日本人 LINE オープンチャット 6 グループ
- Facebook 「韓国在住日本人女性」 系 3 グループ
- Instagram フォロワーで美容関連投稿が体系的な人

**基準 (3 つ全て満たす)**:
- 韓国在住 ≥ 5 年 OR 韓国美容クリニック ≥ 5 件 経験
- 日本語 / 韓国語 両方ネイティブレベル
- 過去 SNS 投稿で **本音 / PR を区別する目線** が確認できる

**到達目標**: 候補 5 名以上、内定確度高そうな 3 名以上をリスト化

**송부 코피**: `prompts/p1-5_reviewer_recruitment_copy.md` §4.2 の キュレーター 誘致 DM テンプレ 사용

### Step 2: 키ュレーター A / B 内定 (W5 木-日 / 6/28-7/1)

**책임자**: シン・ブホン + クラスメソッドコリア法務

**작업**:
1. 候補 中 1 차 응답한 3 名과 オンライン 면접 (各 30 分)
2. NDA + 비밀유지 약정서 (캐주얼한 1 페이지) 서명
3. キュレーター A (在住者 베테랑) + B (시술 경험 풍부 タイプ) 균형 잡힌 2 名 확정

**보상 정책** (Tier 3 무비용 기조 内):
- 사전 학습 + N=15 ラベリング: **無償** (소요 약 75 분, 본인 학습 가치로 설명)
- Phase 1 後の本ラベリング (N=50): **1 件 ₩2,000-3,000 (韓国側決済) 또는 Amazon JP ギフト券 500-1,000 円** (Phase 2 예산 승인 후)
- 사전에 「Phase 1 무상 / Phase 2-3 부터 유상」 명확화

> 무상 협력の 정당화: 「자신の 名前が AI 정확도 측정 보고서 (Phase 1 終了報告) に共著として記載」 「Phase 4 課金 開始後の継続無料アクセス保証」 「次世代の Curator Team リーダー候補」 の 3 종 인센티브

### Step 3: オリエンテーション (W5 末 / 7/1)

**책임자**: シン・ブホン

**会議形式**: Zoom 60 분 + 사전 자료 사전 송부

**사전 송부 자료** (キュレーター A / B 양쪽):
- `framework_v1.md` (전문 PDF 화)
- `prompts/p1-3_labeling_guide.md` (인쇄 가능 형식)
- `demo/curator_n15_jp.html` URL (Cloudflare Pages)
- 본 운영 절차서 (본 파일)

**오리엔테이션 アジェンダ**:
| 시간 | 내용 |
|---|---|
| 0-10 분 | 자기소개 + Phase 1 全体 (W1-W12) 흐름 설명 |
| 10-25 분 | 本音 5 段階 + 11 項目 + 待機場所 L1/L2/L3 の概念説明 |
| 25-40 분 | curator_n15_jp.html 画面操作デモ |
| 40-50 분 | サンプル 1 件を 一緒에 라벨링 (캐디브레이션) |
| 50-55 분 | 작업 일정 (W6 内 N=15 完了) + IAA 측정 후 합격 기준 (≥ 80%) 설명 |
| 55-60 분 | Q&A + 사전 학습 권장사항 |

### Step 4: 사전 학습 (W6 月-水 / 7/2-7/4)

**책임자**: 각 큐레이터 (自律)

**期待 학습 양**:
- framework v1.4 + p1-3 ガイド 読み込み: 약 2 시간
- N=15 中 사전 공개 3 件 (각 등급 1 件씩 샘플) 으로 練習 라벨링: 약 30 분
- 의문점 list-up → 시ン에게 슬랙 質問

**완료 기준**:
- 「本音 5 段階」 の 정의를 한 마디로 말할 수 있다
- 「待機場所 L1/L2/L3」 の 키워드를 즉답할 수 있다
- 11 項目 中 자신이 추출하기 어려운 항목 3 개를 인지하고 있다

### Step 5: N=15 ラベリング 본 작업 (W6 木-土 / 7/5-7/7)

**책임자**: 각 큐레이터 (병렬, 상호 정답 공유 금지)

**작업 환경**:
- URL: `https://korea-beauty-honne-review.pages.dev/curator_n15_jp.html`
- 入力: review_id, review_text, language 만 표시 (ground_truth 비표시)
- 出力: 각 케이스별 grade + signals_applied + eleven_items_filled.count + needs_curator_review

**소요 시간**: 15 件 × 5 분 + 휴식 15 분 = 약 90 분

**제출**:
- curator_n15_jp.html の 「IAA 集計用 JSON 출력」 버튼 클릭
- 다운로드된 JSON 파일을 시ン에게 메일 송부 (파일명: `curator_a_2026-07-XX.json` / `curator_b_2026-07-XX.json`)

**도덕 룰**:
- 큐레이터 A 와 B 는 **결과 공유 금지** (IAA 측정の 의의)
- 본 운영서の §1 「全体フロー」 도식에 명시
- 만일 우연히 마주쳐 회화한 경우, 솔직히 시ン에게 보고 → 측정 재시도

### Step 6: 시ン 측の IAA 測定 (W6 末 / 7/7-7/8)

**책임자**: シン・ブホン

**스크립트 실행**:
```bash
cd korea-beauty-honne-review-workspace
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 의존성 없음 (anthropic 패키지 불필요)
python scripts/preflight_validate.py    # 사전 검증

# IAA 측정 본체
python scripts/w9_curator_iaa.py \
  --curator-a path/to/curator_a_2026-07-XX.json \
  --curator-b path/to/curator_b_2026-07-XX.json \
  --output scripts/_results/curator_iaa_w6.json
```

**산출 지표** (w9_curator_iaa.py の 출력):
| 지표 | 합격 임계값 | 의미 |
|---|---|---|
| 단순 일치율 (grade) | ≥ 80% (12/15) | A 와 B の grade 가 일치한 비율 |
| Linear weighted κ | ≥ 0.6 | 차이가 1 단계인 경우 부분 점수, 그 이상은 0 |
| Signal IoU (5 단계 시그널 평균) | ≥ 0.6 | 적용된 시그널 집합の Jaccard 평균 |
| 11 項目 충실도 평균 차이 | ≤ 1 件 | 각 케이스별 filled_count の |A - B| 평균 |

**합격 기준 (全て 통과 필요)**:
- 단순 일치율 ≥ 80% **AND** 
- weighted κ ≥ 0.6 **AND**
- Signal IoU ≥ 0.6 **AND**
- 11 項目 충실도 평균 차이 ≤ 1

### Step 7: 합격 / 미달 분기 (W7 月 / 7/9)

#### 7-A: 합격 시 (本ラベリング 진입)

1. キュレーター 2 名에게 「합격 + Phase 1 본 라벨링 (N=50) 착수」 통지
2. 본 라벨링 일정: W8-W11 (7/16-8/12) 4 주, 주 12-13 件 페이스
3. 보상 (Phase 2 예산 확정 후) 정식 안내
4. デモ会 (W7 木-金 / 7/9-15) 에서 본 IAA 결과 발표 → 신뢰성 어필 자료로 활용

#### 7-B: 미달 시 (재시도 또는 가이드 개정)

1. 시ン이 각 케이스별 A vs B 차이 항목 抽出 → 어느 단계 / 시그널에서 의견차가 큰지 확인
2. 차이 유형별 대응:

| 차이 유형 | 대응 |
|---|---|
| 등급 차이가 ±2 이상 多数 | キュレーター 2 명에게 framework v1.4 재학습 1 시간 + 차이가 컸던 3 件에 대한 토론 (해답 비공유 / 시ン이 중재) → 재시도 |
| 시그널 적용 차이 (예: P2 / N3 경계) | framework v1.3 の 시그널 정의를 v1.4 로 명확화 → 새 가이드 +N=15 재라벨링 |
| 待機場所 L1/L2/L3 차이가 多数 | p1-2 の 키워드 룰을 v3 로 보강 (한국어 키워드 + 부정문 처리 강화) |
| 11 項目 차이 큰 케이스가 多数 | 11 項目 추출 룰 (p1-2) の 「filled / not filled」 경계 명확화 |

3. 재시도 후에도 미달 시: キュレーター A 와 B の 적합성 재평가, 1 명 교체 또는 추가 1 명 모집 (Phase 1 W8-W9 까지 결정)

### Step 8: 本ラベリング N=50 着手 (W7-W11)

본 라벨링은 본 운영서の 범위 밖. 별도 운영 문서 (`_handoff/curator_n50_main_labeling_jp.md`) 를 W7 종료 시점에 작성.

---

## 3. 데이터 흐름 マップ

```
prompts/calibration_set_n10.json         ─┐
prompts/calibration_v1_3_patch.json     ─┼→ scripts/export_calibration_n15.py
prompts/calibration_v1_2_additions.json ─┘    ↓
                                              calibration_n15_merged.json (15 件)
                                              ↓
                                  scripts/build_curator_n15.py (UI 생성)
                                              ↓
                                  demo/curator_n15_jp.html (Cloudflare Pages)
                                              ↓
                              ┌───────────────┴───────────────┐
                              ↓                               ↓
              curator A 라벨링 (15 件)              curator B 라벨링 (15 件)
                              ↓                               ↓
              curator_a_2026-07-XX.json     curator_b_2026-07-XX.json
                              ↓                               ↓
                              └───────────────┬───────────────┘
                                              ↓
                                  scripts/w9_curator_iaa.py
                                              ↓
                                  scripts/_results/curator_iaa_w6.json
                                              ↓
                                  합격 / 미달 판정 (Step 7)
```

---

## 4. ファイル 산출물 명명 규칙

| 산출물 | 파일명 | 보관 위치 |
|---|---|---|
| キュレーター A 라벨링 결과 | `curator_a_YYYY-MM-DD.json` | `scripts/_results/` (gitignore) |
| キュレーター B 라벨링 결과 | `curator_b_YYYY-MM-DD.json` | `scripts/_results/` (gitignore) |
| IAA 측정 결과 | `curator_iaa_w<주차>.json` | `scripts/_results/` (gitignore) |
| 합격 / 미달 평가 노트 | `curator_iaa_w<주차>_review.md` | `_handoff/` (git) |
| 라벨링 가이드 개정 (필요 시) | framework_v1.md → v1.4 patch | 루트 |

> _results/ 디렉토리는 .gitignore 에 이미 등록 권장 명시되어 있음 (scripts/README.md §95). 큐레이터 정보는 외부 공유 자료가 아니므로 private 유지.

---

## 5. 운영 리스크 + 대응

| 리스크 | 발생 가능성 | 영향 | 대응 |
|---|---|---|---|
| キュレーター 1 명이 작업 중도 포기 | 中 | 高 | (a) 별도 후보 1 명을 W5 시점에 「대기」 상태로 확보 / (b) 1 名 만으로도 우선 N=15 라벨링 진행 + AI 비교로 임시 IAA 측정 |
| 큐레이터가 답을 외부에서 검색 | 低 | 高 | (a) framework の N3-1 「수치 부족」 등은 인터넷 검색으로 답이 나오지 않음 / (b) 라벨링 시간을 1 件당 5-7 분으로 제한 권장 |
| 두 큐레이터の 거주 시간대 차이가 큰 경우 (旅行者 출신 등) | 中 | 中 | 한 사람 작업 후 24 시간 이상 간격을 두고 두 번째 사람이 작업 (정답 누설 방지) |
| デモ会 까지 IAA 측정 미완료 | 中 | 高 | W6 종료 시 최소 1 명の 결과라도 발표 + 두 번째 결과는 W7 デモ会 直前 까지 |
| 큐레이터の 보상 약정에 대한 인식 차이 | 中 | 中 | Step 2 の NDA + 보상 정책서를 명문화 → 사인 받기 |

---

## 6. 다음 세션을 위한 메모

본 운영서를 활용하는 시점에 메모리에서 호출할 키 정보:

- **타임라인 키 일자**: W5 (6/25-7/1) 후보 추출 / W6 (7/2-7/8) 라벨링 / W7 (7/9-7/15) IAA 판정 + デモ会
- **합격 4 조건**: 단순 일치율 ≥ 80% AND κ ≥ 0.6 AND IoU ≥ 0.6 AND 11 項目 差 ≤ 1
- **Tier 3 무비용 적용**: 사전 학습 + N=15 까지는 無償, Phase 2 부터 件당 보상
- **NDA 및 비밀 유지**: 큐레이터 간 답 공유 금지, 시ン이 결과 수집 단일 창구
- **데모회 활용**: IAA 결과를 신뢰성 어필 자료로 데모회 (W7) 에서 발표

이상の 약속은 본 파일에 의해 갱신되며, 큐레이터 모집·면접 시 본 파일을 자기소개 자료로 제시 가능 (PDF 변환).

---

## 7. 担당자 (Yi Natsumi CEO) 송부 대상 여부

- **送付対象外**: 본 운영서는 사내 작업 절차서. 데모회 (W7) 에서 IAA 결과 1 페이지 요약만 공유.
- 担당자에게 진척 보고할 때는 「큐레이터 2 명 IAA 측정 완료 → 합격 / 미달」 の 결과 1 행만 전달.
- 운영 절차 상세를 묻는 경우에는 본 파일을 PDF 변환하여 1 차 답변.

---

## 8. 결론 (1 페이지 요약)

> Phase 1 W5-W7 の 3 주간, 한국 거주 일본인 2 名 (베테랑 + 시술 경험형 균형) 을 큐레이터로 영입하여 정식 N=15 캘리브레이션 세트에 대한 ラベリング 을 의뢰. 합격 4 조건 (일치율 80% / κ 0.6 / IoU 0.6 / 11 項目 差 ≤ 1) 모두 통과 시 W8-W11 본 라벨링 (N=50) 진입. 미달 시 framework v1.4 개정 + 재시도. 비용은 Phase 1 동안 無償, Phase 2 부터 件당 ₩2,000-3,000 또는 Amazon JP 권으로 보상.

