# データモデル ERD v1.4 (Mermaid)

> **버전**: v1.4 (2026-06-11) — 待ち時間 band enum·トータル所要時間 비수집 반영(中澤さん 피드백) / v1.3(2026-05-29) Yi Natsumi CEO 피드백 기반
> **테이블 수**: 10 (기존 8 + 신규 2: `wait_environments` / `hashigo_sessions`)
> **用途**: 認識合わせ MTG 자료 + Codex C-2 [supabase_schema](codex_tasks/c-2_supabase_schema.md) 갱신 기준
> **표기**: Mermaid `erDiagram` (GitHub / GitLab / VSCode Mermaid 플러그인 / mermaid.live 에서 렌더)

---

## 1. 전체 ERD

```mermaid
erDiagram
    CLINICS ||--o{ PROCEDURES : "提供する"
    CLINICS ||--o{ REVIEWS : "受ける"
    CLINICS ||--o{ WAIT_ENVIRONMENTS : "持つ (場所別質)"
    PROCEDURES ||--o{ REVIEWS : "対象"
    AUTHORS ||--o{ REVIEWS : "書く"
    AUTHORS ||--o{ HASHIGO_SESSIONS : "計画する"
    HASHIGO_SESSIONS ||--o{ REVIEWS : "含む (同日訪問)"
    REVIEWS ||--o| RECEIPTS : "may have"
    REVIEWS ||--o{ LABELING_RECORDS : "判定される"
    CURATORS ||--o{ LABELING_RECORDS : "作成する"
    REVIEWS }o--o| WAIT_ENVIRONMENTS : "体験場所"

    CLINICS {
        uuid id PK
        text name_ja
        text name_ko
        text address
        text neighborhood "江南/清潭洞/弘大/明洞/etc"
        text japanese_support_level "none|interpreter|staff|doctor"
        text website_url
        jsonb official_sns "instagram/x"
        timestamptz created_at
        timestamptz updated_at
    }

    PROCEDURES {
        uuid id PK
        uuid clinic_id FK
        text procedure_type "botox|ulthera|filler|skin_booster|etc"
        text name_localized
        int4range price_range_krw
        bool same_day_completion "旅行者向き"
        timestamptz created_at
    }

    AUTHORS {
        uuid id PK
        uuid auth_user_id FK "→ auth.users.id"
        text display_name
        text residence_country "JP|KR|other"
        bool phone_verified
        text oauth_provider "google|apple|line"
        numeric author_credibility_score "本人率累積"
        int receipt_submission_count "領収書提出累計→加点"
        timestamptz created_at
    }

    REVIEWS {
        uuid id PK
        uuid clinic_id FK
        uuid procedure_id FK
        uuid author_id FK
        uuid wait_environment_id FK "v1.3 NEW"
        uuid hashigo_session_id FK "v1.3 NEW, nullable"
        text language "ja|ko"
        text text "≥ 100字 (3行ルール)"
        timestamptz visited_at "v1.3 NEW: 曜日/時間/季節 分析軸"
        int grade "1-5"
        text grade_label
        jsonb items_jsonb "11項目 (v1.4). 待ち時間=受付〜施術開始(区間enum: under_30/30_60/60_120/over_120, 任意)・トータル所要時間は非収集(1日プランナ派生)"
        jsonb signals_jsonb "P1-1出力"
        int filled_count "0-11 (v1.3)"
        numeric confidence "0-1"
        bool needs_curator_review
        int curator_finalized_grade "nullable"
        text status "pending|published|rejected|flagged"
        timestamptz posted_at
        timestamptz updated_at
    }

    WAIT_ENVIRONMENTS {
        uuid id PK
        uuid clinic_id FK
        text quality_level "L1|L2|L3 (v1.3 NEW)"
        text description "個室/カーテン/ロビー etc"
        text photo_url "nullable"
        timestamptz created_at
    }

    HASHIGO_SESSIONS {
        uuid id PK
        uuid author_id FK
        date session_date "1日単位"
        int planned_clinic_count "2-3が典型"
        int actual_clinic_count
        int total_delay_minutes "累積遅延"
        jsonb clinic_visits "[ visit_order, planned_at, actual_at, clinic_id ]"
        text outcome "ok|partial_cancel|full_cancel"
        text comment
        timestamptz created_at
    }

    RECEIPTS {
        uuid id PK
        uuid review_id FK
        text proof_type "receipt|reservation_email|sns_screenshot"
        text storage_path
        jsonb ocr_extracted_jsonb "clinic/procedure/amount"
        text verification_status "pending|verified|rejected"
        bool pii_masked
        timestamptz created_at
    }

    CURATORS {
        uuid id PK
        uuid auth_user_id FK
        text name
        text email
        timestamptz agreement_signed_at
        bool calibration_passed "N=15 80%通過"
        bool is_active
        timestamptz created_at
    }

    LABELING_RECORDS {
        uuid id PK
        uuid review_id FK
        text labeler_type "curator|ai"
        uuid labeler_id "curators.id or null"
        text ai_model_version
        int grade "1-5"
        jsonb signals_jsonb
        int filled_count "0-11 (v1.3)"
        text comment
        timestamptz created_at
    }

    AUDIT_LOGS {
        int8 id PK
        text table_name
        uuid row_id
        text action
        uuid actor_id
        jsonb payload_jsonb
        timestamptz created_at
    }
```

---

## 2. v1.3 신규 추가 테이블 상세

### 2.1 `wait_environments` — 待機場所の質

**目的**: 「同じ 1 時間でも 待つ場所により 苦痛度が違う」 を 정량 측정. クリニック内に 1〜複数の待機エリアがあり、エリアごとに質が異なる場合に対応.

| 컬럼 | 타입 | 설명 |
|---|---|---|
| `id` | uuid PK | |
| `clinic_id` | uuid FK | 1 クリニック : 多 待機場所 |
| `quality_level` | text | **L1** (個室·フラット·充電可·静寂) / **L2** (大部屋·カーテン区切り·他人の声) / **L3** (ロビー·仕切りなし·雑音多) |
| `description` | text | 자유 설명 (예: 「2F カウンセリングルーム前」) |
| `photo_url` | text nullable | 큐레이터 또는 작성자 업로드 (PII 마스킹 후) |
| `created_at` | timestamptz | |

**활용 예**:
```sql
-- 클리닉별 평균 待機場所質
SELECT
  c.name_ja,
  AVG(CASE we.quality_level WHEN 'L1' THEN 1 WHEN 'L2' THEN 2 ELSE 3 END) AS avg_pain_level
FROM clinics c
JOIN wait_environments we ON we.clinic_id = c.id
GROUP BY c.id;
```

### 2.2 `hashigo_sessions` — 旅行者 はしご セッション

**目的**: 旅行者の 1 日 2-3 件 はしご 패턴을 캡쳐. 累積待ち時間 + 遅延 リスク 측정.

| 컬럼 | 타입 | 설명 |
|---|---|---|
| `id` | uuid PK | |
| `author_id` | uuid FK | 旅行者 (residence_country = JP, 旅行 visit) |
| `session_date` | date | 1 日 단위 (タイムゾーン KST) |
| `planned_clinic_count` | int | 2-3 件が典型 |
| `actual_clinic_count` | int | 실제 방문 (キャンセル 발생 시 < planned) |
| `total_delay_minutes` | int | 누적 지연 (분) |
| `clinic_visits` | jsonb | 배열: `[{ visit_order, planned_at, actual_at, clinic_id }, ...]` |
| `outcome` | text | `ok` / `partial_cancel` / `full_cancel` |
| `comment` | text | 작성자 자유 메모 |
| `created_at` | timestamptz | |

**활용 예**:
```sql
-- ハシゴ 시 가장 자주 함께 방문되는 クリニック ペア (動線 분석)
SELECT
  c1.name_ja AS clinic_1,
  c2.name_ja AS clinic_2,
  COUNT(*) AS pair_count
FROM hashigo_sessions hs,
     LATERAL jsonb_array_elements(hs.clinic_visits) AS v1,
     LATERAL jsonb_array_elements(hs.clinic_visits) AS v2
JOIN clinics c1 ON c1.id = (v1 ->> 'clinic_id')::uuid
JOIN clinics c2 ON c2.id = (v2 ->> 'clinic_id')::uuid
WHERE (v1 ->> 'visit_order')::int = 1
  AND (v2 ->> 'visit_order')::int = 2
GROUP BY c1.id, c2.id
ORDER BY pair_count DESC
LIMIT 10;
```

---

## 3. v1.2 → v1.3 변경 요약

### 3.1 신규 테이블 2 개

| 신규 | 영향 |
|---|---|
| `wait_environments` | 待機場所質 3 단계 분류 |
| `hashigo_sessions` | 旅行者 はしご 패턴 추적 |

### 3.2 `reviews` 테이블 확장

| 신규 컬럼 | 타입 | 용도 |
|---|---|---|
| `wait_environment_id` | uuid FK nullable | 작성자가 체험한 待機場所 (clinic 의 다 환경 중 어느 것인지) |
| `hashigo_session_id` | uuid FK nullable | 旅行者가 같은 날 다른 클리닉 방문 시 그룹화 |
| `visited_at` | timestamptz | v1.3: 曜日·時間帯·季節 분석축 (이전엔 `posted_at` 만) |

`items_jsonb` 의 schema: 10 → 11 항목 (待機場所質 추가).
> **v1.4**: 待ち時間은 **区間 enum**(任意: `under_30`/`30_60`/`60_120`/`over_120`)으로 저장 — 苦痛総合 산출 시 **구간 중앙값(15/45/90/150분) 매핑**. **トータル所要時間은 reviews 미저장**(1日プランナ가 待ち時間+施術추정+이동으로 파생 산출).
`filled_count` 의 range: 0-10 → 0-11.

### 3.3 영향 받는 다른 명세서

- `codex_tasks/c-2_supabase_schema.md` → 마이그레이션 추가 (`20260601000005_v1_3_wait_environments.sql` 등)
- `prompts/p1-2_ten_items_extractor_v1.md` → v2 (11 항목 + 待機場所質 추출 룰)
- `prompts/calibration_set_n10.json` → 10 건에 `wait_environment` 정답 라벨 추가 + visited_at 메타 추가

---

## 4. 認識合わせ MTG 활용 가이드

### 4.1 미팅 자료 구성 (제안)

이 ERD 를 MTG 의 「Phase 1 中盤の設計説明」 슬라이드에 다음 순서로 사용:

1. **「11 項目になりました」** — 슬라이드: 1.2 → 1.3 변경 (待機場所質 추가) 강조
2. **이 ERD 도식화** — Mermaid 렌더 화면을 띄움 (mermaid.live 또는 GitHub README)
3. **「待機場所質」 의 SQL 활용 예** — § 2.1 의 「클리닉별 평균 苦痛 레벨」 쿼리
4. **「ハシゴ 패턴」 의 1 日プランナー UX 예상도** — 후속 別 デモ HTML 에서

### 4.2 담당자에게 보여줄 핵심 메시지

> **「Yi Natsumi さんのご指摘 を そのまま データモデルに反映 しました」**
>
> - 「待機場所の質」 → 新しい テーブル wait_environments
> - 「訪問日時·曜日 比較」 → reviews.visited_at + ヒートマップ 集計
> - 「旅行者 のはしご習慣」 → 新しい テーブル hashigo_sessions + 累積遅延 予測
>
> いずれも 「動くもの (Phase 2 後半)」 を見据えた設計です。

### 4.3 Mermaid 렌더링 방법

| 도구 | URL | 비고 |
|---|---|---|
| **mermaid.live** | https://mermaid.live/ | 위 코드 paste → 즉시 시각화 + PNG/SVG 출력 |
| GitHub | repository README 에 ```mermaid 블록 | 자동 렌더 |
| VSCode | Markdown Preview Mermaid Support 확장 | 로컬에서 보기 |
| Notion | /code → Mermaid 선택 | 페이지에 임베드 |

→ MTG 직전: mermaid.live 에서 PNG 다운로드 → Slack 첨부 or 슬라이드에 삽입.

---

## 5. v1.4 이후 백로그

- **AI Insights 테이블** (별도): 클리닉·시술별 통계 사전 계산 (대시보드 빠른 로딩)
- **세션 메타데이터 풍부화**: hashigo_sessions 에 「移動手段」 (도보 / 지하철 / 택시) + 「予算」
- **「待機場所 v2 」**: L1-L3 + 추가 axis (「소음」 / 「청결」 / 「프라이버시」) 3 차원화
- **시간 패턴 ML 모델**: 曜日 × 時間 × 季節 → 待ち時間 회귀 모델 학습용 view
