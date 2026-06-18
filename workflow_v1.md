# ワークフロー 다이어그램 v1.3 (Mermaid)

> **버전**: v1.3 (2026-05-29)
> **用途**: 認識合わせ MTG 자료 + Phase 2 개발 가이드
> **표기**: Mermaid `flowchart` / `sequenceDiagram` (mermaid.live 또는 GitHub 자동 렌더)
> **関連**: [framework_v1.md](framework_v1.md) v1.4 + [erd_v1.md](erd_v1.md)

---

## 1. レビュアー オンボーディング → 投稿 → 公開 (메인 워크플로우)

```mermaid
flowchart TD
    Start([レビュアー候補が興味]) --> R1[SNS 投稿 / 募集 ページ閲覧]
    R1 --> R2{recruit_jp.html<br>応募 フォーム入力}
    R2 -->|応募 送信| R3[メール 受信<br>shin.buheon@classmethod.kr]
    R3 --> R4[シン: 24h以内に<br>確認 + 事前ヒアリング 設定]
    R4 --> R5[10-15 分 ヒアリング<br>オンライン / LINE]
    R5 --> R6{Phase 1 W7<br>β サイト 公開待ち}
    R6 -->|公開後| R7[β サイト で OAuth ログイン]
    R7 --> R8[電話 認証 + 居住国 登録<br>S5-1 自動 通過]
    R8 --> R9[レビュー 作成 開始]

    R9 --> W1[1) 11 項目 入力 開始]
    W1 --> W2{3 行以上?}
    W2 -->|< 100字| W2A[登録拒絶<br>再記述案内]
    W2A -.-> W1
    W2 -->|≥ 100字| W3[2) 取引証明 アップロード]

    W3 --> W3A{証明 タイプ}
    W3A -->|領収書| W3B[OCR 抽出<br>+ クリニック マッチング<br>+ 加点]
    W3A -->|予約メール| W3C[病院名·日付 抽出]
    W3A -->|SNS スクショ| W3D[公式アカ 識別]
    W3A -->|なし| W3E[認証 スキップ<br>⭐⭐⭐⭐⭐ 不可]

    W3B & W3C & W3D & W3E --> W4[3) 待機場所質 選択<br>L1 / L2 / L3]
    W4 --> W5[4) 訪問日時 入力<br>visited_at]
    W5 --> W6{旅行者<br>はしご?}
    W6 -->|Yes| W7[5) hashigo_session 紐づけ]
    W6 -->|No| W8
    W7 --> W8[6) 投稿 確認 → 送信]

    W8 --> AI1[AI v1: P1-1 真偽判定]
    AI1 --> AI2[AI v1: P1-2 11項目抽出]
    AI2 --> AI3{etc grade}
    AI3 -->|⭐⭐⭐⭐⭐| Pub[即時 公開]
    AI3 -->|⭐⭐⭐⭐| Pub
    AI3 -->|⭐⭐⭐ 中立| CR[キュレーター キュー]
    AI3 -->|⭐⭐ 疑い| CR
    AI3 -->|⭐ PR 確定| Hide[基本 非表示<br>キュレーター 確認]

    CR --> CR1[キュレーター 2 名 ブラインド ラベリング]
    CR1 --> CR2{一致率}
    CR2 -->|≥ 80%| Pub
    CR2 -->|< 80%| CR3[第 3 キュレーター 재검토]
    CR3 --> Pub

    Hide --> H1[作成者 通知 + 異議申立 期限]
    H1 -.-> CR1
    Pub --> End([公開 完了<br>일반 ユーザー閲覧 可能])

    style Start fill:#7FCFB1,color:#fff
    style End fill:#3D8B72,color:#fff
    style AI1 fill:#DDF1E5
    style AI2 fill:#DDF1E5
    style AI3 fill:#FEF8E7
    style CR fill:#FEF8E7
    style W2A fill:#FCEFED,color:#C44536
    style Hide fill:#FCEFED,color:#C44536
```

**핵심 분기점**:
- `W2`: 3 행 룰 게이트 (100자 미만 = 등록 거절)
- `W3A`: 4 가지 인증 분기 (영수증만 가점)
- `W6`: 旅行者 はしご セッション 분기 (1 日 2-3 件 묶음)
- `AI3`: 5 단계 자동 분류 + 큐레이터 큐 분기
- `CR2`: 큐레이터 일치율 게이트 (80% 미달 = 제 3 큐레이터)

---

## 2. キュレーター キャリブレーション (Phase 1 W5-W10)

```mermaid
sequenceDiagram
    actor C as キュレーター 候補
    participant System as 正式 N15 サイト (curator_n15_jp.html)
    participant Cal as Calibration N=15
    participant GT as Ground Truth

    Note over C,GT: Phase 1 W5: 큐레이터 후보 접촉
    C->>System: curator_n15_jp.html 접속
    System->>C: framework v1.4 사전 학습 안내

    Note over C,GT: Phase 1 W6-W7: 캘리브레이션
    C->>Cal: 15 件 ブラインド ラベリング 開始
    loop 15 件 each
        Cal->>C: cal-XXX 표시 (텍스트 + 메타)
        C->>C: 등급 + 시그널 + 11 항목 선택
        C->>Cal: 라벨 保存 (localStorage)
    end

    C->>System: 全件 完了 → 결과 보기
    System->>GT: ground_truth 비교
    GT->>System: ・simple_agreement_rate<br>・Cohen's κ<br>・signal IoU
    System->>C: 一致率 + Phase 1 通過 게이트 判定

    alt 一致率 ≥ 80%
        System->>C: ✅ 通過 — 本格 N=50 ラベリング 進入 可能
        C->>System: JSON 결과 다운로드
    else 一致率 < 80%
        System->>C: ❌ 미달 — framework + p1-3 가이드 재학습 권장
        C-->>Cal: 24h 후 재시도 (최대 3 회)
    end

    Note over C,GT: Phase 1 W8-W10: 본격 라벨링
    C->>System: 計 50 件 のキュレーター 작업
    System->>GT: AI v1 vs キュレーター 일치율 측정
    GT->>System: 측정 보고서
```

**관문**:
- 캘리브레이션 합격선: 일치율 **≥ 80%** (계산 기준은 단순 일치 + Cohen's κ)
- AI v1 통과 게이트: 큐레이터 ↔ AI v1 일치율 **≥ 70%** (framework §8)
- 미달 시 framework v1.4 검토 트리거

---

## 3. 旅行者 「はしご」 セッション 추적 (v1.3 신규)

```mermaid
flowchart LR
    T([旅行者 訪韓 計画]) --> P1[1日プランナー UI<br>クリニック 2-3 件 入力]

    P1 --> P2[システム: 推定 累積待ち時間 計算]
    P2 --> P2A[各クリニック<br>平均待ち時間<br>+ 待機場所質 + 訪問時間帯]
    P2A --> P2B[訪問順 + 移動時間<br>余裕 設定]

    P2B --> P3{総 計画時間<br>< 8 時間?}
    P3 -->|Yes| P4[ハシゴ プラン 確定<br>hashigo_sessions レコード生成]
    P3 -->|No| P3A[警告:<br>3 件目 キャンセル<br>リスク 高]
    P3A --> P3B[2 件に減らす提案]
    P3B -.-> P2

    P4 --> Visit1[クリニック 1 訪問]
    Visit1 --> V1A[受付 → カウンセリング → 施術]
    V1A --> V1B[実際 待ち時間 記録]
    V1B --> Visit2[クリニック 2 訪問]
    Visit2 --> V2A[時間 ズレ チェック]

    V2A --> V2B{予定より 30 分以上 遅延?}
    V2B -->|Yes| V2C[クリニック 3 への 予約変更案内]
    V2B -->|No| Visit3[クリニック 3 訪問]
    V2C --> Visit3
    Visit3 --> End([1 日終了<br>session レコード 更新<br>+ レビュー 作成 推奨])

    style T fill:#7FCFB1,color:#fff
    style End fill:#3D8B72,color:#fff
    style P3A fill:#FEF8E7
    style V2C fill:#FEF8E7
```

**핵심 値 提供**:
- **事前**: 累積待ち時間 + 待機場所質 으로 「ハシゴ難易度」 점수 (○ / △ / ×)
- **当日**: 실시간 지연 추적 + 다음 클리닉 알림
- **事後**: session 데이터로 レビュー 작성 + 다른 旅行者 への 인사이트 공유

---

## 4. AI v1 → 큐레이터 → 공개 데이터 흐름 (시스템 시퀀스)

```mermaid
sequenceDiagram
    actor User as レビュアー
    participant Web as Web UI
    participant API as Next.js API
    participant DB as Supabase
    participant AI as Bedrock Claude
    participant Cur as キュレーター キュー

    User->>Web: 11 項目 + 待機場所質 入力
    Web->>API: POST /api/reviews
    API->>DB: INSERT reviews (status='pending')
    API-->>Web: 受付 確認 (id, status)

    Note over API,AI: バックグラウンド 処理
    API->>AI: P1-2 11 項目抽出 (Sonnet 4.6 + cache)
    AI-->>API: items_jsonb + filled_count
    API->>AI: P1-1 真偽判定 (text + items + context)
    AI-->>API: grade + signals + confidence

    API->>DB: UPDATE reviews SET grade, signals_jsonb, ...

    alt grade >= 4 && confidence >= 0.7
        API->>DB: UPDATE status='published'
        API->>User: メール: 公開完了
    else grade == 3 || confidence < 0.7
        API->>Cur: needs_curator_review = true
        Note over Cur: キュレーター 2 名 ブラインド ラベリング
        Cur->>DB: labeling_records 2 件 INSERT
        DB->>API: 一致率 ≥ 80% 결과
        alt 일치 + 등급 ≥ 3
            API->>DB: UPDATE status='published'
            API->>User: メール: キュレーター承認 + 公開
        else 일치 + 등급 < 3
            API->>DB: UPDATE status='flagged'
            API->>User: メール: 修正案内 (異議申立 可)
        end
    else grade <= 2 (PR 疑い)
        API->>DB: UPDATE status='flagged' (UI 隠し)
        Cur->>Cur: 手動 再検討 (最大 24h)
    end

    Note over User,DB: status='published' 이후 일반 검색 가능
```

**관건 SLO** (Phase 2 후반 측정):
- AI v1 응답 시간: **≤ 5 초** (Sonnet 4.6 + prompt caching)
- 큐레이터 처리: **≤ 24 시간** (W12 시점 50 건 / 주 / 큐레이터 2 명)
- 작성자 통지 메일: **즉시** (Supabase Edge Function)

---

## 5. クリニック 마스터 — 待機場所 + 평균 待ち時間 自動 갱신

```mermaid
flowchart TD
    R[新 レビュー 公開] --> S[scheduled job<br>1 日 1 回 02:00 KST]
    S --> Q1[クリニック 単位 集計]

    Q1 --> Q1A[平均 待ち時間<br>= AVG 区間中央値マッピング items.wait_time.band<br>※v1.4: 区間enum→中央値 15/45/90/150 変換後に平均]
    Q1 --> Q1B[待機場所質 分布<br>L1 : L2 : L3 比率]
    Q1 --> Q1C[平均 等級<br>= AVG reviews.grade WHERE grade ≥ 3]
    Q1 --> Q1D[曜日·時間帯 ヒートマップ<br>= COUNT GROUP BY EXTRACT day, hour]

    Q1A & Q1B & Q1C & Q1D --> Aggr[clinic_stats テーブル<br>UPSERT]

    Aggr --> View[clinics_jp.html<br>動的 表示]
    Aggr --> Plan[1 日プランナー<br>計算 입력]
    Aggr --> Heat[ヒートマップ 시각화]

    style R fill:#7FCFB1,color:#fff
    style View fill:#DDF1E5
    style Plan fill:#DDF1E5
    style Heat fill:#DDF1E5
```

**`clinic_stats` 테이블** (Phase 2 추가 후보):
- clinic_id (PK)
- avg_wait_minutes
- wait_environment_distribution (jsonb)
- avg_grade
- weekday_heatmap (jsonb: {monday: {9: 45, 10: 52, ...}, tuesday: ...})
- review_count
- last_updated_at

→ frontend 가 매 요청마다 reviews 전체를 집계할 필요 없이 사전 계산된 통계로 빠르게 로딩.

---

## 6. MTG 활용 가이드

### 6.1 미팅 자료 구성

이 워크플로우 도식들은 **인식 합わせ MTG 의 Agenda 2** 에서 다음 순서로 사용:

| 시점 | 활용 도식 | 메시지 |
|---|---|---|
| 「待機場所質」 설명시 | §1 메인 워크플로우 의 W4 노드 (L1/L2/L3 선택) | 「リビュアー が 投稿時 に 3 段階から 選択」 |
| 「ハシゴ パターン」 설명시 | §3 旅行者 はしご | 「旅行者の 事前 計画 + 当日 リアルタイム支援」 |
| AI · 큐레이터 흐름 설명시 | §4 시퀀스 다이어그램 | 「90% 자동, 10% 큐레이터 介入」 |
| 「データ 蓄積 効果」 설명시 | §5 클리닉 마스터 자동 갱신 | 「データが 増えるほど 体験が良くなる」 |

### 6.2 Mermaid 렌더링 방법

| 도구 | URL | 비고 |
|---|---|---|
| **mermaid.live** | https://mermaid.live/ | 코드 paste → 즉시 PNG/SVG |
| GitHub | repository README 에 ```mermaid 블록 | 자동 렌더 (이 파일 그대로) |
| Notion | /code → Mermaid | 페이지에 임베드 |

→ MTG 직전: mermaid.live 에서 각 § 의 다이어그램을 PNG 변환 → 슬라이드에 삽입 또는 Slack 공유.

---

## 7. v1.4 이후 백로그

- **MLOps 워크플로우** (AI v1 의 정확도 측정 → 자동 재학습 트리거)
- **다중 클리닉 비교 워크플로우** (사용자가 2-3 클리닉 比較 페이지)
- **異議申立 워크플로우** (PR 確定 → 작성자 항의 → 큐레이터 재심)
- **데이터 익명화 / 削除 リクエスト** (GDPR / 한국 개인정보보호법)
