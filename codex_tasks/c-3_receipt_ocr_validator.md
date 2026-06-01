# Codex Task C-3: 영수증/예약메일/SNS 스크린샷 OCR 검증

> **상응 Phase**: P2-6 (Phase 2 — 거래 증명 인증)
> **선행 의존성**: C-1 (boilerplate) + C-2 (스키마)
> **후행 의존성**: P2-7 (대체 인증 UI), P2-8 (리뷰 작성 UI)
> **예상 소요**: 6-8 시간

---

## 1. Goal

리뷰 작성자가 업로드한 거래 증명 이미지 3 종 (영수증 / 예약확인 메일 캡처 / 병원 SNS 메시지 스크린샷) 을 저장하고, Tier 3 에서는 큐레이터가 수동 검증한다. 예산 승인 후에는 **(a) 병원명 (b) 시술명 또는 시술 카테고리 (c) 금액 (영수증만 필수)** 를 OCR 추출하여 리뷰 본문 + clinic master 와 **일치 검증** 후 `receipts.verification_status` 를 자동 설정한다.

framework v1.3 §2 의 ⭐⭐⭐⭐⭐ 검증本音 S5-2 시그널 검증 게이트.

---

## 2. Scope

### 2.1 IN SCOPE
- 이미지 업로드 → Supabase Storage 저장 (PII 자동 마스킹 후 변환본 저장)
- Tier 3 MVP: 업로드 + 큐레이터 수동 확인. 유료 OCR API 연동은 예산 승인 후 별도 단계에서 활성화
- 추출 결과 + clinic master / review 본문과 일치 검증
- PII 자동 검출 + 마스킹 (이름·연락처·주민번호 패턴)
- 영수증 / 예약메일 / SNS 메시지 3 패턴 분기 처리
- 영수증 제출자 가점 (`authors.author_credibility_score` + N, `authors.receipt_submission_count` + 1)

### 2.2 OUT OF SCOPE
- 사진 위변조 탐지 (v2 백로그)
- EXIF 분석 (v2)
- 다른 시술 부위 사진 검증 (v2)
- 사용자가 OCR 결과를 수동 수정하는 UI — 별도 태스크 (P2-7)

---

## 3. Acceptance Criteria

1. POST `/api/receipts/upload` 가 multipart/form-data 로 image + review_id + proof_type 수신
2. 이미지가 Supabase Storage `receipts/<review_id>/<uuid>.<ext>` 경로에 저장
3. Tier 3: `verification_status='pending'` 으로 저장 후 큐레이터 확인. 자동 OCR 활성화 시 `receipts.ocr_extracted_jsonb` 에 `{clinic_name, procedure, amount, currency}` 저장
4. 일치 검증 결과 `receipts.verification_status` 를 `'verified'` / `'rejected'` / `'pending'` (사람 확인 큐) 로 설정
5. PII 마스킹 처리 후 원본 삭제 + 마스킹본 보존 (`receipts.pii_masked = true`)
6. 영수증 (a) 의 경우 검증 통과시 `authors.author_credibility_score += 0.05` + `receipt_submission_count += 1`
7. Tier 3 에서는 일본어/한국어 증빙을 큐레이터가 수동 확인 가능
8. 자동 OCR 활성화 시 별도 통합 테스트: 샘플 영수증 5 장 (JP 클리닉 3 + KR 클리닉 2) 으로 추출 정확도 ≥ 80%

---

## 4. 필수 참고 문서

- [framework_v1.md](../framework_v1.md) v1.1 §2 — ⭐⭐⭐⭐⭐ S5-2 거래 증명 정의 + 영수증 가점 룰
- [設計案_v1.2_確定差分_JP.md](../設計案_v1.2_確定差分_JP.md) §3 — 영수증 대체 인증 3 패턴 + 가점 룰
- [codex_tasks/c-2_supabase_schema.md](./c-2_supabase_schema.md) §5.5 — receipts 테이블

---

## 5. 기술 선택지 (Codex 가 검토 + 결정)

### 5.1 OCR 엔진 후보

| 후보 | 장점 | 단점 |
|---|---|---|
| **AWS Textract** | AWS 생태계 + Bedrock 함께 사용 (인증 단일) | 일본어·한국어 미지원, 비용 발생 |
| **Google Cloud Vision** | 정확도 높음 / 한일 OCR 베스트 | 별도 GCP 인증 필요 |
| Tesseract (로컬) | 비용 0 / 한일 언어팩 사용 가능 | 정확도 검증 필요 |

**Tier 3 기본 권장**: 원본 업로드 + 큐레이터 수동 확인. 자동 OCR 은 deferred. 비용 승인 후 한일 OCR 정확도 검증을 거쳐 provider 를 선택.

### 5.2 PII 마스킹

| 후보 | 비고 |
|---|---|
| AWS Comprehend (PII detection) | 비용 발생, Tier 3 에서 사용 안 함 |
| 정규식 (이름·전화·주민번호) | 간단하지만 한일 양쪽 패턴 필요 |

Tier 3 권장: 정규식 + 큐레이터 확인. 유료 PII API 는 deferred.

### 5.3 이미지 변환

- 마스킹: PII 검출 영역에 사각형 블랙 박스 적용 (Sharp 또는 ImageMagick)
- 출력 포맷: WebP (저장 비용 ↓)
- 해상도: 원본 long-edge max 2000px (그 이상 다운스케일)

---

## 6. Deliverables

```
lib/ocr/
├── extract_receipt.ts             # OCR 호출 + 결과 파싱
├── verify_match.ts                # OCR 결과 vs clinic/review 일치 검증
├── pii_mask.ts                    # PII 검출 + 마스킹
└── types.ts                        # OcrResult, VerificationResult

app/api/receipts/
├── upload/
│   └── route.ts                   # POST 핸들러
└── verify/
    └── route.ts                   # 큐레이터용 수동 재검증 (옵션)

scripts/
└── ocr_test_samples.ts            # 5 장 샘플 검증 스크립트 (PR 통과 기준)

tests/
└── ocr/
    ├── extract_receipt.test.ts
    ├── verify_match.test.ts
    └── samples/                    # 테스트용 (PII 마스킹 완료된 더미 이미지)
        ├── jp_clinic_1.png
        ├── jp_clinic_2.png
        ├── jp_clinic_3.png
        ├── kr_clinic_1.png
        └── kr_clinic_2.png
```

---

## 7. API 명세

### 7.1 POST `/api/receipts/upload`

**Request** (multipart/form-data):
- `image`: 파일 (jpg/png/heic/webp, max 10MB)
- `review_id`: uuid
- `proof_type`: "receipt" | "reservation_email" | "sns_screenshot"

**Response** (200):
```json
{
  "receipt_id": "uuid",
  "verification_status": "verified" | "pending" | "rejected",
  "ocr_extracted": {
    "clinic_name": "string",
    "procedure": "string",
    "amount": 150000,
    "currency": "KRW"
  },
  "mismatches": [
    { "field": "amount", "ocr_value": "...", "review_value": "...", "severity": "high|medium|low" }
  ]
}
```

**Errors**:
- 400: invalid file type / missing fields
- 403: not authorized (review.author_id mismatch)
- 413: file too large
- 422: OCR failed (이미지 품질 낮음 → 사람 확인 큐로 'pending')
- 500: OCR API failure

---

## 8. 일치 검증 룰

### 8.1 proof_type = "receipt"
- (a) clinic_name 일치 (clinic_master 와 fuzzy match ≥ 0.85)
- (b) procedure 일치 (review.procedure_id 의 name_localized 와 매칭 또는 카테고리 동일)
- (c) amount 일치 (review 본문의 추출 가격 ± 10% 이내)

3 개 모두 통과 → `verified` + 가점 발생
2 개 통과 → `pending` (큐레이터 확인 큐)
1 개 이하 → `rejected`

### 8.2 proof_type = "reservation_email"
- (a) clinic_name 일치 (필수)
- (b) procedure 카테고리 일치 (필수)
- (c) 예약 날짜 + 시간 (메일 본문에 명시) — 리뷰 posted_at 이전이어야 함

3 개 모두 통과 → `verified`
일부 → `pending`

### 8.3 proof_type = "sns_screenshot"
- (a) clinic_name 일치 (병원 공식 SNS 계정 식별 가능)
- (b) 메시지 내용에 시술 또는 예약 관련 키워드
- (c) 메시지 작성 시점이 리뷰 posted_at 이전

수동 큐레이터 확인이 기본 (`pending` 으로 시작, 큐레이터가 verified/rejected 최종 결정)

---

## 9. PR 체크리스트

- [ ] Tier 3: 일본어/한국어 증빙 수동 확인 플로우 검증
- [ ] 자동 OCR 활성화 시에만 5 장 샘플 정확도 ≥ 80% + 일본어/한국어 OCR 양 검증
- [ ] PII 마스킹 — 이름/전화/주민번호 패턴 100% 마스킹
- [ ] `verification_status` 자동 분기 동작 (verified/pending/rejected)
- [ ] 영수증 가점 트리거 동작 (DB 트랜잭션 보장)
- [ ] OCR 실패시 graceful degrade (status=pending, error log)
- [ ] 인증 미통과 사용자가 upload 시도 → 403
- [ ] 본인 review 가 아닌 receipt upload 시도 → 403
- [ ] 시크릿 평문 0 (`AWS_*` / `GOOGLE_*` 모두 env)

---

## 10. 머지 정책

- 브랜치명: `feat/c-3-receipt-ocr`
- C-1 + C-2 머지 후 진행
- 5 장 샘플 정확도 측정 결과를 PR description 에 포함
- 머지 후 tag `v0.3.0-ocr`

---

## 11. v1 이후 백로그

- 사진 위변조 탐지 (역방향 이미지 검색, EXIF 분석)
- 영수증 시리얼 번호 중복 검출 (동일 영수증 다중 사용 차단)
- OCR 결과 작성자가 수동 수정하는 UI (P2-7 별도 태스크)
- 다국어 영수증 양식 학습 (현재는 일반 OCR, v2 는 한국 美容 영수증 특화 모델)
