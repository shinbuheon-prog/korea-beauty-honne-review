---
name: spec-consistency-audit
description: K-Beauty 속마음 리뷰 전 레이어(사업개요·응모서·파트너덱·데모·설계문서)의 핵심 수치·표기 정합을 grep으로 일괄 감사한다. 모델명·항목수·버전·시장수치·ROI·통화·브랜딩 분열을 탐지. 수정 후 또는 제출 전 사용.
---

# 사양 정합 감사 (spec-consistency-audit)

전 레이어에서 같은 값이 문서마다 달라지는 「분열」을 grep으로 탐지. 8팀 검수에서 반복 적발된 패턴을 자동화. 개발팀 책임.

## 점검 축 (각 축마다 잔재 0이어야 통과)

작업 디렉터리에서 `grep -rnE` 실행. **구값이 검출되면 분열**:

| 축 | 정답(canonical) | 구값 탐지 패턴 |
|----|----------------|---------------|
| AI 모델 | Sonnet 4.6 主·Haiku 폴백 | `Claude Haiku\) — 우선`, `Haiku 의 가성비` |
| 프롬프트/정답셋 버전 | framework v1.4 단일 | `framework.{0,4}v1\.3`(prompts/·calibration), `total_minutes`(p1-2), `wait_minutes`(seed templates) — 待ち時間 band enum 미반영 |
| 검증 항목수 | 11항목 | `9 ?항목`, `10 ?항목`, `9段階×9` |
| framework 버전 | v1.4 | `framework v1\.3`(참조 맥락) |
| 시장규모 | 약 4,100억원 / 약 450억엔 | `1,?700억`, `187億`, `120-180億`, `8-12 ?万名` |
| PoC ROI | 중간 100만엔/약2배·적극 200만/4배 | `ROI 4 ?倍 \(中間`, `¥200 ?万.*中間.*ROI 4`(roadmap 적극상한 제외) |
| 진료과 | 성형=일본1위·피부=중국최다(다국적) | `43\.7%` |
| 응모 부문 | C 創出部門 | `B サービス部門`, `application_B`(현행 문서) |
| 통화(KR판) | 원화 우선·엔화 N만엔 | KR 파일 내 `¥`, `円` |
| 브랜딩 | KR=속마음 / JP=本音 | KR 파일 내 `本音`·`본음` / JP 파일 내 `속마음` |
| 출처 | 외부 ㈜FoR/Medimee·소비자청 | `미용외과학회`(유령 출처) |

## 실행 예
```bash
grep -rnE "43\.7%|1,?700억|187億|Haiku 의 가성비|미용외과학회" \
  demo/overview_kr.html demo/partner_deck_*.html README.md \
  _handoff/cac2_C_submission/ 사업개요_*.md
```

## 통과 기준
- 전 축 구값 잔재 0. 의도적 예외(roadmap_vision_jp = 적극상한 viz의 ¥200만/4배, business_case_jp = 폐기 배너부 구모델)는 제외.

## 참고
- 마스터 정의의 출처: `PROJECT_CONTEXT.md` §2 정합 규칙 + 메모리 [[kbeauty-currency-version-strategy]].
- 8팀 검수 종합: `_handoff/strategy/2026-06-17_owner_review_synthesis.md`.
