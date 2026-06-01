# Codex Task C-4: 認証フロー (Supabase Auth + OAuth + 휴대전화 인증)

> **상응 Phase**: P2-3/P2-7 (Phase 2 — MVP Web 인증)
> **선행 의존성**: C-1 (boilerplate) + C-2 (스키마 — `authors` 테이블)
> **후행 의존성**: P2-5 (5 AI 기능), P2-6 (영수증 OCR), P2-8 (리뷰 작성 UI), P2-9 (5단계 필터 UI)
> **예상 소요**: 5-7 시간

---

## 1. Goal

레비유어가 ① OAuth (Google / Apple / LINE) 로 로그인하고 ② 거주 국가를 등록한 뒤 ③ Tier 3 에서는 OAuth 본인 확인 상태를 저장한다. SMS 기반 `authors.phone_verified = true` 는 유료 provider 예산 승인 후 활성화하며, framework v1.3 §2 의 **S5-1 (작성자 본인 확인) 시그널** 은 활성 인증 수단에 따라 판정한다.

---

## 2. Scope

### 2.1 IN SCOPE
- Supabase Auth 통합 (next/server-side 모두)
- OAuth 3 providers: **Google · Apple · LINE**
- Tier 3: SMS OTP 비활성화. 유료 provider 승인 후 Supabase phone login 또는 Twilio Verify 활성화
- 거주 국가 등록 (JP / KR / other) + 검증 룰
- `authors` 테이블에 OAuth 정보 + phone_verified + residence_country 매핑
- 로그인 / 로그아웃 / 세션 관리 (서버 컴포넌트 + 미들웨어)
- protected routes (`/review/new`, `/profile`) 가드
- 다국어 (JP / KR) 로그인 UI

### 2.2 OUT OF SCOPE
- 패스워드 기반 로그인 (OAuth + OTP 만)
- 큐레이터 / 관리자 권한 분기 (별도 태스크 — RLS 기반)
- 작성자 신뢰도 시스템 통합 (별도 태스크 — C-5 후보)
- 이메일 매직 링크 인증 (v2)

---

## 3. Acceptance Criteria

1. `/login` 페이지에서 Google / Apple / LINE 로그인 버튼 모두 동작
2. OAuth 콜백 후 자동으로 `authors` row 생성 + `auth_user_id` 매핑
3. 신규 사용자는 첫 로그인 시 거주 국가 등록 강제 (`/onboarding` 페이지)
4. SMS OTP 활성화 환경에서만 코드 입력 정확시 `phone_verified = true` 저장
5. `/review/new` 등 protected route 가 미로그인 시 `/login` 으로 redirect
6. `/review/new` 가 로그인은 OK 지만 거주 국가 미등록일 때 `/onboarding` 으로 redirect
7. **환경별 활성 본인 인증 조건을 충족한 사용자가 리뷰 작성 시 framework S5-1 시그널 통과**
8. 로그아웃 후 세션 완전 삭제 (서버 + 클라이언트)
9. 한일 양 locale (`/ja/login`, `/ko/login`) 정상 동작
10. RLS 정책에 따라 본인이 아닌 사용자의 `authors` 데이터 직접 조회 차단

---

## 4. 필수 참고 문서

- [framework_v1.md](../framework_v1.md) v1.1 §2 — ⭐⭐⭐⭐⭐ S5-1 (作成者本人確認) 시그널 정의
- [codex_tasks/c-2_supabase_schema.md](./c-2_supabase_schema.md) §5.3 `authors` 테이블
- [Supabase Auth Docs](https://supabase.com/docs/guides/auth)
- [Twilio Verify API](https://www.twilio.com/docs/verify/api) (또는 Supabase SMS provider 옵션)

---

## 5. 기술 선택지 + 결정 권장

### 5.1 SMS OTP Provider

| 후보 | 장점 | 단점 | 권장 |
|---|---|---|---|
| **Supabase phone login** (외부 SMS provider 필요) | Supabase Auth 와 통합 / 코드 적게 | SMS 비용 발생 | 예산 승인 후 |
| Twilio Verify (직접) | 검증된 API / 비용 명확 | Supabase 와 별도 통합 필요 | 한국 번호 미지원 시 대안 |
| Aligo (KR 전용) | 한국 비즈니스 SMS 표준 | 일본 번호 미지원 | NG (이중 채널 부담) |

→ Tier 3 에서는 SMS OTP 를 사용하지 않음. 예산 승인 후 provider 의 한국 (+82) / 일본 (+81) 지원 여부와 비용을 검증하여 결정.

### 5.2 OAuth Provider 등록 절차

각 provider 의 console 에서 OAuth 앱 등록 후 client_id + secret 을 환경 변수로 받기:

| Provider | Console URL | Redirect URI (Supabase 자동 생성) |
|---|---|---|
| Google | console.cloud.google.com | `https://<project>.supabase.co/auth/v1/callback` |
| Apple | developer.apple.com | 同上 |
| LINE | developers.line.biz | 同上 |

→ 본 태스크는 Supabase 측 설정 + Next.js UI 만 담당. **OAuth 앱 등록은 사람 (you) 측 사전 작업**.

---

## 6. Deliverables

```
app/
├── [locale]/
│   ├── login/
│   │   └── page.tsx                  # OAuth 3 버튼 + 안내
│   ├── onboarding/
│   │   └── page.tsx                  # Tier 3: 거주국가 선택 / 유료 승인 후 OTP 추가
│   ├── profile/
│   │   └── page.tsx                  # 본인 정보 조회 / 로그아웃
│   └── review/
│       └── new/
│           └── page.tsx              # protected — 인증 필요
├── api/
│   └── auth/
│       ├── callback/
│       │   └── route.ts              # OAuth 콜백 처리 + author row upsert
│       ├── otp/
│       │   ├── send/route.ts         # POST /api/auth/otp/send — SMS 전송 트리거
│       │   └── verify/route.ts       # POST /api/auth/otp/verify — OTP 검증 + phone_verified=true
│       └── logout/
│           └── route.ts

middleware.ts                          # protected routes 가드 + locale routing

lib/
├── auth/
│   ├── server.ts                     # Supabase server client 래퍼 (cookies)
│   ├── client.ts                     # browser client
│   ├── guards.ts                     # requireAuth / requirePhoneVerified
│   └── types.ts                      # AuthorContext, OAuthProvider enum
├── i18n/
│   └── auth_messages/
│       ├── ja.json
│       └── ko.json

components/
├── auth/
│   ├── OAuthButtons.tsx              # 3 provider 버튼
│   ├── OtpForm.tsx                   # 유료 SMS provider 승인 후 활성화
│   └── ResidenceSelector.tsx         # JP / KR / other
```

---

## 7. 詳細 UX フロー

### 7.1 신규 사용자 (퍼스트 로그인)

```
1. /login 접근
2. "Google 로 계속" 클릭
3. Google OAuth 동의 화면
4. /api/auth/callback 콜백 → authors row upsert (auth_user_id, oauth_provider="google")
5. /onboarding 으로 redirect
6. 거주 국가 선택 (JP / KR / other)
7. Tier 3: 저장 후 /review/new 으로 redirect (or 홈)
8. 유료 SMS provider 승인 후: 휴대전화 번호 입력 → OTP 검증 → phone_verified = true
```

### 7.2 기존 사용자 (재로그인)

```
1. /login 접근
2. OAuth 로그인
3. 콜백 → authors row 이미 존재 → 그대로
4. residence_country 등록 완료 → 홈 redirect
5. (residence_country 미등록이면 onboarding 으로)
```

### 7.3 protected route 가드

```
[middleware.ts]
- /review/new, /profile, /admin/* 접근
- session 검사 → 미로그인 → /login?next=<path>
- session OK + residence_country 미등록 → /onboarding?next=<path>
- session OK + residence_country 등록 완료 → pass
```

---

## 8. API 명세

### 8.1 POST `/api/auth/otp/send`

**Request**:
```json
{ "phone": "+82-10-1234-5678" }
```

**Response** (200):
```json
{ "sent": true, "expires_in_seconds": 300 }
```

**Errors**:
- 400: invalid phone format (E.164 외)
- 403: not authenticated
- 429: rate limit (per user / IP — 3회 / 5분)
- 500: provider failure

### 8.2 POST `/api/auth/otp/verify`

**Request**:
```json
{ "phone": "+82-10-1234-5678", "code": "123456", "residence_country": "JP" }
```

**Response** (200):
```json
{
  "verified": true,
  "author_id": "uuid",
  "phone_verified": true,
  "residence_country": "JP",
  "redirect": "/review/new"
}
```

**Errors**:
- 400: invalid code / expired
- 403: not authenticated
- 422: residence_country 미해당 enum

### 8.3 POST `/api/auth/logout`

**Request**: (body 없음)

**Response** (302 redirect to `/`):
- Supabase session 종료 + cookie 삭제

---

## 9. 보안 + 규제 고려

### 9.1 SMS OTP
- 6자리 숫자, TTL 5분
- 시도 3회 실패 시 30분 lockout
- OTP 코드는 절대 DB 평문 저장 금지 (provider 가 관리)

### 9.2 OAuth
- state 파라미터 검증 (Supabase 자동)
- nonce 검증 (Apple 만 별도)
- redirect_uri whitelist 엄격 적용

### 9.3 PII 보호
- `authors.phone_verified` 만 boolean 으로 저장
- **휴대전화 번호 자체는 DB 에 저장하지 않음** (provider 측에서만 관리)
- OAuth ID 는 hash 처리 후 저장 (직접 노출 방지)

### 9.4 GDPR / 개인정보보호법 (한국)
- 로그아웃 = 세션만 종료, 데이터 삭제는 별도 「アカウント削除」 API (Phase 3 후속 태스크)
- 로그인 동의 화면에서 "이메일을 수집합니다" 명시

---

## 10. 환경 변수 (`.env.example` 추가)

```
# OAuth providers (Supabase Dashboard 에서도 설정)
NEXT_PUBLIC_GOOGLE_OAUTH_CLIENT_ID=
NEXT_PUBLIC_APPLE_OAUTH_CLIENT_ID=
NEXT_PUBLIC_LINE_OAUTH_CLIENT_ID=

# SMS (Supabase 가 Twilio 백엔드 사용 시)
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_VERIFY_SERVICE_SID=

# Rate limiting
UPSTASH_REDIS_REST_URL=
UPSTASH_REDIS_REST_TOKEN=
```

**시크릿 평문 작성 금지** (memory feedback `secrets_no_plaintext`).

---

## 11. PR 체크리스트

- [ ] 3 OAuth provider 로그인 동작 (E2E 테스트 OK)
- [ ] Tier 3: SMS OTP 비활성 상태에서 OAuth + 거주 국가 등록 동작
- [ ] 유료 provider 승인 후에만 OTP 전송 → 수신 → 검증 동작
- [ ] residence_country 등록 후 `/review/new` 접근 가능
- [ ] residence_country 미등록 시 `/onboarding` 강제 리다이렉트
- [ ] 미로그인 protected route → `/login` 리다이렉트
- [ ] 로그아웃 후 세션 + 쿠키 완전 삭제
- [ ] 한일 양 locale 로그인 UI
- [ ] `authors` 테이블의 RLS 정책 준수 (본인만 수정)
- [ ] 시크릿 평문 0 (`git grep -i "sk_\|password\|secret\|sid" -- ':!.env.example'`)
- [ ] 유료 SMS provider 승인 후: 폰 번호 정규식 (E.164) + 한일 자동 추천 동작
- [ ] 유료 SMS provider 승인 후: OTP rate limit (3회 / 5분) 동작
- [ ] OAuth state 검증 (CSRF 방지)

---

## 12. 머지 정책

- 브랜치명: `feat/c-4-auth-flow`
- C-1 + C-2 머지 후 진행
- Claude (사람) PR 리뷰 + 1 회 E2E 테스트 영상 첨부
- 머지 후 tag `v0.4.0-auth`
- 머지 후 사람 측 작업:
  - Supabase Dashboard 에 3 provider OAuth 등록
  - 유료 SMS provider 승인 시에만 provider 설정
  - 로컬 .env 작성

---

## 13. v1 이후 백로그

- 매직 링크 이메일 인증 (옵션)
- 2FA (Authenticator app)
- 카카오 OAuth 추가 (한국 강한 도달)
- 「아カウント削除」 API + UI (GDPR 대응)
- 큐레이터·관리자 권한 분리 (별도 태스크)
- 작성자 신뢰도 스코어 통합 (별도 태스크 — framework §5.3)
