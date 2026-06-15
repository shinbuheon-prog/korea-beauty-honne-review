# PROGRESS — Sprint 1 (정적 HTML 데모 확장)

> 결정: **정적 HTML 데모 위에서 구현** (Next.js 전환은 Phase 2 / 9월~ 유지). 7/15 데모회 + 나츠미·나카자와 피드백 루프 대응 우선.
> 시작 항목: **문진표 입구 신설** (프롬프트 ①)

## Sprint 1 항목

| # | 항목 | 프롬프트 | 상태 |
|---|------|---------|------|
| 1 | 문진표 입구 신설 (5대 고민 → AI 추천 시술 → 추천 병원) | ① | ✅ 완료 |
| 2 | 두 개의 입구(Entry Point) — 메인에 진입 분기 버튼 | ① | ✅ 완료 |
| 3 | 시술 종류 검색 필터 추가 (대시보드 v1_jp.html) | ② | ✅ 완료 |
| 4 | 설문 응답 저장 = **기존 Google Forms 2종(거주지별)로 위임** + 결과 반영 루프 | ⑥ | ✅ 완료 |
| 5 | UI 컴팩트화 (index.html — PoC 자료 접이식, 두 입구 부각) | — | ✅ 완료 |

## 검증 완료 (브라우저 미리보기 · python http.server)

- monshin_jp.html: 4-Step 플로우 정상, 매칭 엔진(증상 3개→시술 6 + 클리닉 5 本音点 내림차순), 일/영 토글 전체 동작, 콘솔 에러 0
- index.html: 두 입구 분기 hero (施術を知っている→v1_jp / 悩みから相談→monshin), 모바일 1열 대응
- v1_jp.html: 상단 문진표 유도 배너, 기존 대시보드 무손상
- 미세 개선 후보(다음): 클리닉 랭킹 시 예산내 매칭 시술 우선 가중 (현재는 本音点만)
- #3 시술 카테고리 필터: v1_jp.html에 施術カテゴリ 행(보톡스/필러/스킨부스터/레이저/리프팅/기타) + 並び替え 셀렉터(평점/대기/항목충실) 추가. procCategory() 시술명→카테고리 판정. grade 필터와 AND 결합, 0건 가드 포함. 샘플 분포: 보톡스3·리프팅2·스킨부스터1·기타4 (필러/레이저는 샘플 0건). 콘솔 에러 0.
- #4 데이터 수집 백엔드: 진단 결과 GAS 코드는 **이미 존재**(`~/Desktop/gas-projects/kbeauty-collector/Code.gs`, 4 type) — 미배포·SPREADSHEET_ID 미설정 상태였음.
  - 백엔드 고도화: Code.gs에 `survey`(02_korea_member_survey) + `monshin`(06_monshin_diagnosis_log) type 추가 → 총 6 엔드포인트. 문법 검사 통과.
  - 신규 `demo/survey_jp.html`: 기획안 2-2 Korea 멤버 설문(거주지 必須 + 11문 + 제작목적 명시), GAS 'survey' POST + localStorage fallback, 성공 화면. 검증 완료.
  - `demo/monshin_jp.html`: config.js 포함 + 진단 완료 시 'monshin' 익명 로그 1회(중복방지 가드). 검증 완료.
  - `demo/index.html`: 설문 카드 추가.

### #4 재확정 (Google Forms 발견 후)
- 사용자가 **기존 Google Forms 2종**을 이미 작성 — 거주지별 분리: ① コリアメンバー向け(韓国在住), ② 日本人旅行者向け(日本在住).
- Google Forms는 응답이 연결 Spreadsheet에 **자동 저장** → 설문용 GAS 배포 불필요. (GAS는 recruit/curator/receipt/monshin 수집용으로만 유지)
- `demo/survey_jp.html`을 **거주지 분기 런처**로 재구성 (브랜드 도입부 + 폼①/② 연결). 커스텀 11문 폼은 git 이력에 보존.
- `survey_insights_jp.md` 신설 — 앙케이트 결과를 추후 붙여넣어 monshin SYMPTOMS 순서·SYMPTOM_PROC·CLINICS 시드·FAQ로 반영하는 **피드백 루프 문서** (🟡 결과 대기).
- 폼 URL: ① …YTpLQ/viewform(在住) / ② …SPAJw/viewform(旅行者). survey_jp.html SURVEY_FORMS 상수에 보관.

### #5 UI 컴팩트화
- index.html: 두 입구(施術を知っている / 悩みから相談)를 최상단 고정, 관계자용 PoC 자료 5종을 `<details>` 접이식으로 축약, 体験 섹션 라벨을 "본음 리뷰를 試す"로 제품 중심 재명명. 검증 완료.

## ⚠️ 사용자 수동 작업 (GAS 배포 — recruit/curator/receipt/monshin 수집용, 설문엔 불필요)

1. Google Spreadsheet 신규 생성 → URL의 ID 복사
2. `kbeauty-collector/Code.gs`의 `SPREADSHEET_ID` 플레이스홀더를 실제 ID로 교체
3. `cd ~/Desktop/gas-projects/kbeauty-collector && clasp push`
4. GAS 편집기에서 `setupSheets()` 1회 실행(6 시트 생성) → 데плои → 새 배포 → Web App(실행: 본인 / 액세스: 全員)
5. 발급된 `/exec` URL을 `demo/config.js`의 `KBEAUTY_GAS_URL`에 붙여넣기
6. → 이후 recruit / survey / curator / receipt / monshin 응답이 Spreadsheet에 자동 수집됨

## Sprint 2 항목

| # | 항목 | 프롬프트 | 상태 |
|---|------|---------|------|
| 1 | 예약 방법 표시 (clinics 모달: 채널 + 언어별 + 日本語対応 ◎○△×) | ③ | ✅ 완료 |
| 2 | 리뷰어 모집 페이지 정제 | ⑤ | 🟡 나츠미 확인 대기 (Slack 초안 송부) |
| 3 | 다국어 토글 (일/영) | ④ | ⬜ 다음 |

- #1: `clinics_jp.html` 모달에 「📅 予約方法」 섹션 — BOOKING 데이터(7클리닉×채널) + 언어태그(日/英/韓) + JP_SUPPORT_BADGE(lang_level→◎○△×). 검증: c-002 4채널 ○, c-004 ×(翻訳앱만). 콘솔 에러 0.
- #2: 막힌 항목(별점 세분화·등급제) → `_handoff/comms/2026-06-10_slack_natsumi_recruit_questions_jp.md` (A/B 즉답형 Slack 초안). 회신 후 recruit_jp.html 구현.
- ④ 다국어: **지금 전면 구현 보류** 결정. JP-only 진행 + 신규 페이지는 data-i18n 구조 준비, 전면 토글은 Phase 2(Next.js + next-i18next). monshin 토글 + v1_en.html이 최소 EN 커버.

## Sprint 3 준비 — 데이터 시딩 골격 (프롬프트⑦)

- `scripts/seed/` 파이프라인 구축 (cost-free · 비파괴):
  - templates/ 3종 CSV (clinic_list / influencer_list / reviews) — 나츠미 기입용
  - `seed_to_demo.py`: CSV → `_out/{clinics,reviews}.generated.js`(SEED_CLINICS/SEED_REVIEWS) + influencers.json + 검증 리포트. 시술명→procedure id 자동 매핑, 日本語対応 ◎○△×→lang_level, 예약 채널 추출, 50건 미달 경고.
  - input/·_out/ gitignore (개인정보·사이즈). README에 워크플로우·OCR(Tesseract 선택)·스크래핑 방침.
  - 검증: 템플릿 샘플 3클리닉 변환 정상, 생성 JS가 데모 데이터 모델과 호환 확인.
- 대기: 나츠미상 실데이터(클리닉 URL/인플루언서/리뷰 100+) → input/ 투입 시 즉시 50건 시딩 가능.
- **시딩 레디 데모 완료**: `demo/seed_data.js`(스텁, 자동 로드) + `seed_to_demo.py`가 이 파일 생성. clinics_jp.html이 `window.SEED_CLINICS`를 「🆕 新規登録クリニック(レビュー収集中)」 섹션에 자동 표시(기존 7클리닉 렌더 무영향, 회귀 0). → 나츠미상 데이터 도착 시 `python seed_to_demo.py` 1회로 코드 수정 없이 반영. (monshin/v1_jp 시딩 연동은 후속)

## QA 점검 (2026-06-10) — 공유 전 게이트 ✅

- 전체 리포트: `QA_2026-06-10.md`
- 17페이지 200 OK·깨진 링크 0 / 인터랙티브 8페이지 콘솔 에러 0 / 모바일 375pt 정상 / 신규 기능 회귀 정상.
- 호칭 さん 일관성: HTML 데모 8개 파일 「Yi Natsumi CEO/단독」→「Yi Natsumi さん」 수정 완료(재검사 0건). config.js 주석·docs/*.md는 비치명 보류.

## 일본어 검수 (한국어 혼재 제거)

- ✅ 핵심 7페이지(index/v1_jp/clinics/monshin/survey/heatmap/planner) 노출 텍스트 자연 일본어화 (커밋 0b7ba79). v1_jp cal-006 한국어 리뷰는 의도된 다언어 샘플로 유지.
- ✅ **curator_guide_jp.html 전면 일본어화 완료** (205건→0). Python 순서 치환(4 pass) + 오역(만→万) 수정 + CJK 간 불필요 공백 제거로 자연스러운 일본어화. 브라우저 검증: 한국어 0·콘솔 0·시나리오/라이브러리 탭 동작·JSON 렌더 정상. (임시 스크립트는 삭제)
- ✅ PoC 슬라이드(ai_contest/mtg_briefing/business_case/marketing/execution_plan) + curator_program 일본어화 완료. NFC 정규화 + 라인당 ≤15자 가드(의도 리뷰 보호) + CJK 공백 정리. ai_contest/mtg_briefing 한국어 0·콘솔 0·렌더 무손상 검증.
- ✅ curator_n15/curator_jp: 메타 「본음→本音」 + GAS 주석만 일본어화. **리뷰 캘리브레이션 샘플(한국어/혼합)은 의도적 유지**(큐레이터 평가용 다언어 데이터, 예: curator_n15:637).
- ⬜ 남은 것(비노출/소량): receipt_proof/recruit/v1_en 일부 + 코드 주석. (필요 시)

## 증상→추천→축적→예약 고도화 (검수 후 P1·P2·P3)

- **검수 결과**: 추천 알고리즘 ✅ / 데이터 축적 🟡(로깅만) / 예약 연동 🟠(일반 페이지 링크) → 3개 권장 구현.
- **P1 예약 연동 완성**: monshin 클리닉 카드에 「予約方法を見る」 주 CTA → `clinics_jp.html?clinic=<id>` 딥링크. clinics가 param 읽어 **해당 클리닉 모달 자동 오픈 + 予約方法 스크롤**. 검증: c-002 자동 오픈 OK.
- **P2 축적 데이터 분석**: `demo/monshin_insights_jp.html` 신규 — monshin_logs 집계(인기 고민·시술·클리닉·예산·체류 분포) + **고도화 반영 가이드**(최다 고민→SYMPTOM_PROC, 최다 클리닉→CLINICS). index 관계자 섹션에 카드 추가. 샘플 생성 버튼 포함.
- **P3 알고리즘 고도화 훅**: `SYMPTOM_PROC_WEIGHT`(증상별 시술 관련도) 추가 + recommendProcedures 정렬에 **회복×체류 적합도(recoveryFit) + 가중치** 반영. 검증: 당일치기 たるみ→糸リフト 최하단, 3박→가중치순 최상단.
- 검증: 콘솔 에러 0, 일본어 100%.

## Phase 2 (정적 데모) — 예약 트랜잭션 플로우

- 신규 [demo/booking_jp.html](demo/booking_jp.html): 와이어프레임 §4의 **3-Step 상담 예약**(日時 → 施術·연락처 → 확인·결제 mock). 本音点 신뢰 운반, `?clinic=<id>` 프리필, 예약번호(KB-XXXXXX) 발급, 当日待ち時間目安, localStorage(`booking_submissions`) + GAS `type:'booking'`.
- 연결 퍼널 완성: **monshin(추천) → 予約方法を見る → clinics(予약방법) → 予約に進む → booking(3스텝) → 確定**. clinics 모달에 「予約に進む」 CTA 추가, index 体験 섹션에 예약 카드 추가.
- GAS: Code.gs에 `07_booking_request` type 추가(총 7 엔드포인트).
- 검증: c-002/c-007 퍼널 정상, 예약번호 발급(KB-794384), 콘솔 0, 한국어 0.
- **Phase 2 경계**(미구현/훅만): 실제 결제 트랜잭션(KoreaTravelEasy SDK)·단말 간 집계(GAS 배포)·픽션 클리닉 실 URL. 본격 Next.js+Supabase MVP는 9월 트랙 유지.

## 광고주(파운딩 파트너) 트랙 — 원점 리뷰 후속 (2026-06-11)

- **사업 주체 확정**: 클래스메소드코리아 신규사업 관점.
- 리뷰: `business_design_review_2026-06-11.md` (치명 허점 2건 — 의료법 유치업 / 중립성-광고 모순)
- ① 중립성 방화벽 1페이저: `_handoff/strategy/2026-06-11_neutrality_firewall_policy_jp.md` — 4룰 + 나츠미상 확인 체크박스 (합의 대기)
- ② 클리닉 상세 11항목 뷰어 구현: clinics_jp.html 모달에 「📋 11項目 構造化ビュー」 — c-002 풀데이터(11/11 인용), 기타 클리닉은 파생 4건+データ収集中 정직 표시. 검증 완료.
- ③ 파트너 덱 초안: `demo/partner_deck_kr.html` — **한국어 10장** (시장/문제/솔루션/퍼널/트래블이지 벤치마킹+합법 3단계/4가지 자산/방화벽/로드맵·운영주체/제안). 「초안 v0.1·내부 검토용」 워터마크. DOM 검증 완료(스크린샷은 렌더러 타임아웃, 콘솔 0).
- 대기: 방화벽 나츠미상 합의 → 덱 스크린샷 3장 삽입(슬라이드4) → 법무 검토 → pptx化 → 대외 사용.

## 第2回 CAC 응모 트랙 (C부문·創出 — 2026-06-11 확정)

- 타깃: C부문(신규사업) — 클래스메소드코리아 신규사업 포지셔닝. 응모서 v0.1: `_handoff/cac2_application_C_kbeauty_v0_1.md`
- 구조: 30초 서머리 / C부문 직격 3가지(코리아 신규수익원·한일 시너지·사업 템플릿) / 차별화(경쟁표+모방장벽=방화벽) / 기측정 정량효과(89%·78%·99%·90% 절감) / B2B 수익모델+합법 3단계 / 확장성 5축 / 피드백 3名+ 증빙(나츠미상 4회·나카자와상·설문 N=15) / 첨부
- 대기: 정식 告知 후 요강에 맞춰 개정. 설문 N=15 결과·파트너 계약 실적이 들어오면 정량 갱신.

## CAC2 레퍼런스 반영 (2026-06-15)

- 1회차 레퍼런스 폴더(C부문 수상작·汗プ로 신규사업·문서셋 01~06) + 기존 복기_2026(7우수작) 3에이전트 병렬 분석 → `_handoff/cac2_reference_insights_2026-06-15.md`.
- **재보정**: 1회 C=ナレッジ(checklist의 "ROI 빼라"는 1회 기준) ≠ 2회 C=創出/신규사업(공고가 定量 요구) → 정량·ROI 유지, 단 創出 스토리를 主로.
- 응모서 **v0.2** 개정(`_handoff/cac2_application_C_kbeauty_v0_1.md`): 브랜드 가칭 Honne + 95자 컨셉 + 원체험(一人の後悔) + 효과표 0→실수 행 + 본음인증 랭크제(昇格/剥奪=방화벽 증명) + 1院 유닛경제·자금흐름 + 반론 Q&A + 자기참조 + 정직 출처(N=50, 2026-06).
- `_handoff/cac2_06_sources_jp.md` 신설(출전 일람 — KTO/KHIDI 일차통계 TODO 마크).
- ✅ **05 競合・市場分析書 분리 작성**: `_handoff/cac2_05_competitive_market_jp.md` — 입상작(Safe Claude) 05 포맷 충실 미러링. 市場環境 / 直接競合(강남언니·바비톡 差分マトリクス) / 間接競合 / **§4 모방장벽(전제인식→핵심=구조→시나리오 A/B/C 최악까지→想定Q&A)** / SWOT / 参入障壁 5 / 結論 5점. 응모서 첨부 목록에 연결.
- ✅ **04 ROI 試算書 분리 작성**: `_handoff/cac2_04_roi_jp.md` — 입상작 04 포맷 미러링 + C부문 재프레임(「損失担保」→「信頼資産 창출·段階収益化」). 数値性質 명시(✅실측/📐추정/🔮예측). 機会損失(1院 월 LTV 75만 상당)/투자 ¥47만 내역/売上 시나리오 3본(保守¥70·標準¥120·強気¥200만=1.5~4배)/1院 유닛경제/5ヵ年(Year3 ¥1,800만)/ROI 6→8→10배 5인자 기여표/Before-After. **응모서 §0-1·§5-2를 試算書 기준으로 정합화**(売上¥200万 단정 → PoC 검증+5ヵ年 段階, 강기 ¥200만). 첨부 목록에 04 연결.
- ✅ **시장 일차통계 확정(웹 검색)**: ① 방한 외국인 476만/분기·**일본 94만/분기**(문체부, 경향 2026-04-16) ② **KHIDI 2024 외국인환자 117만·누적505만·일본 44.1만(1위,+135%)·일본환자 피부69.7%+성형14%=84% → 일본인 미용환자 약 37만/年**(보건복지부/KHIDI, 기존 추정 8-12만의 3배) ③ **강남언니: 2019일본진출·일본DAU 한국초과·일본매출 1/4·2023 417억 흑자전환·AI=「의료광고 심사봇」(광고 합법화용≠본음판정)**. → 06·05·04·응모서 시장수치를 정부 일차출처로 전면 교체. **시장 무출처 약점 완전 해소 + 시장 3배 확대 + 강남언니 흑자=시장검증 + 모방장벽 실데이터 뒷받침**.
- 다음: partner_deck에 랭크표·5ヵ年·반론표·4象限 + 신규 시장수치 반영 / 의료법 조문·일본 의료광고 가이드라인 URL 확정 / (선택) 01·02 분리.

## 벤치마크·BM 분석 (2026-06-15)

- `_handoff/cac2_benchmark_bm_2026-06-15.md` — 6+서비스 웹검색 → 특장점 + Honne 시사점(借りる/異なる).
- 핵심: **トリビュー**(일본 최대 美容医療 口コミ·예약 앱=일본측 직접경쟁, 訪韓/苦痛/中立로 차별), **食べログ**(年会費→평점 의혹·공취위 2019/2023 조사=중립성 방화벽의 외부 증거), **Trustpilot**(검증리뷰 B2B SaaS, 단 내용진위 미검증), **@cosme**(口コ미→EC 데이터 순환·자산화), **The RealReal**(전문가 全品 鑑定=재구매 82%=검증이 재방문 생성), **Zocdoc**(예약MP 과금·단 순위판매는 우리는 안 함).
- BM 5類型 분류 → **Honne = D(鑑定/認証)×B(검증SaaS)×E(예약MP) 교차 + A(광고순위) 구조적 배제 = 기존 부재 조합**.
- 반영 TODO: 05에 トリビュー 추가 / 05·8번슬라이드에 食べログ 공취위 사례 인용 / 04에 RealReal 재구매82% LTV 논거.

## 리뷰 플랫폼 BM 차별화 강화 (2026-06-15)

- _handoff/cac2_bm_differentiation_2026-06-15.md 신설 — 핵심: **「리뷰를 안 팔고 검증을 판다」**. 광고순위 의존 모델의 딜레마(신뢰-수익 모순·식べ로그 규제)를 넘어, **5층 수익구조**(①본음인증 B2B SaaS ②데이터 라이선스 ③송객·예약 ④리뷰어 경제 ⑤B2C 구독)로 광고순위 ZERO로 수익화.
- 차별화 3메커니즘: **양면 검증**(소비자=본음/클리닉=검증고객) + **검증자산 복리**(DB↑→추천·리포트·AI·브랜드 동시개선) + **중립성 방화벽**. 수익구성 진화(PoC 인증·송객 → Phase2 데이터 → Phase3 검증API).
- 응모서 §5를 5층 구조로 격상(5-1 신설, 랭크제→5-2, 유닛경제→5-3). 첨부에 BM차별화서·벤치마크 연결.

## 산출물 파일

- `demo/monshin_jp.html` — 문진표 4-Step 플로우 (신규)
- `demo/v1_jp.html` — 상단에 두 입구 분기 hero 추가
- `demo/index.html` — 문진표 데모 카드 추가

## 데이터 모델 (기존 자산 재사용)

- **CLINICS** (clinics_jp.html, c-001~c-007): name·area·specialties·avg_grade·review_count·lang_level·wait_environment(L1-3)
- **REVIEWS** (v1_jp.html, cal-001~010): grade·procedure·area·price·signals
- **증상→시술 매핑** (프롬프트 ① 초기값):
  - 乾燥→スキンブースター/リジュラン · しわ→ボトックス/ウルセラ/シュリンク · たるみ→糸リフト/HIFU
  - ニキビ→レーザートーニング/LDM · 毛穴→ポテンツァ/フラクセル · シミ→レーザートーニング/ピコトーニング · クマ→脂肪移植/クマフィラー

## 디자인 토큰 (전 페이지 공통)

mint-50~800 / charcoal-900~300 / warm-white·gray / gold·gold-light / red·red-light / 苦痛 L1-L3 (mint/gold/red)

## 다음 세션 재개 포인트

- [ ] monshin_jp.html 작성 완료 후 브라우저 동작 확인
- [ ] index.html · v1_jp.html 진입 분기 연결
- [ ] Sprint 1 #3 검색 필터 → #4 GAS 검증 순으로 진행
