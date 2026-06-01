# Codex Task C-2: Supabase 스키마 + 마이그레이션 + RLS

> **상응 Phase**: P2-2 (Phase 2)
> **선행 의존성**: C-1 (Next.js boilerplate) — Supabase 클라이언트 셋업 전제
> **후행 의존성**: 모든 Phase 2 데이터 작업, P2-3 ~ P2-9
> **예상 소요**: 6-8 시간

---

## 1. Goal

Supabase Postgres 에 본 플랫폼의 핵심 도메인 모델을 마이그레이션 SQL 로 작성하고, **RLS (Row Level Security)** 정책으로 권한 분리. Supabase CLI 기반 마이그레이션 파일 + seed 데이터까지.

---

## 2. Scope

### 2.1 IN SCOPE — 8 개 테이블 + RLS

| 테이블 | 역할 |
|---|---|
| `clinics` | 한국 美容 클리닉 마스터 |
| `procedures` | 클리닉별 시술 종류 + 가격대 |
| `authors` | 리뷰 작성자 (OAuth + 휴대전화 인증 정보) |
| `reviews` | 본음 리뷰 + AI 판정 결과 (grade, signals, items_filled) |
| `receipts` | 거래 증명 (영수증/예약메일/SNS 스크린샷) |
| `curators` | 큐레이터 N=2 ~ N=3 (라벨링 권한자) |
| `labeling_records` | 큐레이터/AI 라벨링 결과 (일치율 측정 소스) |
| `audit_logs` | 데이터 변경 이력 (분쟁 해결용) |

### 2.2 OUT OF SCOPE
- Edge Functions / Triggers (간단한 updated_at trigger 만 OK, 복잡 로직은 X)
- 실시간 구독 설정 (Realtime은 다른 태스크)
- 백업 정책 / 인덱싱 최적화 (Phase 3 본격 운영시)
- Supabase Storage 버킷 셋업 (별도 태스크 — 영수증 이미지 저장)

---

## 3. Acceptance Criteria

1. `supabase migration up` 으로 모든 테이블 생성 성공
2. 각 테이블에 적절한 RLS 정책 (§5) 적용 + 미인증 사용자가 접근 차단 검증
3. seed 데이터 (clinics 5 건, procedures 20 건, curators 2 건) 삽입 가능
4. TypeScript 타입 자동 생성 (`supabase gen types typescript`) 후 lib 에서 import 가능
5. ERD 다이어그램 (Markdown table 또는 Mermaid) 작성
6. 모든 텍스트 컬럼 UTF-8 (`TEXT` / `VARCHAR`) — 일본어/한국어 무손실 저장 검증
7. `reviews.items_jsonb` 와 `reviews.signals_jsonb` 가 framework v1.3 의 P1-1/P1-2 출력 포맷과 정확히 일치

---

## 4. 필수 참고 문서

- [framework_v1.md](../framework_v1.md) v1.3 — 본음 5단계 + 11항목 + 시그널 ID
- [prompts/p1-1_truth_classifier_v1.md](../prompts/p1-1_truth_classifier_v1.md) — 진위 판별 출력 JSON 스키마
- [prompts/p1-2_ten_items_extractor_v1.md](../prompts/p1-2_ten_items_extractor_v1.md) — 11 항목 추출 JSON 스키마
- [prompts/p1-3_labeling_guide.md](../prompts/p1-3_labeling_guide.md) — 큐레이터 라벨링 기록 포맷

---

## 5. 스키마 명세

### 5.1 `clinics`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK, default gen_random_uuid() | |
| name_ja | text | NOT NULL | 일본어 이름 |
| name_ko | text | NOT NULL | 한국어 이름 |
| address | text | | |
| neighborhood | text | | "강남" / "압구정" 등 |
| japanese_support_level | text | CHECK IN ('none','interpreter','japanese_staff','japanese_doctor') | |
| website_url | text | | |
| official_sns | jsonb | | { "instagram": "...", "x": "..." } |
| created_at | timestamptz | default now() | |
| updated_at | timestamptz | default now() | |

### 5.2 `procedures`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK | |
| clinic_id | uuid | FK → clinics.id, ON DELETE CASCADE | |
| procedure_type | text | CHECK IN (...enum P1-2 §1...) | botox/filler/ulthera/... |
| name_localized | text | NOT NULL | "울세라 300샷" |
| price_range_krw | int4range | | KRW 기준 |
| same_day_completion | boolean | default false | 1일 완결 시술 (旅行 적합) |
| created_at | timestamptz | default now() | |

### 5.3 `authors`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK | |
| auth_user_id | uuid | UNIQUE, FK → auth.users.id | Supabase Auth 연동 |
| display_name | text | | 익명 표시명 |
| residence_country | text | CHECK IN ('JP','KR','other') | |
| phone_verified | boolean | default false | |
| oauth_provider | text | | 'google','apple','line' |
| author_credibility_score | numeric | default 0.0 | 누적 본음 비율 (framework §5.3) |
| receipt_submission_count | int | default 0 | 영수증 제출 누적 (가점) |
| created_at | timestamptz | default now() | |

### 5.4 `reviews`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK | |
| clinic_id | uuid | FK → clinics.id | |
| procedure_id | uuid | FK → procedures.id | nullable (시술 마스터 없는 경우) |
| author_id | uuid | FK → authors.id | |
| language | text | CHECK IN ('ja','ko') | |
| text | text | NOT NULL, CHECK length >= 100 | 3행 룰 (framework §3.1) |
| grade | int | CHECK 1<=grade<=5 | AI v1 판정 |
| grade_label | text | CHECK IN (5라벨) | |
| items_jsonb | jsonb | NOT NULL | P1-2 출력 |
| signals_jsonb | jsonb | NOT NULL | P1-1 signals_applied + evidence |
| filled_count | int | CHECK 0<=count<=11 | v1.3 patch 적용 후 |
| confidence | numeric | CHECK 0<=c<=1 | |
| needs_curator_review | boolean | default false | |
| curator_finalized_grade | int | nullable | 큐레이터 최종 (AI 보다 우선) |
| status | text | CHECK IN ('pending','published','rejected','flagged') | 운영 상태 |
| posted_at | timestamptz | default now() | |
| updated_at | timestamptz | default now() | |

### 5.5 `receipts`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK | |
| review_id | uuid | FK → reviews.id, ON DELETE CASCADE | |
| proof_type | text | CHECK IN ('receipt','reservation_email','sns_screenshot') | |
| storage_path | text | NOT NULL | Supabase Storage 경로 |
| ocr_extracted_jsonb | jsonb | | { clinic_name, procedure, amount } |
| verification_status | text | CHECK IN ('pending','verified','rejected') | |
| pii_masked | boolean | default false | 개인정보 마스킹 완료 여부 |
| created_at | timestamptz | default now() | |

### 5.6 `curators`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK | |
| auth_user_id | uuid | UNIQUE, FK → auth.users.id | |
| name | text | NOT NULL | |
| email | text | UNIQUE | |
| agreement_signed_at | timestamptz | | 행동 강령 서명일 |
| calibration_passed | boolean | default false | 캘리브레이션 N=15 80% 통과 |
| is_active | boolean | default true | |
| created_at | timestamptz | default now() | |

### 5.7 `labeling_records`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | uuid | PK | |
| review_id | uuid | FK → reviews.id | |
| labeler_type | text | CHECK IN ('curator','ai') | |
| labeler_id | uuid | curators.id 또는 NULL (ai) | |
| ai_model_version | text | | 'p1-1-v1' 등 |
| grade | int | CHECK 1<=grade<=5 | |
| signals_jsonb | jsonb | NOT NULL | |
| filled_count | int | | |
| comment | text | | |
| created_at | timestamptz | default now() | |
| UNIQUE | (review_id, labeler_type, labeler_id) | | 동일 라벨러 1회만 |

### 5.8 `audit_logs`
| 컬럼 | 타입 | 제약 | 비고 |
|---|---|---|---|
| id | bigserial | PK | |
| table_name | text | NOT NULL | |
| row_id | uuid | NOT NULL | |
| action | text | CHECK IN ('insert','update','delete','grade_change','status_change') | |
| actor_id | uuid | | auth.users.id |
| payload_jsonb | jsonb | | 변경 전후 |
| created_at | timestamptz | default now() | |

---

## 6. RLS 정책 명세

### 6.1 `reviews`
- **SELECT (public)**: `status = 'published' AND grade >= 3` — 누구나 중립 이상 조회
- **SELECT (authenticated)**: 위 + 본인이 작성한 모든 리뷰 (status 무관)
- **INSERT (authenticated)**: `author_id = (current authenticated author.id)`
- **UPDATE (authenticated)**: 본인 + 24시간 이내 + status='pending'
- **UPDATE (curator)**: `curator_finalized_grade` 만 수정 가능
- **DELETE (admin only)**

### 6.2 `receipts`
- **SELECT**: 본인 (review.author_id) + 큐레이터 + 관리자만
- **INSERT (authenticated)**: 본인 review 에만
- **UPDATE (admin/curator only)**: verification_status 변경
- **DELETE (admin only)**

### 6.3 `authors`
- **SELECT**: 본인 + 관리자
- **UPDATE**: 본인만 (auth_user_id 매칭)
- **public**: display_name, author_credibility_score 만 조회 가능 (view 또는 컬럼별 RLS)

### 6.4 `curators` `labeling_records`
- **SELECT (curator)**: 본인 + 동료 큐레이터 (블라인드 라벨링 종료 후에만)
- **INSERT (curator)**: 본인 라벨만
- **public READ 차단**

### 6.5 `clinics` `procedures`
- **SELECT (public)**: 모두 OK
- **INSERT/UPDATE/DELETE**: 관리자만

### 6.6 `audit_logs`
- **INSERT (system)**: 트리거로 자동
- **SELECT (admin only)**

---

## 7. Deliverables

```
supabase/
├── migrations/
│   ├── 20260601000001_initial_schema.sql      # §5 모든 테이블 + 인덱스
│   ├── 20260601000002_rls_policies.sql        # §6 RLS 정책
│   ├── 20260601000003_audit_trigger.sql       # audit_logs INSERT 트리거
│   └── 20260601000004_seed_dev.sql            # dev seed (clinics 5, procedures 20, curators 2)
├── types/
│   └── database.types.ts                       # supabase gen types 출력
└── erd.md                                      # Mermaid ERD 다이어그램
```

---

## 8. PR 체크리스트

- [ ] `supabase migration up` 성공 (로컬 + Supabase 프로젝트)
- [ ] 8 개 테이블 + 인덱스 + RLS 모두 적용
- [ ] seed 데이터 일본어/한국어 무손실 저장 (`SELECT name_ja, name_ko FROM clinics LIMIT 5;` 결과 mojibake 없음)
- [ ] TypeScript 타입 생성 + `lib/supabase/types.ts` 에 import 가능
- [ ] ERD Mermaid 다이어그램 작성
- [ ] `reviews.items_jsonb` 가 P1-2 출력 JSON 과 정확히 1:1 매핑 (Codex가 자체 비교)
- [ ] `reviews.signals_jsonb` 가 P1-1 의 signals_applied + evidence 와 1:1 매핑
- [ ] RLS 미인증 차단 검증 (curl + anon key 로 SELECT 시도 → 403/empty)

---

## 9. 머지 정책

- 브랜치명: `feat/c-2-supabase-schema`
- C-1 머지 후 진행
- Claude (human) PR 리뷰 필수
- 머지 후 tag `v0.2.0-schema`
- 머지 후 Supabase 프로덕션 프로젝트에 마이그레이션 적용 (manual step)

---

## 10. v1 이후 백로그

- Edge Functions (정확도 측정 batch job, 작성자 신뢰도 누적 계산)
- pgvector 확장 + embedding 컬럼 (S4-5 句法 다양성 자동 계산)
- 풀텍스트 검색 인덱스 (review.text)
- 파티셔닝 (reviews 누적 1M 건 도달시)
