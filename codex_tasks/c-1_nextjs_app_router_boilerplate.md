# Codex Task C-1: Next.js 14 App Router 보일러플레이트

> **상응 Phase**: P2-1 (Phase 2 — MVP Web 앱)
> **선행 의존성**: 없음 (가장 먼저 착수)
> **후행 의존성**: C-2 (Supabase 스키마) / 모든 Phase 2 UI 작업
> **예상 소요**: 4-6 시간

---

## 1. Goal

`korea-beauty-honne-review` 워크스페이스에 **Next.js 14 (App Router) + TypeScript strict + Tailwind CSS + Supabase + Bedrock SDK** 기본 골격을 셋업한다. UI 컴포넌트는 작성하지 않고, 디렉토리 구조 + 개발 서버 동작 + Supabase/Bedrock 클라이언트 임포트 가능까지가 본 태스크의 완료 조건.

---

## 2. Scope

### 2.1 IN SCOPE
- Next.js 14.x (App Router, 강제)
- TypeScript `strict: true`
- Tailwind CSS 3.x
- ESLint + Prettier (next/core-web-vitals + Tailwind 플러그인)
- Supabase JS SDK (`@supabase/supabase-js` + `@supabase/ssr`)
- AWS Bedrock Runtime SDK (`@aws-sdk/client-bedrock-runtime`)
- next-intl 또는 next-i18n-router (i18n 준비, JP/KR 양방향)
- 환경 변수 템플릿 (`.env.example`)
- 기본 root layout (HTML 골격만, 디자인 X)
- 헬스체크 라우트 `/api/health` (GET → `{ ok: true }`)

### 2.2 OUT OF SCOPE
- 실제 UI 컴포넌트 (다른 태스크에서)
- 인증 플로우 (다른 태스크)
- 실제 비즈니스 로직 (Phase 2 후속 태스크)
- 디자인 시스템 토큰 (별도 태스크)
- 테스트 코드 (Jest/Playwright 셋업은 본 태스크 OUT, 별도)

---

## 3. Acceptance Criteria (반드시 모두 충족)

1. `npm run dev` 로 개발 서버가 http://localhost:3000 에서 동작
2. `GET http://localhost:3000/api/health` → `{ "ok": true }` JSON 응답
3. `npm run build` 가 에러 없이 통과
4. `npm run lint` 가 에러 없이 통과
5. `npm run typecheck` (tsc --noEmit) 가 에러 없이 통과
6. `lib/supabase/client.ts` 와 `lib/supabase/server.ts` 가 작성되어 있고, 어떤 페이지에서도 import 시 컴파일 에러 없음 (실제 호출은 없음)
7. `lib/bedrock/client.ts` 가 작성되어 있고 `getBedrockClient()` 가 정상 export
8. `next-intl` 설정 완료, `/ja/` 와 `/ko/` 두 locale 라우트 동작 (메시지 파일은 placeholder)
9. `.env.example` 에 모든 필요한 환경 변수 키 (값은 placeholder) 가 명시되어 있고, 코드에는 평문 시크릿 0 개
10. README.md 에 setup / dev / build / test 가이드 추가

---

## 4. 필수 참고 문서

- [framework_v1.md](../framework_v1.md) v1.4 — 본음 5단계 + 11항목 정의 (UI 사상 이해용)
- [tech_stack_decision.md](../tech_stack_decision.md) — 인프라/SDK 결정
- [README.md](../README.md) — 프로젝트 컨텍스트

---

## 5. 기술 제약

### 5.1 절대 금지 사항
- `.env` 파일 커밋 금지 (`.gitignore` 에 이미 등록됨)
- 코드에 시크릿 평문 작성 금지 — 반드시 `process.env.VAR_NAME` 참조
- `--no-verify` 또는 `--no-gpg-sign` 같은 hook 우회 금지
- Pages Router 사용 금지 (App Router 만 사용)

### 5.2 권장 사항
- 모든 라우트는 **서버 컴포넌트 우선**, 인터랙션 필요시에만 `'use client'`
- API 라우트는 `/app/api/<name>/route.ts` 컨벤션
- Bedrock 호출은 **반드시** 서버 사이드에서만 (`/app/api/` 또는 server actions)
- 다국어 메시지는 `/messages/ja.json` `/messages/ko.json`

### 5.3 인코딩 검증 (memory feedback `codex_korean_encoding`)
- 일본어/한국어 문자열 포함 파일은 **반드시 UTF-8 무 BOM** 로 저장
- 머지 전 `file -bi` 로 charset=utf-8 확인 필수
- 일본어 문자열 (예: 待ち時間) 의 바이트 검증: `xxd | head -c 80` 으로 mojibake 없음 확인

---

## 6. Deliverables — 파일 구조

```
/
├── .env.example                    # 필수 환경 변수 키 명시 (값 placeholder)
├── next.config.js                  # i18n routing, image domains
├── tsconfig.json                   # strict: true
├── tailwind.config.ts
├── postcss.config.js
├── package.json
├── .eslintrc.json
├── .prettierrc
├── README.md                       # 기존 README 업데이트 (setup 섹션 추가)
├── /app/
│   ├── layout.tsx                  # root layout (lang attr 동적)
│   ├── page.tsx                    # placeholder ("Hello")
│   ├── /[locale]/
│   │   └── layout.tsx              # locale layout
│   └── /api/
│       └── /health/
│           └── route.ts            # GET → { ok: true }
├── /lib/
│   ├── /supabase/
│   │   ├── client.ts               # 브라우저용
│   │   ├── server.ts               # 서버용 (cookies 기반)
│   │   └── middleware.ts           # 미들웨어용
│   ├── /bedrock/
│   │   └── client.ts               # getBedrockClient() factory
│   └── /i18n/
│       └── config.ts               # locale 리스트 (ja, ko)
├── /messages/
│   ├── ja.json                     # placeholder ({"hello": "こんにちは"})
│   └── ko.json                     # placeholder ({"hello": "안녕"})
└── /middleware.ts                  # next-intl middleware
```

---

## 7. .env.example 명세

```
# Supabase
NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_ANON_KEY=
SUPABASE_SERVICE_ROLE_KEY=         # 서버 전용, 클라이언트 노출 금지

# AWS Bedrock
AWS_REGION=ap-northeast-1
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
BEDROCK_MODEL_ID=jp.anthropic.claude-sonnet-4-6  # Tokyo/Osaka geo inference

# App
NEXT_PUBLIC_APP_URL=http://localhost:3000
NODE_ENV=development
```

---

## 8. PR 체크리스트 (Codex가 자체 확인)

- [ ] `npm install` 후 `npm run dev` 가 즉시 동작
- [ ] `/api/health` 200 OK 반환
- [ ] `npm run build` 성공
- [ ] `npm run lint` 통과
- [ ] `npm run typecheck` 통과
- [ ] `.env.example` 에 시크릿 평문 0 개
- [ ] `git grep -i "sk-\\|password\\|secret" -- ':!.env.example'` 결과 0 hit (시크릿 노출 검증)
- [ ] `/ja/` `/ko/` 양 locale 라우트 200 OK
- [ ] 일본어/한국어 메시지 파일 UTF-8 무손실 (`file -bi` 결과 utf-8)
- [ ] README setup 섹션 업데이트

---

## 9. 머지 정책

- 브랜치명: `feat/c-1-nextjs-boilerplate`
- 머지 전 Claude (human) 가 PR 리뷰
- 인코딩 검증 항목 통과 필수
- 머지 후 main → tag `v0.1.0-boilerplate`

---

## 10. v1 이후 백로그 (다음 태스크에서)

- C-2: Supabase 스키마 + RLS 정책
- C-3: 영수증 OCR
- 디자인 토큰 시스템 (별도 태스크)
- 인증 플로우 (Supabase Auth + OAuth)
- 다국어 메시지 본격 작성 (현재는 placeholder)
- Jest/Playwright 테스트 셋업
