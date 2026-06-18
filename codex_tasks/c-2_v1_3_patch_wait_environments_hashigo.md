# Codex Task C-2 v1.3 패치: wait_environments + hashigo_sessions 마이그레이션

> **상응 Phase**: P2-2 (Phase 2 — MVP Web 앱) 추가 마이그레이션
> **base task**: [c-2_supabase_schema.md](c-2_supabase_schema.md) v1.0 (8 테이블)
> **신규**: 2 테이블 추가 (wait_environments / hashigo_sessions) + reviews 확장
> **예상 소요**: 2-3 시간 (base 명세서 머지 후 진행)
> **이유**: Yi Natsumi CEO 2026-05-29 피드백 (待機場所の質 + 旅行者 はしご) 반영

---

## 1. Goal

base C-2 의 8 테이블 마이그레이션이 머지된 이후, **2 신규 테이블 추가 + `reviews` 확장** 의 추가 마이그레이션을 작성. framework v1.3 의 11 항목 + 訪問日時·はしご 분석축을 데이터 모델에 정합.

---

## 2. Scope

### 2.1 IN SCOPE
- 신규 테이블 2 개 마이그레이션 SQL:
  - `wait_environments` (待機場所の質 3 단계)
  - `hashigo_sessions` (旅行者 1 日 2-3 件 추적)
- `reviews` 테이블 ALTER:
  - `wait_environment_id` (FK, nullable)
  - `hashigo_session_id` (FK, nullable)
  - `visited_at` (timestamptz, nullable)
  - `items_jsonb` schema 갱신 (11 항목 + wait_environment 필드)
  - `filled_count` 범위: 0-10 → 0-11
- RLS 정책 추가 (신규 2 테이블 + reviews 갱신)
- 인덱스 (visited_at, hashigo_session_id, wait_environment_id)
- TypeScript 타입 재생성 (supabase gen types)
- seed 데이터 갱신 (clinics × wait_environments + sample hashigo_sessions)
- review FK 정합성 검증: `procedure_id`, `wait_environment_id`, `hashigo_session_id` 가 review 의 clinic / author 와 일치

### 2.2 OUT OF SCOPE
- `clinic_stats` 테이블 (사전 계산 통계) — 별도 태스크 (v1.4 백로그)
- AI 자동 추출 워크플로우 (Edge Function) — c-5 후보
- 기존 데이터 마이그레이션 (Phase 1 = 신규 데이터만, 既存 data 없음)

---

## 3. Acceptance Criteria

1. `supabase migration up` 으로 신규 마이그레이션 3 개 SQL 모두 실행 성공
2. `wait_environments` 에 7 개 seed 데이터 INSERT 가능 (clinics_jp.html 의 7 클리닉과 매칭)
3. `hashigo_sessions` 에 sample 3 건 INSERT 가능 (旅행자 2 件 / 3 件 패턴)
4. `reviews.items_jsonb` 가 11 항목 schema 와 정합 (validation 함수)
5. RLS 정책: 본인 hashigo_sessions 만 본인 조회, public read 차단
6. TypeScript 타입 자동 재생성 + 컴파일 통과
7. ERD 도식 ([erd_v1.md](../erd_v1.md)) 의 10 테이블 모두 DB 에 존재

---

## 4. 필수 참고 문서

- [c-2_supabase_schema.md](c-2_supabase_schema.md) (base) — 8 테이블 마이그레이션
- [erd_v1.md](../erd_v1.md) — v1.3 ERD Mermaid + 신규 2 테이블 상세
- [framework_v1.md](../framework_v1.md) v1.3 — 11 항목 + 待機場所 정의
- [prompts/p1-2_ten_items_extractor_v1.md](../prompts/p1-2_ten_items_extractor_v1.md) v2 — items_jsonb schema

---

## 5. 신규 테이블 상세 명세

### 5.1 `wait_environments` (NEW)

**目的**: クリニック별 待機 environment 분류. 1 クリニック 多 環境 (복수 待機 에리어).

```sql
CREATE TABLE wait_environments (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  clinic_id uuid NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
  quality_level text NOT NULL CHECK (quality_level IN ('L1', 'L2', 'L3', 'unknown')),
  description text NOT NULL,
  photo_url text,
  pii_masked boolean DEFAULT false,
  created_at timestamptz DEFAULT now()
);

CREATE INDEX idx_wait_environments_clinic ON wait_environments(clinic_id);
CREATE INDEX idx_wait_environments_level ON wait_environments(quality_level);

-- pain_score 함수 (정렬용)
CREATE FUNCTION wait_env_pain_score(level text) RETURNS int AS $$
  SELECT CASE level
    WHEN 'L1' THEN 1
    WHEN 'L2' THEN 2
    WHEN 'L3' THEN 3
    ELSE 2
  END;
$$ LANGUAGE SQL IMMUTABLE;
```

**RLS**:
- SELECT public: 모두 OK (담당자 의견: 「写真は 마스킹된 형태」 의 경우 노출 OK)
- INSERT / UPDATE: 관리자 or 큐레이터만
- DELETE: 관리자만

### 5.2 `hashigo_sessions` (NEW)

**目的**: 旅행자의 1 日 2-3 件 はしご 패턴 캡쳐.

```sql
CREATE TABLE hashigo_sessions (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  author_id uuid NOT NULL REFERENCES authors(id) ON DELETE CASCADE,
  session_date date NOT NULL,
  planned_clinic_count int CHECK (planned_clinic_count BETWEEN 2 AND 5),
  actual_clinic_count int,
  total_delay_minutes int DEFAULT 0,
  clinic_visits jsonb NOT NULL DEFAULT '[]'::jsonb,
  outcome text CHECK (outcome IN ('ok', 'partial_cancel', 'full_cancel')),
  comment text,
  created_at timestamptz DEFAULT now(),
  updated_at timestamptz DEFAULT now()
);

-- clinic_visits jsonb schema:
-- [{ "visit_order": 1, "clinic_id": "uuid", "planned_at": "10:00", "actual_at": "10:15" }, ...]

CREATE INDEX idx_hashigo_sessions_author ON hashigo_sessions(author_id);
CREATE INDEX idx_hashigo_sessions_date ON hashigo_sessions(session_date);
```

**RLS**:
- SELECT: 본인 (author_id = current user) + 관리자만
- INSERT / UPDATE: 본인만
- DELETE: 본인 (24 시간 이내) + 관리자
- public READ 차단

**유효성 검증 트리거**:
- planned_clinic_count >= 2 (최소 2 件 はしご)
- clinic_visits 배열 길이 ≤ planned_clinic_count

### 5.3 `reviews` 테이블 확장

```sql
ALTER TABLE reviews
  ADD COLUMN wait_environment_id uuid REFERENCES wait_environments(id) ON DELETE SET NULL,
  ADD COLUMN hashigo_session_id uuid REFERENCES hashigo_sessions(id) ON DELETE SET NULL,
  ADD COLUMN visited_at timestamptz;

-- filled_count 범위 갱신
ALTER TABLE reviews
  DROP CONSTRAINT IF EXISTS reviews_filled_count_check,
  ADD CONSTRAINT reviews_filled_count_check CHECK (filled_count BETWEEN 0 AND 11);

CREATE INDEX idx_reviews_wait_env ON reviews(wait_environment_id);
CREATE INDEX idx_reviews_hashigo ON reviews(hashigo_session_id);
CREATE INDEX idx_reviews_visited_at ON reviews(visited_at);

-- INSERT / UPDATE 시 API 또는 trigger 에서 추가 검증:
-- 1. procedure_id 가 같은 clinic_id 소속인지
-- 2. wait_environment_id 가 같은 clinic_id 소속인지
-- 3. hashigo_session_id 가 같은 author_id 소속인지

-- items_jsonb schema 검증 함수 (11 항목)
CREATE FUNCTION reviews_items_jsonb_valid(items jsonb) RETURNS boolean AS $$
  SELECT (
    items ? 'procedure_name' AND
    items ? 'price' AND
    items ? 'pain' AND
    items ? 'consultation' AND
    items ? 'japanese_support' AND
    items ? 'atmosphere' AND
    items ? 'recovery' AND
    items ? 'revisit_intent' AND
    items ? 'caution' AND
    items ? 'wait_time' AND
    items ? 'wait_environment'  -- v1.3 신규
  );
$$ LANGUAGE SQL IMMUTABLE;

-- 옵션: schema validation check constraint (성능 영향 검토 후)
-- ALTER TABLE reviews ADD CONSTRAINT reviews_items_jsonb_check CHECK (reviews_items_jsonb_valid(items_jsonb));
```

---

## 6. 마이그레이션 파일 구성

```
supabase/migrations/
├── (base v1.0 migrations from c-2_supabase_schema.md)
├── 20260615000001_v1_3_wait_environments.sql       # § 5.1
├── 20260615000002_v1_3_hashigo_sessions.sql        # § 5.2
└── 20260615000003_v1_3_reviews_extension.sql       # § 5.3 + filled_count + items_jsonb 검증
```

---

## 7. Seed 데이터 갱신

```sql
-- wait_environments seed (clinics_jp.html 의 7 클리닉과 매칭)
INSERT INTO wait_environments (clinic_id, quality_level, description) VALUES
  ((SELECT id FROM clinics WHERE name_ja = '江南区・スキンクリニック'), 'L1', '個室・フラットベッド・充電可・静寂'),
  ((SELECT id FROM clinics WHERE name_ja = '清潭洞・美容皮膚科'), 'L1', '静寂な相談室・1 名ずつ呼び出し制'),
  ((SELECT id FROM clinics WHERE name_ja = '狎鴎亭・整形外科クリニック'), 'L2', '大部屋カウンセリング・カーテン区切り'),
  ((SELECT id FROM clinics WHERE name_ja = '弘大エリア・美容皮膚科'), 'L3', '50 名以上ロビー・仕切りなし・電車のような空間'),
  ((SELECT id FROM clinics WHERE name_ja = '明洞・観光客 向けクリニック'), 'L2', 'グループ大部屋・観光客多数で活気あり'),
  ((SELECT id FROM clinics WHERE name_ja = '江南区・大型工場系クリニック'), 'L3', '大型ロビー・雑音多・他人の声常に聞こえる'),
  ((SELECT id FROM clinics WHERE name_ja = '清潭洞・プライベート系クリニック'), 'L1', '完全個室・院長対応・プライベート完備');

-- hashigo_sessions sample (3 건)
-- prerequisite: auth.users 와 연결된 dev author fixture 1 건 이상 필요
WITH seed AS (
  SELECT
    (SELECT id FROM authors ORDER BY created_at LIMIT 1) AS author_id,
    (SELECT id FROM clinics WHERE name_ja = '江南区・スキンクリニック') AS clinic_1,
    (SELECT id FROM clinics WHERE name_ja = '清潭洞・美容皮膚科') AS clinic_2,
    (SELECT id FROM clinics WHERE name_ja = '明洞・観光客 向けクリニック') AS clinic_3
)
INSERT INTO hashigo_sessions
  (author_id, session_date, planned_clinic_count, actual_clinic_count, total_delay_minutes, clinic_visits, outcome)
SELECT author_id, '2026-06-20', 2, 2, 15,
  jsonb_build_array(
    jsonb_build_object('visit_order', 1, 'clinic_id', clinic_1, 'planned_at', '10:00', 'actual_at', '10:00'),
    jsonb_build_object('visit_order', 2, 'clinic_id', clinic_2, 'planned_at', '13:00', 'actual_at', '13:15')
  ), 'ok' FROM seed
UNION ALL
SELECT author_id, '2026-06-21', 3, 3, 45,
  jsonb_build_array(
    jsonb_build_object('visit_order', 1, 'clinic_id', clinic_1, 'planned_at', '10:00', 'actual_at', '10:10'),
    jsonb_build_object('visit_order', 2, 'clinic_id', clinic_2, 'planned_at', '13:00', 'actual_at', '13:20'),
    jsonb_build_object('visit_order', 3, 'clinic_id', clinic_3, 'planned_at', '17:00', 'actual_at', '17:45')
  ), 'ok' FROM seed
UNION ALL
SELECT author_id, '2026-06-22', 3, 2, 120,
  jsonb_build_array(
    jsonb_build_object('visit_order', 1, 'clinic_id', clinic_1, 'planned_at', '10:00', 'actual_at', '10:40'),
    jsonb_build_object('visit_order', 2, 'clinic_id', clinic_2, 'planned_at', '13:00', 'actual_at', '15:00')
  ), 'partial_cancel' FROM seed;
```

---

## 8. 활용 SQL 예 (Phase 3 대시보드용)

### 8.1 클리닉별 平均 苦痛総合 (待機場所 가중 待ち時間)

```sql
SELECT
  c.name_ja,
  COUNT(r.id) AS review_count,
  AVG((CASE r.items_jsonb->'wait_time'->'value'->>'band' WHEN 'under_30' THEN 15 WHEN '30_60' THEN 45 WHEN '60_120' THEN 90 WHEN 'over_120' THEN 150 END)) AS avg_wait_min,
  AVG((CASE r.items_jsonb->'wait_time'->'value'->>'band' WHEN 'under_30' THEN 15 WHEN '30_60' THEN 45 WHEN '60_120' THEN 90 WHEN 'over_120' THEN 150 END) * wait_env_pain_score(we.quality_level)) AS avg_suffering
FROM clinics c
JOIN reviews r ON r.clinic_id = c.id AND r.status = 'published'
LEFT JOIN wait_environments we ON we.id = r.wait_environment_id
GROUP BY c.id
ORDER BY avg_suffering ASC;
```

### 8.2 旅行者 はしご 統計 (旅行者 페르소나 인사이트)

```sql
SELECT
  hs.planned_clinic_count,
  hs.outcome,
  COUNT(*) AS session_count,
  AVG(hs.total_delay_minutes) AS avg_delay_min
FROM hashigo_sessions hs
JOIN authors a ON a.id = hs.author_id
WHERE a.residence_country = 'JP'
GROUP BY hs.planned_clinic_count, hs.outcome;
```

### 8.3 曜日 × 시간대 ヒートマップ 데이터

```sql
SELECT
  c.id AS clinic_id,
  c.name_ja,
  EXTRACT(DOW FROM r.visited_at) AS weekday,
  EXTRACT(HOUR FROM r.visited_at) AS hour,
  AVG((CASE r.items_jsonb->'wait_time'->'value'->>'band' WHEN 'under_30' THEN 15 WHEN '30_60' THEN 45 WHEN '60_120' THEN 90 WHEN 'over_120' THEN 150 END)) AS avg_wait
FROM reviews r
JOIN clinics c ON c.id = r.clinic_id
WHERE r.visited_at IS NOT NULL
  AND r.status = 'published'
GROUP BY c.id, weekday, hour
ORDER BY c.id, weekday, hour;
```

---

## 9. PR 체크리스트

- [ ] 3 마이그레이션 SQL 모두 로컬 + Supabase 프로젝트 적용 성공
- [ ] wait_environments 7 seed + hashigo_sessions 3 sample INSERT OK
- [ ] reviews.items_jsonb 검증 함수 동작 (11 항목 schema 확인)
- [ ] review FK 정합성 검증: 다른 clinic 의 wait_environment / procedure, 다른 author 의 hashigo_session 연결 차단
- [ ] filled_count CHECK 0-11 확장
- [ ] RLS: hashigo_sessions 미인증 SELECT 차단 + 본인 외 INSERT 차단
- [ ] TypeScript 타입 자동 재생성 + lib/supabase/types.ts 갱신
- [ ] 인덱스 (wait_env / hashigo / visited_at) 모두 생성 확인
- [ ] ERD 도식 ([erd_v1.md](../erd_v1.md)) 와 실 schema 일치
- [ ] § 8 의 3 가지 활용 SQL 모두 실행 OK
- [ ] 일본어/한국어 description 무손실 저장 (`SELECT description FROM wait_environments` 결과 mojibake 없음)

---

## 10. 머지 정책

- 브랜치명: `feat/c-2-v1-3-wait-env-hashigo`
- base C-2 머지 후 진행 (의존)
- Claude (사람) PR 리뷰 필수
- 머지 후 tag `v0.2.1-schema-v1-3`
- 머지 후 사람 측 작업:
  - Supabase 프로덕션 마이그레이션 적용
  - 7 clinics × wait_environments seed 적용

---

## 11. v1.3 → v1.4 백로그

- `clinic_stats` 테이블 (사전 계산 + 1 일 1 회 cron 갱신) — Phase 3 dashboard 빠른 로딩
- `wait_environments` 에 추가 axis (소음·청결·프라이버시 3 차원) — v2
- `hashigo_sessions` 의 「実時間 추적」 ライブ 모드 (방문 중인 클리닉 실시간 지연 알림) — Phase 4
- 시간 패턴 ML 모델 학습용 view (`v_review_with_time_features`)
