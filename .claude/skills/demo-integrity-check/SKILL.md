---
name: demo-integrity-check
description: K-Beauty 속마음 리뷰 데모(demo/*.html)의 무결성을 일괄 점검한다. 슬라이드형 오버플로·페이지 간 링크/파라미터 인계·콘솔 에러를 한 번에 검사. 데모 수정 후 또는 제출 전 회귀 감시에 사용.
---

# 데모 무결성 점검 (demo-integrity-check)

K-Beauty 속마음 리뷰 `demo/` 데모의 회귀를 막는 반복 검수 루틴. 개발팀 책임.

## 실행 순서

### 1. 프리뷰 기동 확인
- `preview_start`(demo-static, 포트 8765)가 떠 있는지 확인. 없으면 기동.

### 2. 슬라이드형 오버플로 (고정 1280×720 `.slide`)
대상: `partner_deck_kr/jp.html`, `marketing_strategy_jp.html`, `ai_contest_infographic_jp.html` 등 `.slide` 보유 파일.
```js
// preview_eval (각 파일 ?v='+Date.now() 캐시버스팅 후)
[...document.querySelectorAll('.slide')].map((s,i)=>({slide:i+1,
  over_h:s.scrollHeight-s.clientHeight, over_w:s.scrollWidth-s.clientWidth}))
  .filter(x=>x.over_h>2||x.over_w>2)
```
→ 결과가 `[]`(빈 배열)이어야 통과. **기존 미해결: `marketing_strategy_jp` 슬라이드 4(+155px)·6(+7px)** — 신규 회귀와 구분할 것.

### 3. 동선 링크·파라미터 인계
유저 동선: `monshin → clinics → booking → review_invite`.
- 각 단계 CTA의 `href`가 다음 페이지로 **필요 파라미터(clinic·proc·res·cn)**를 넘기는지 grep/eval로 확인.
- 핵심 회귀 포인트: monshin→clinics→booking의 `proc=` 패스스루(booking `#proc-sel` 프리필), booking→review_invite의 `res/clinic/cn`.
```js
[...document.querySelectorAll('a[href*=".html"]')].map(a=>a.getAttribute('href'))
```

### 4. 콘솔 에러
- `preview_console_logs`로 각 데모 로드 시 에러 0 확인.

## 통과 기준
- 슬라이드 오버플로 0(기존 미해결 제외) · 링크/파라미터 인계 정상 · 콘솔 에러 0.

## 주의
- 스크린샷 렌더러가 자주 타임아웃 → **DOM 측정(preview_eval) 우선**.
- 측정은 반드시 `?v='+Date.now()` 캐시버스팅 후.
