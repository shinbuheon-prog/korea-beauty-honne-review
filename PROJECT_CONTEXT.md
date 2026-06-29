# PROJECT CONTEXT — K-Beauty 속마음 리뷰 / 韓国美容 本音(ホンネ)レビュー

> **세션 시작 시 이 파일을 먼저 읽으면 프로젝트 맥락·규칙·현황을 즉시 파악**할 수 있습니다.
> 작업 후에는 이 파일의 「현황·이슈·태스크」를 갱신하세요(컨텍스트 축적).
> 최종 갱신: **2026-06-17** · 사업주체: 클래스메소드코리아 신규사업 · CAC2 C부문(창출) 응모.

---

## 1. 레이어 분류 & 경로 (어떤 파일이 무엇의 마스터인가)

> 🧭 **L0 북극성 = [`PRODUCT.md`](PRODUCT.md)** — 테이스트·스윗스팟(니즈∩강점∩공백)·소명. **모든 레이어가 이 정의에 정렬**. 산출물이 흔들릴 때 「PRODUCT.md 스윗스팟에 맞나?」로 판단.

| 레이어 | 대상·목적 | 마스터 파일(경로) | 언어 / 통화 |
|------|----------|------------------|------------|
| **L1 데모(기능)** | 일본 유저·관계자 | `demo/index.html` + `demo/*_jp.html`(monshin·clinics·booking·planner 등) | 일본어 / ¥ |
| **L2 사업개요(피치)** | CAC2·내부 검토 | **`demo/overview_kr.html`(HTML 마스터)** + `사업개요_K-Beauty속마음리뷰_2026-06.md` | 한국어 / **원 우선·엔 「N만엔」** |
| **L3 응모서(심사)** | CAC2 C부문 심사 | `_handoff/cac2_C_submission/cac2_application_C_kbeauty_v0_1.md` | 일본어 / ¥ |
| **L4 상세 근거(별첨)** | 심사 별첨 | `cac2_04_roi` · `cac2_05_competitive` · `cac2_06_sources` · `cac2_bm_differentiation` | 일본어 / ¥ |
| **L5 파트너덱(영업)** | 클리닉 제안 | `demo/partner_deck_kr.html`(국내용) / `demo/partner_deck_jp.html`(사내 공유) | 한 / 일 |
| **L6 운영 문서** | 내부 운영·전략 | `_handoff/strategy/`, `_handoff/cac2_C_submission/유치사업자_사업운영계획서_draft.md` | 혼용 |

**경로 원칙**: 사업개요 변경은 **L2 HTML(overview_kr.html)이 마스터** → md 동기화 → (요청 시) 산출물. 데모 기능은 L1, 영업 메시지는 L5, 심사 논리는 L3·L4.

---

## 2. 정합 규칙 (전 레이어 일관 유지 — 변경 시 모든 레이어 동기화)

- **브랜딩**: 한국어판 = **속마음** / 일본어판 = **本音(ホンネ)**. (한 문서 내 혼용 금지) → [[honorific-san-rule]] 나츠미·나카자와는 さん/님.
- **통화**: 한국어판 = **원화 우선 + 엔화 「N만엔」**(¥기호 금지). 일본어판 = ¥. 환산 **¥1 ≈ 9.5원(100엔≈950원)**. 시장규모는 한국 의료시장 원화.
- **시장(다국적)**: **일본 코어(성형외과 국가별 1위) + 피부과(외국인 최대 진료과 56.6%·중국 1위 역전) → 중국·기타 외국인까지 다국적 TAM**. 일본인 미용 약 50만명/년 · 시장 약 4,100억원(¥450억). 출처 KHIDI·보건복지부.
- **문제 지표(외부 검증만)**: 미용의료 후회·실패 **약 90%** / 그 중 클리닉 선택 실패 **약 70%**(㈜FoR/Medimee N=100) · 인플루언서 「광고 은폐(스텔스)」 의뢰 **41%**(소비자청·LIDDELL N=300). ※「22-28%·62%·39%」는 폐기(미검증/출처불명).
- **수익(5수익원)**: ①검증 송객 성과보수 ②인증 구독(배지 게재권=박탈형 희소 라이선스) ③데이터 라이선스(→연차 「속마음 인덱스」=장기 해자) ④제휴 미디어(검증 콘텐츠 신디케이션) ⑤B2C 구독(신호). **광고 순위 미판매=중립성 방화벽**(데이터는 인사이트지 순위상승권 아님).
- **매출/ROI(보수 재앵커)**: PoC 6개월 투자 약 450만원(47만엔) → 매출 **약 950만원(100만엔)=ROI 약 2배**(중간·추천). 보수 ~1배(브레이크이븐)·적극 4배.
- **J커브 5개년(2층)**: bottom-up 하한(클리닉 수×단가, Y3 ¥1,800만) ↔ **비전 상한** Year1 약 2.8억(3,000만엔) → Year3 약 19억(2억엔) → **Year5 약 95억원(10억엔)**. 전반=송객·인증, 후반=데이터·인덱스·B2G·횡전개로 가속.
- **표↔카드 흐름(사업개요)**: 매출원 테이블=「누가·무엇(정의)」, 하단 5카드=「언제(단계)×어떻게(확장 경로)」. 중복 금지.
- **파트너덱 코어(클리닉 대상)**: 코어 = **제안 + 제공·비용 + 기대효과(투자 가치)**. 「법적 검증된 신규사업(유치사업자 등록)」을 안심 요소로. **투자자/내부용(로드맵·성장비전 J커브·벤치마킹)은 파트너덱에서 제외**(사업개요·응모서에만). 감정 훅=「한 사람의 후회」, 시장=다국적.
- **약어**: 사업개요는 도메인 약어에 글로스/용어 범례 필수(이해 방해 방지). 공통(AI·ROI·API·UI·DB·CEO)은 예외.
- **산출물 정책**: → [[kbeauty-html-master-no-pdf]] **PDF/PPTX는 명시 요청 전까지 생성 금지.** HTML 마스터로만 업데이트.
- **git**: → [[github-over-notion-workflow]] commit→push 루프 우선(standing approval). 바이너리는 산출물만 포함(.claude·features·提出物 제외).

---

## 3. 현황 (2026-06-22)

- **🔴→✅ R5 canonical 충돌 해소(2026-06-22, 오너 판정)**: 5수익원 ④ 라벨이 PRODUCT.md(리뷰어 경제) ↔ PROJECT_CONTEXT/응모서(제휴 미디어)로 분열 + 사업개요.md·overview_kr.html 자기모순까지 산재. **오너 확정: ④=제휴 미디어(검증 콘텐츠 신디케이션) / 「리뷰어 경제」=수익원 아닌 데이터 해자(검증 DB 복리·信頼DB)로 재배치**(직접 수익은 ②데이터 라이선스가 포착). 전 레이어 정합: PRODUCT §3-1·README×2·사업개요 표1·9축(KR) + cac2_application ④·②派生→堀注·bm_differentiation 5柱④·adoption_insights 포인터(JP) + overview_kr 레이어다이어그램·9축HTML footer(데모). 보존경계(PROGRESS 이력·archive)는 제외. 데모 오버플로 0·콘솔 0 검증.
- **L2 사업개요 HTML**: 다국적·5수익원(표=누가·무엇 / 5카드=언제·어떻게 전개·확장)·J커브 막대·매출원 정의 테이블·고민별 AI 추천·부부패키지·속마음 통일·인증배지/제휴미디어 구조·**원체험 「한 사람의 후회」(§2)**·**약어 글로스+용어 범례**(IAA·CVR·LTV·CAC·CPA·WTP·CV·LP·B2G) — 완료.
- **L1 데모**: 고민별 AI 추천(monshin_jp, 7고민 incl シミ)·이중 진입(index)·예약 채널 언어별(booking)·부부 동반 예약·설문 가중치 훅 — 구현·검증 완료.
- **L3 응모서**: 다국적 TAM·라이선스/신디케이션·J커브·원체험(§0) 반영.
- **L4 상세**: cac2_04(2층 ROI)·05(다국적·인덱스 해자)·06(다국적 행)·BM차별화(J커브·다국적) 정합.
- **L5 파트너덱 KR/JP (재설계)**: **클리닉 코어 중심으로 정리** — 트래블이지 벤치마킹·성장비전 슬라이드 삭제, 로드맵&운영주체 → **「안심하고 맡길 수 있는 이유」(운영주체 신뢰 + 외국인환자 유치사업자 등록=법적 리스크 검증)** 전환, 코어 흐름이 **제안+제공·비용·기대효과(투자 가치)**로 수렴. 원체험·다국적 시너지 반영. **15→13슬라이드**(§번호·snum·아젠다 정합). 표지 2026-06-17 스탬프.
- **전 서류 정합 감사(2026-06-17)**: 구수치(22-28·1,700억·187億·43.7%·구 ROI 모델·¥1,500-3,000만 트랙) 잔재 0 / KR 본음 잔재 0. README 현행화(다국적·ROI 약2배·J커브 10억엔·원화). 응모서 §6·파트너덱 시장 43.7%→다국적 정정.
- **L6 부속 viz(marketing_strategy_jp·roadmap_vision_jp)**: 구 시장수치(8-12만→약50만 / ¥120-180억→¥450억) 사실 정정. roadmap은 **「적극(상한) 비전」으로 일관 정렬**(¥200万/ROI4배=적극, 상단 배너로 마스터 추천 중간 ¥100万/약2배 명시). marketing PoC KPI는 중간 ¥100万/약2배로 정렬.
- **8팀 전문가 검수(2026-06-17)**: `.claude/agents/` 8종 서브에이전트 + 운영모델([`_handoff/strategy/2026-06-17_expert_team_operating_model.md`]). 병렬 검수 → 오너 종합([`_handoff/strategy/2026-06-17_owner_review_synthesis.md`]). **P0 5건 수정 완료**: ①roadmap B부문→C부문 ②business_case_jp 디링크+폐기배너(구 BM 광고판매·200만/4배 ↔ 마스터 송객성과보수·100만/2배) ③5KPI 동결+정지조건(응모서) ④파트너덱 표지 50/60만 분모정합·JP 환산오기 ⑤법무 「해소/검증완료」→「선제 대응+외부검토 진행」. P1/P2는 미착수.
- **8팀 검수 P1·P2 수정 완료(2026-06-17)**:
  - **P1(신뢰 직격)**: 유령 출처(㈜FoR/Medimee)·J커브 Year3(19억/2억엔)·AI 모델 표기(**Sonnet 4.6 主·Haiku 폴백** 전 레이어)·퍼널 proc 패스스루(monshin→clinics→booking 프리필 검증)·파트너덱 워터마크(초안 v0.1→v1.1).
  - **P2**: framework **v1.4 승격**(待ち時間 2개념 분리)·응모서 데모수 15+ 통일 / 운영계획서 **§3-8 개인정보·§3-9 의료광고 컴플라이언스** 신설 / booking **동의 옵트인 UI**(同意ベース 하드코딩 제거) / review_invite **불만 비공개 CS 패스트레인** / recruit **원체험 훅** / monshin **AI 한계 가시화** / 스킬화 **demo-integrity-check·spec-consistency-audit**.
  - **P2 #1 business_case_jp 전면 재작성 = 보류**(P0 폐기 배너+디링크로 리스크 무력화, 권위본=overview 비즈니스 케이스. 재작성은 중복이라 명시 요청 시만).
- **오너 대시보드 신설(`_owner/`)**: 8팀 검수 진척·개선을 한 곳에서 추적. [README](_owner/README.md)(대시보드·신호등)·[SCORECARD](_owner/SCORECARD.md)(라운드 추이)·`teams/<팀>.md`(원장: 발견→조치→상태 누적)·`reviews/<날짜>_round-N.md`(스냅샷). 매 라운드 = `kbeauty-*` fan-out → 원장 갱신. Round 1(06-17) 기록 완료.
- **부대표(COO) 롤 + 페르소나 2-모드 + 운영 매뉴얼(2026-06-17)**: `kbeauty-deputy`(부대표 서지원) 신설 — 8팀 원장 취합→오너 종합+대시보드 버전 갱신. 9개 에이전트에 **리더/실무자 페르소나 명부 + 2-모드(리더 코칭/실무자 산출) + CoT + Few-shot** 내장. 명칭 「코크핏→오너 대시보드」 변경. **운영 매뉴얼** [`_handoff/strategy/2026-06-17_team_operating_manual.md`](_handoff/strategy/2026-06-17_team_operating_manual.md)(조직도·페르소나 명부·**단축 지시문 사전**·라운드 SOP·버전규칙) + Google Docs 공유본. 단축 지시문: "검수 R{N}"·"{팀} 검수"·"{팀} 실무자 모드로 …"·"부대표 취합"·"대시보드 v{X} 갱신".
- **8팀 검수 Round 2(2026-06-18) + P0·P1·中급 일괄 반영 완료**: 핵심가설 1줄 확정(overview·응모서 고정)·roadmap CVR 적극상한 정렬·법무 과포장 톤다운·설문 N=15 통일·cac2_04 시나리오 정렬·待ち時間 v1.4 erd/workflow 전파·파트너덱 단가레인지+1호proof·CS 미스매치 가드·**전 슬라이드 오버플로 0**(marketing slide4 155→0). 코크핏 v2.0(개발·디자인 🟢). 남은 🟡 2팀=외부대기.
- **김앤장 법무 검토 의뢰 진행 중**: 의뢰서·패키지 작성 완료(`_handoff/legal/`), Google Docs 4종+PDF 2종. **오너가 Docs 공유권한·메일 발송 후 회신 대기** → 회신 시 Round 3.
- **Round 3 고도화 완료(2026-06-18)**: 김앤장 발송(10:46) 후 「고도화 전체 검수」 → 8팀 fan-out → 정합 3건(개발 prompts v1.4·영업 단가·CS proc) + 고도화 전부 반영. 재무(토네이도·코호트·월별현금흐름·J커브 브리지)·전략(핵심가설 측정 프로토콜·해자 타임라인)·법무(감사절차·동의서 골격·금지표현 체크리스트, 회신 대비)·영업(플레이북·파일럿 합의서)·마케팅(모집 캠페인)·디자인(인쇄 color-adjust·aria)·개발(few-shot 엣지). 코크핏 v2.1. **잔여=Phase2 구현 의존만**(IAA 다차원·seed 확장·SVG·측정훅).
- **8팀 벤치마킹 리서치(2026-06-18)**: [`_handoff/benchmark/2026-06-18_8팀_벤치마킹.md`](_handoff/benchmark/2026-06-18_8팀_벤치마킹.md). 실검색 출처 기반. 핵심: ①食べログ 2심 역전→중립성 방어선=「알고리즘 변경 투명·예측가능성」 ②**JP ステマ↔KR 치료경험담 충돌→검증리뷰 성격 규정이 사업 생사 분기점(의뢰서 쟁점 7 추가 권고)** ③강남언니 흑자(2025 752억 역대최고·금감원)·비급여 유권해석=J커브 방어+의료광고 항법 ④90/10=Trustpilot 정렬. 마스터 즉시태스크 M1-M7.
- **벤치마킹 M1-M7 반영 완료**: 의뢰서 **쟁점 7**(ステマ↔치료경험담)·강남언니 흑자/유권해석·감사절차 알고리즘 투명성·단가 월상한·배지 1신호1색·「나쁜 리뷰 비삭제」·파운딩 리뷰어 호명·90/10 Trustpilot 정렬.
- **PoC 착수 = 2-트랙 분리**([`_handoff/PoC_착수_체크리스트.md`]): 🟢트랙A(법무 무관·즉시) vs 🔴트랙B(회신 후·게이트). **트랙A 실행 완료**: A1 IAA 스킬(`iaa-weekly-check`)·A2/A7 검증 파이프 설계([`_handoff/product/검증_파이프_운영_설계.md`])·A3 설문 분석 템플릿·A4 검증 카운터. 트랙A 잔여=사람/외부(calibration 실라벨링·리스트업·모집).
- **Codex 교차벤더 검증 실전 정착(2026-06-19)**: 부대표+8팀(전부 Claude)에 **OpenAI Codex를 교차벤더 외부검증역+보조실행기**로 추가. `AGENTS.md`(Codex 규약·고정사실·REFUTE 스탠스·과거결함 few-shot)·`codex_tasks/verification/`(verify-numbers·demo·spec)·단축지시문(「Codex 검증 {항목}」·「Codex 실행 {태스크}」·「교차검증 R{N}」). 설계 [`_handoff/strategy/2026-06-18_codex_외부검증_설계.md`]. 운영매뉴얼·README 등록. **Codex는 별도 OpenAI CLI(오너가 실행)** — Claude는 핸드오프 아티팩트 생성.
- **framework v1.4 전역 전파 완료(2026-06-19, Codex 교차검증 4회전)**: 첫 실전(verify-spec)에서 Codex가 단일벤더 자기검토 사각(prompts→demo/codex_tasks/scripts→**cac2 응모패키지 누락**)을 매 회전 적발 → R4 `PASS`(살아있는 framework v1.3 기준참조 0). p1-1~3·erd·c-2 SQL(band enum)·README·사업개요·데모·응모패키지 모두 v1.4 정합. **보존 경계**: framework_v1.md 항목 도입이력(v1.3 신설)·erd 변경이력·진화기록·파일명 v1.3 문서·**calibration framework_version(데이터 출처)**는 보존(거짓 정합 방지). 중첩 우발복제 디렉토리(untracked 1,350파일) 제거.
- **재무 정합 완료(2026-06-19, Codex verify-numbers 3회전 → PASS)**: business_plan_5y·execution·marketing이 **구 재무모델**(overview 마스터와 시나리오 **한 단계 어긋남**·광고 판매 BM)에 머물러 있던 것을 전면 재정렬. **보수 ~1배(47만)/중간 100만 약2배/적극 200만 4배**·**LTV/CAC 6.7배**(6,000/900, 구 12.9배·CAC465 정정)·**PoC CVR 3%/30명**(구 4.3%/43명, 4.3%는 적극 라벨 보존)·**광고 매출원→송객 성과보수 재라벨**(중립성 방화벽 정합)·월별 현금흐름표(2026-12=100/47/+53). overview 마스터=권위본 유지.
- **응모 패키지 고도화·재무 정합(2026-06-19, 투트랙)**: 「응모 고도화 + 大森さん 검토」 동시 진행. ① 응모 §0-1·§3·§4·§10-1에 **AI 멀티에이전트 자기참조**(8팀 Claude + Codex 크로스벤더 verify 3종 PASS = C부문 도그푸딩·"AI×AI로 빌드"). ② 응모 본체·별첨04 PoC 수치를 **마스터(보수50/중간100/적극200·약1-2-4배)**로 정합 + J커브 **2층(下限¥1,500-3,000만 ~ 비전 10억엔)** 일관화. **Codex verify-numbers 응모서 확장 2회전 → PASS**(별첨04 ⓐ표/말미 구값 70-200만까지 적발·정합). 大森さん 안건서에 응모+사업화 이중 프레임(§1-1).
- **데모 동선 교차검증 완료(2026-06-19, Codex verify-demo PASS)**: 예약 proc 동선(monshin→clinics→booking→review_invite→receipt) **전구간 PASS** — 과거 결함①(`ウルセラ (HIFU)`↔`ウルセラ` 미스매치) 재발 0, Codex Node VM·헤드리스 Edge 실행검증. 통화 §1 정밀화: 영수증/시술가=**원화 원천 예외**(만ウォン 원본+¥환산 병기), AGENTS.md §1에 예외 규약화. **→ Codex 교차검증 3종(verify-spec·numbers·demo) 전부 PASS·실전 완주**(공통 사각=사본/다중포맷 병존, §4 등록).
- **클리닉 제안 준비(2026-06-19, 中澤さん 피드백 반영)**: 코어메시지 **B(재방문율) 메인 + D(1기생) 서브 확정**([`코어메시지_확정`](_handoff/sales/코어메시지_확정_2026-06-19.md)). 파트너덱 표지 eyebrow에 「속마음 인증 1기생」 주입(오버플로 0). 영업 플레이북에 **a/b 2-스탠스**(a=거절전제「그건 『지금』이죠?」/b=공동성장)·평판 기반 세그 3종(유력/성장/개선의향)·B 정례회 대비(데이터 레포트) 반영. 파일럿 합의서=가설정+CMKR 비용 게이트 명기. 中澤さん 원본 [comms 기록](_handoff/comms/2026-06-19_nakazawa_deck_feedback_jp.md).
- **PoC 린 원칙(2026-06-20·고정)**: PoC는 **결제·로그인/회원가입·고객 개인정보·외부 서비스 의존·복잡한 DB를 회피** — 현 데모(정적 HTML + GAS/Sheets + cost-free)가 본체. 검증 정밀도(IAA·일치율)는 **큐레이터 수동 + 골든셋**으로 측정. 무거운 스택(Supabase·OAuth·결제·OCR·pgvector·RAG·라우터=codex c-1~c-7)은 **전부 Phase 2+ 분리**(PoC에 당기지 않음). 영수증=인증만·이미지 비저장. → 6/22 쟁점3(개인정보)·과금 PoC 단계 선제 회피. 추천안 [`2026-06-20_PoC_린아키텍처_추천안`](_handoff/product/2026-06-20_PoC_린아키텍처_추천안.md).
- **웹 페이지·웹 앱 구현 로드맵(2026-06-20)**: 서비스를 **① 웹 페이지(정적·읽기·SEO)** + **② 웹 앱(동적·쓰기·인터랙션)** 2버전. 경계=읽기(페이지·정적·cost-free)/쓰기·인터랙션(앱·동적). **PoC=웹 페이지(W1-W4: 다국어 랜딩·검증리뷰 열람·SEO=콜드스타트) + 웹 앱 린(정적+GAS·익명)** / **Phase 2=웹 앱 풀(Next.js·Supabase·RAG·결제·OAuth=codex c-1~c-7)**. framework v1.4·데이터 공유로 무중단 확장. 로드맵 [`웹페이지_웹앱_구현로드맵`](_handoff/product/2026-06-20_웹페이지_웹앱_구현로드맵.md).
- **웹 앱 린 — 검증 리뷰 수집 동선 완결(2026-06-20)**: PoC 핵심 KPI(리뷰 500-1,000·일치율) 데이터 파이프 구축. **GAS 백엔드**(`gas-projects/kbeauty-collector/Code.gs`, **git 미관리·디스크 저장**)에 7→**9 type**: `review_invite`(08·초대→예약 전환=SA3 CPA proof Tier1)·`review`(09·11항목 검증 리뷰)+`testReview()`. **클라이언트** [`review_form_jp.html`](demo/review_form_jp.html) 신규 — 11항목 입력 폼(`wait_time`=band·`wait_environment`=L1-L3·体験項目만 任意), `review` POST + localStorage 백업, noindex. [`receipt_proof_jp.html`](demo/receipt_proof_jp.html) 인증 결과에 입력 CTA + res/clinic 인계. **동선**: review_invite→receipt_proof(인증)→**review_form(11항목)**→done→reviews. **린 원칙 정합**: 익명(`ANYONE_ANONYMOUS`)·결제/로그인 0·복잡DB 0(Spreadsheet)·외부의존 0(GAS 미설정시 localStorage). **게이트**: `SPREADSHEET_ID` 실배포·`clasp push`는 오너 수동. 검증: 11키 정합·band/L1 정상·오버플로 0·콘솔 0.
- **웹 페이지 W2-W4 구현 완료(2026-06-20)**: **W2** [`reviews_jp.html`](demo/reviews_jp.html) 신규 — 검증 리뷰 **읽기 전용** 일람 + schema.org `ItemList/Review/Rating` JSON-LD·OGP·canonical·hreflang(본음 5단계·11항목·band enum 정합). **W3** [`clinics_jp.html`](demo/clinics_jp.html) head에 `MedicalClinic` JSON-LD 7건(지역·시술·언어, 평점 미노출=의료광고법, 架空 명시). **W4** 루트 `sitemap.xml`(공개 6페이지 화이트리스트)·`robots.txt` + 내부 민감 6종(business_case·execution_plan·partner_deck_jp/kr·mtg_briefing·marketing_strategy) **noindex**(중립성·법무 검색 제외). 전부 오버플로 0·콘솔 0·JSON-LD 유효 검증. **W4 잔여**=고민 키워드 TOP5(나츠미상 설문 후 메타 갱신). W1·W5는 기존 가동(언어바·Cloudflare Pages).
- **다국어·타깃 확장(2026-06-20)**: 홈(`demo/index.html`)에 **4언어 선택 바**(KR·JP·ZH·EN) 구현 — localStorage + 브라우저 언어 감지·**정적 i18n(린·외부의존 0)**·가로 오버플로 0·콘솔 0 검증. 라우팅: ja(현 데모)·en(v1_en)·ko(overview_kr)·zh(準備中). **한국인 국내 검증 역수요**(바이럴 후 자국 클리닉 검증)를 **확장축**에 추가 — **코어(방한 일본인) 불변**. ZH/KR 완전 데모·브랜딩(真心点评·EN Honne) 확정은 Phase 2/마케팅·법무. 설계 [`다국어_타깃확장`](_handoff/product/2026-06-20_다국어_타깃확장_설계.md).
- **GTM·QA 통합 체계 신설(2026-06-19)**: ① [GTM·유통·확산 플레이북](_handoff/strategy/2026-06-19_GTM_유통_확산_플레이북.md) — 3-sided 콜드스타트(공급 선행)·확산 플라이휠·신디케이션 유통·Phase별 런치. ② [QA 통합체계](_handoff/product/2026-06-19_QA_통합체계.md) — 5레이어(코드·스펙·수치·**AI출력 IAA**·콘텐츠)+릴리스 게이트+회귀, 교차벤더 통합. ③ **CI 워크플로**(`.github/workflows/qa-check.yml`) — 사본 동기화·framework v1.4·통화를 push/PR 자동점검(로컬 검증 통과).
- **8팀 백로그 🟢 전 항목 실행 완료(2026-06-19)**: [백로그](_handoff/strategy/2026-06-19_8팀_다음태스크_백로그.md)의 외부 무관 항목 전부 산출물화 — 영업(SA1 리스트업틀·SA2 a/b콜드스크립트·SA3 CPA proof)·재무(F1 유닛이코노미·F3 J커브감사)·개발(D2 검증운영루틴·D3 `check_doc_sync.sh`)·디자인(DS2 데이터레포트격상·DS3 `cross_vendor_infographic_jp.html`)·마케팅(M2 1期生모집·M3 내러티브일관)·CX(C1·C2 온보딩체크리스트·C3)·전략(S3 사내공유)·법무(L1 슬롯점검·L2 의료광고 셀프점검=단정0). **잔여=🟡(D1 calibration재라벨·F2 데이터의존)·🔴(외부 게이트)**.
- **🚧 大森さん 컨센서스 게이트(신규·외부활동 선행조건)**: 中澤さん 제언 — **「영업 시작 전·정보 공개 전」 大森さん(CMKR) 합의 필수**. 안건서 작성 완료([`omori_consensus_agenda`](_handoff/comms/2026-06-19_omori_consensus_agenda.md), Q-A 메시지·Q-B 타깃·Q-C 비용판단). **오너(신상)가 大森さん께 상담 → 합의 후 덱 마감→법무 확인→영업**. PoC 트랙B(법무)와 같은 레벨 게이트.
- **다음(외부 대기)**: ①김앤장 회신 → 「검수 R4」+트랙B 게이트 해제(슬롯 채우기) ②나츠미 설문 N=15 회수 → 설문 템플릿으로 즉시 처리 ③**大森さん 컨센서스**(오너 액션) → 클리닉 영업·정보공개 게이트 해제. **트랙A·내부 준비는 게이트 무관 계속 가능**.
- **AI 상담사 콜드스타트 설계+MVP-0(2026-06-20)**: 8팀 fan-out 만장일치 — 현 monshin 룰베이스를 **채팅외피+LLM 1콜+가드레일**로, 추천순위는 룰(중립) 유지, 상담로그 GAS 적재=데이터펌프. 통합설계 [`2026-06-20_AI상담사_콜드스타트_통합설계`](_handoff/product/2026-06-20_AI상담사_콜드스타트_통합설계.md). **MVP-0**(신뢰외피·LLM0·정적) 구현: monshin 온보딩 4배지·공감카피·검증꼬리표(오버플로0). 법무 **쟁점9**(AI상담 법적성격) 발표스크립트 S11.5+질문2종. 로드맵 MVP-1(GAS LLM 프록시·내부데모)→Phase2(RAG c-5).
- **BM 벤치마킹+강남언니 금감원 5개년(2026-06-20)**: [`2026-06-20_BM벤치마킹_미용정보검색`](_handoff/strategy/2026-06-20_BM벤치마킹_미용정보검색.md) — 트리뷰(중립표방·172%·17억엔=중립수요 실증·검증부재=차별)·RealSelf(무료+공급측과금 흑자)·강남언니(BM 반면교사·운영 師表). 응모서§3·별첨06 「검증된 중립」 반영. 강남언니 재무 **금감원 1차·5개년**(2021 159억적자→2023 흑자전환→**2025 752억 역대최고**/영업75억) AGENTS canonical·cac2·산재 8곳 통일. **Codex 교차검증 REFUTED 3회전→PASS**. AGENTS §1 **검증 제외 경계**(archive·_owner/reviews 스냅샷=이력보존) 명문화. 추가 출처(2026-06-20): 강남언니 **752=별도/979=연결**(일본법인 137억=일본시장 증빙·혼용금지)·**유죄판례(의료법27조③·2심·쿠폰+수수료=알선)=쟁점1 직접선례**(우리 차별 3요소: 유치사업자등록·외국인·상담무과금) → 의뢰서·발표스크립트 반영. Codex 5회전 누적 PASS.
- **배포 URL 구조 확인(2026-06-20)**: Cloudflare Pages 출력=demo → 공개 URL은 `/demo/` 없는 **clean URL**([[kbeauty-deploy-url-structure]]). W2-W4 canonical·sitemap·robots를 clean URL로 수정(robots/sitemap은 demo/로 이동). survey_jp 교차결함 수정·onepager 신설.
- **법적안정 수익화·OSS·도구스택 리서치(2026-06-20~21)**: ① [`법적안정_수익화_콘텐츠인사이트_브리핑`](_handoff/strategy/2026-06-20_법적안정_수익화_콘텐츠인사이트_브리핑.md) — **송객=법적 급소(강남언니 유죄선례)·데이터층=안전+최대해자**. 응모 §5·의뢰서 쟁점1(1-e)·4-c 반영(법무 회색지대 톤·Codex 통과). ② [`오픈소스_환경맥락_리서치`](_handoff/product/2026-06-20_오픈소스_환경맥락_리서치.md) — **DeepEval(CI L6 게이트 신설)·light-i18n 정합·NeMo가드레일(codex c-8)·LiteLLM/Langfuse/RAGFlow(c-5~7 채용옵션)**. ③ [`1인개발자_도구스택`](_handoff/strategy/2026-06-21_1인개발자_도구스택_벤치마킹_작업계획.md) — 8도구 린 3분류. ④ [`커뮤니티_고민키워드_마이닝`](_handoff/marketing/2026-06-21_커뮤니티_고민키워드_마이닝.md) — 8키워드=11항목 **PMF**·monshin 8확인포인트 반영. **정직성**: 70%/30% 미확인 수치 폐기(canonical 90/70/41 불변).
- **B2B 세일즈 인텔리전스 SaaS 전략세션 + 일본 본사 활용(2026-06-21, 8팀)**: Sansan·Sales Marker형 B2B 전략구조 8팀 세션 — 검증토대(0축)+A자산화·B인텐트·C중립성+크로스보더([`B2B_세일즈_인텔리전스_SaaS_전략세션`](_handoff/strategy/2026-06-21_B2B_세일즈_인텔리전스_SaaS_전략세션.md)). **일본 본사 활용 §4.5** 신설(직원 파일럿=일본인 코어 시드·기술 콜라보·일본 거점=수익채널 다각화·확장 시나리오). **정직성 3중 검증 루프**(각 계층이 다른 결함 적발): 자가검증(⑥ 미합의를 기정사실화→「가설·미협의」 톤다운)→**Codex R1**(① 5,600社=WebFetch 요약 오류→공식 「5,000社以上」 정정)→**오너 피드백**(본사 AWS 실적/고객사 ≠ K-뷰티 B2B 리드=비약 제거, 활용가치=직원시드·생성AI·일본거점·콜라보로 재포커스). 교훈 memory `kbeauty-honsha-not-kbeauty-asset`·`kbeauty-honesty-verification-loop`. 대시보드 v3.0.
- **뼈대 정합·폴더 정리(2026-06-21)**: 8팀 뼈대 검증 → **캐노니컬 분열 5건 통일**(②트리거=필수관문 모델 CLAUDE.md§2 격상·①N=단계화·④타깃 모수·③LTV 유저/클리닉·⑤J커브 ⓐ/ⓑ) → Codex 2R 정정 → 구 시장모델 spec-audit(핵심 정정·부속 「구 추정」 라벨·md_core=스냅샷 보존). **시장규모 증빙 로직**(환자수 KHIDI 1차×객단가 심평원 1차·정부 1인당진료비 부재 인정·범위 2,800~4,100억). **폴더 정리**: 루트 PDF/PPTX→`_artifacts/`(gitignore), 구버전 設計案→`_archive/design_versions/`, 빌드 스크립트→`scripts/`, 提出物=확정 스냅샷 추적. 사업개요 **v1.2**.
- **현재 상태**: 내부 준비(응모·검증·영업·법무·마케팅 자료 + 검증 운영 골격 + AI상담 MVP-0 + OSS 검증 인프라 + B2B 전략구조·본사 활용 시나리오 + 송객 대안 BM A/B/C) 완료. **6/22(월) 17:00 Kim&Chang 법무 미팅**(쟁점 1~11·강남언니 판례 선제 제시)·설문(나츠미상)·회신이 다음 트리거.
- **저장소**: GitHub `shinbuheon-prog/korea-beauty-honne-review` main 반영(최근: `b73c6aa`).

- **정직성 후속(2026-06-21~22)**: 8팀 fan-out — 미확정→확정/완료/달성/実測 오인 표현 전수 정정. legal 「합법 설계」→「준법 지향(외부검토 진행)」(KR/JP·사업개요), finance KPI 「達成」→「目標」·ROI 「4배」→「약 4배 🔮」·순익 「📐전제」. 살아있는 문서 단정 잔재 0.
- **AI 비용 거버넌스(2026-06-22)**: AI 비용 최적화 8원칙(A~H)+단위경제 공식을 운영체제에 매핑. 마스터 [`_handoff/strategy/2026-06-21_ai_cost_governance.md`](§1 공식·§2 매핑·**§3-2 단일 모델 배정표**·§3-3 재가격화 체크리스트·§3-4 비용 대장). 장표 ai_ops_structure_jp §6 신설. `w2_ai_test.py` 모델 파라미터화(`--model`·추정비용). CG-1·4·5·6 완료 / CG-2·3 실측 대기. c-6 §7 도메인 위험 축(성형·법무·수치 승급).

- **🔀 BM 피봇 → AI 도입 ROI 진단·리드 너처링(2026-06-29)**: 김앤장 5리스크(06-22)로 송객 BM 챌린지 → BM 5안 탐색 후 **「AI 도입 ROI 진단(8원칙)·리드 너처링」으로 피봇**(무료 진단 입구로 리드→본업 AWS·생성AI·컨설팅 너처링, 이중목적=창출∩기여, Claude/AWS 세일즈 시너지). 전략문서 [`2026-06-29_사업구조_고도화_AI디지털지원_리드너처링.md`](_handoff/strategy/2026-06-29_사업구조_고도화_AI디지털지원_리드너처링.md). 메모리 [[kbeauty-ai-roi-pivot]].
  - **5팀 검증(R2) = 「게이트 진입 전」**(GO/NO-GO 판정 불가): v2 재설계(§9)가 회계 프레임(①②④ 단독 P&L vs ③ 본업 매출 미계상)은 풀었으나 **3대 실측 0** — ①finance 수익입력 0/6(BEP 미산정·9-6 순환논증) ②marketing 수요 N=0(차별=내부논리 닭-달걀) ③dev 코드자산 0(거버넌스 OS=산문뿐·무료입구 비용캡0). §9-7 R2 종합 반영.
  - **데모 5쌍 구현(전부 KR/JP·noindex·오버플로0·콘솔0)**: 진단 입구(`ai_roi_diagnosis` **v1.1**=비용가드 4종[일일한도·캐시·경량디폴트·고위험승급]+BANT SQL 게이트 → dev③ 부분해소·살아있는 도그푸딩) · 수요검증 LP(`business_lp` Fake-door=헤드라인 A/B/C+측정3지표+유료의향 → marketing② 첫 측정도구) · 깔때기(`business_funnel` **v2**=단독 P&L·핸드오프 0번게이트·엣지 재정의) · 데이터엔진 대시보드(`data_engine_dashboard`·전부 샘플·58% 낙관가정 명시).
  - **남은 게이트(외부 의존)**: 토큰비 실측(`w2_ai_test.py`+ANTHROPIC_API_KEY=**미설정**) · ②구독 ARPA(大森さん·사내) · 실 트래픽 소액 집행(LP 채널). 大森さん 상의=「법무이슈 없으면 계속 고도화하며 응모 준비」로 오너 승인.
  - **데이터엔진 누적 DB 스케치**: [`2026-06-29_데이터엔진_누적DB_스케치.md`](_handoff/product/2026-06-29_데이터엔진_누적DB_스케치.md) — dev③ 「데이터 복리=조건부 미래자산」을 실자산화하는 린 경로(PoC 린원칙 준수·익명집계·k-익명성).

## 4. 열린 이슈

- **산출물 동기화 보류**: PPTX(`_build_overview_pptx.py`)·PDF는 그간 변경 미반영(의도적·요청 시 일괄 재생성). 빌드: `_build_overview_pdf.ps1`(HTML→PDF) / `_build_overview_pptx.py`.
- **3.5h 정보검색**은 자체상정(검증예정) — PoC 설문(나츠미, 목표 N=15·배포 약20)으로 검증 필요. ※라벨링 데이터셋 N=50(framework)과 혼동 금지 — 설문과 별개.
- **나츠미 설문 데이터** 수집 시 monshin 가중치 훅(`survey_proc_weights`)에 주입.
- 프리뷰 스크린샷 렌더러가 종종 타임아웃 → DOM 측정(preview_eval)으로 검증.
- **calibration `framework_version: "v1.3"` 보류**: 정답 라벨(N=10/N=15)이 실제 v1.3 기준 작성 — 텍스트만 v1.4로 바꾸면 거짓 정합. **트랙A N=50 재라벨 시 待ち時間 band enum 반영해 v1.4로 승격**(대상: `scripts/calibration.py`·`w9_curator_iaa.py`·`curator*.html`·`_results/*.json`). Codex 교차검증이 보존 정당으로 확인.
- **⚠️ 사본 병존 사각지대(반복 사각의 원천)**: 같은 콘텐츠가 `demo/docs/*` ↔ `_handoff/strategy/*` 사본 + `.md` ↔ `.html` 다중 포맷으로 병존 → 한쪽만 고치면 정합 깨짐. Codex verify-numbers가 **3회전에 걸쳐** 같은 수치의 다른 포맷/사본 잔재를 적발(단일벤더는 매번 「완료」 오인). **수정 시 반드시 전 사본·전 포맷 동기화 검증**(grep 범위를 한 디렉토리/포맷으로 좁히지 말 것). 대상군: business_plan_5y(md×2)·execution(md×2+html)·marketing(md×2+html).

## 5. 다음 태스크 후보

- 나머지 상세MD(adoption_insights·benchmark·review_invite_flow)는 운영·동선 문서 — 필요 시 보강.
- 고도화 마무리 시점에 PPTX/PDF 일괄 재생성(명시 요청 시).
- 나츠미 설문 결과 → 가중치·후회율 실측 반영.
- **Round 3(외부 트리거 대기)**: ①김앤장 회신 → 쟁점별 적법/회색/위법 + 합법화 설계를 8팀 원장·문서에 반영 ②나츠미 설문 N=15 회수 → monshin 고민정렬·후회율 실측. 단축 지시문 「검수 R3 돌려」 → 「부대표 취합」.

- **AI 비용 거버넌스 실측(키·세션 의존)**: CG-3 `python scripts/w2_ai_test.py --model haiku/sonnet`(ANTHROPIC_API_KEY) → 골든셋 일치율·1件あたりUSD 비교 → 문진 디폴트 모델 확정. CG-2 실세션 토큰 측정 → 비용 대장(§3-4 (B)) 충전. **※ AI ROI 진단 피봇의 ①finance 토큰비 실측과 동일 작업**(분모 확정).

- **AI ROI 피봇 — 게이트 통과 선결 3종(2026-06-29)**: ① 토큰비 실측(위 CG-3·API키 미설정으로 보류) ② Fake-door LP 실 트래픽 소액 집행(채널=DevelopersIO·링크드인·검색 → 수요 신호) ③ ②구독 ARPA/churn 1차 청취(大森さん·사내). 셋 중 ①은 API키만 있으면 즉시. **다음 빌드 후보(내부·게이트 무관)**: 데이터엔진 누적 DB 스케치→린 구현, 깔때기/데모 교차검증(Codex verify), 응모서 본체에 피봇 반영(오너 결정).

---

## 6. 작업 원칙 (반복 적용)

1. 사업개요 변경 = HTML 마스터(overview_kr.html) → md 동기화 → commit/push. PDF/PPTX는 요청 시만.
2. 수치·메시지 변경 시 **§2 정합 규칙**의 모든 레이어에 동기화(누락 점검: 다국적·통화·J커브·5수익원·속마음/本音).
3. 검증: 브라우저 preview_eval로 텍스트·오버플로 확인(스크린샷 타임아웃 시 DOM 측정).
4. 작업 종료 시 이 파일의 §3 현황·§4 이슈·§5 태스크 갱신.

---

## 7. 시스템 아키텍처 & 동작 데모 UI/UX 가이드 (컨텍스트)

### 7.1 아키텍처 스택 (설계 마스터 = 루트 4개 .md)
- **확정 스택**: **Next.js 14(App Router) + Vercel + Supabase(Postgres·Auth·Storage) + AWS Bedrock(Claude Sonnet 4.6 主·Haiku 폴백) + GitHub Actions** (`tech_stack_decision.md`). ※AI 모델 표기 = **Sonnet 4.6 주력(판정·11항목)·Haiku 대량정형 폴백** — 전 레이어(prompts·workflow·codex·tech_stack·에이전트) 동일.
  - 선정 근거: 클메=AWS 프리미어「자기 회사 표준(winner⑦)」·Server Components로 Bedrock 키 노출 0·한일 동시처리 강함·라이선스費 최소(진정성). **현재 Tier3 무비용**(Bedrock 호출 비활성, Phase 2 예산 승인 후 운영).
- **도메인 프레임워크**: `framework_v1.md` — **본음 5단계**(⭐검증本音~⭐PR확정) 운영정의 + **11항목 자동추출**(待機場所質 포함) + 등급별 판별 시그널. 라벨링셋 N=50(P1)→N=200(P3)이 정답 기준.
- **데이터 모델**: `erd_v1.md`(Mermaid v1.3) — 핵심 테이블 + v1.3 신규 `wait_environments`(대기장소 질)·`hashigo_sessions`(여행자 순례), `reviews` 확장.
- **워크플로**: `workflow_v1.md`(Mermaid) — 레뷰어 온보딩→투고→**AI v1 1차→큐레이터 IAA≥80% 더블체크→공개**(「90% 자동·10% 큐레이터 介입」), 큐레이터 캘리브레이션(W5-10), 순례 세션 추적, 클리닉 마스터 待ち時間 자동갱신.
- **데이터 흐름 한 줄**: framework(판정 정의) → workflow(AI→큐레이터 검증 파이프) → erd(검증결과·11항목·대기환경 적재) → 데모 UI(문진→추천→예약→리뷰초대).

### 7.2 동작 데모 페이지 맵 (demo/ 27 HTML · API 0·무비용)
- **유저 동선(핵심)**: `monshin_jp`(고민 문진·7고민) → `clinics_jp`(AI 추천) → `booking_jp`(예약·채널 언어별·부부동반) → `review_invite_jp`(시술후 리뷰 자동초대). 진입 허브 `index.html`(고민·시술명 이중 진입).
- **운영/검증 viz**: `heatmap_jp`(통증·대기 히트맵)·`planner_jp`(순례 플래너)·`monshin_insights_jp`(문진 인사이트).
- **큐레이터**: `curator_jp`·`curator_n15_jp`·`curator_guide_jp`·`curator_program_jp`·`receipt_proof_jp`(영수증 출자 증명).
- **제안/응모 덱**: `overview_kr`(사업개요 마스터)·`partner_deck_kr`/`partner_deck_jp`·`business_case_jp`·`ai_contest_infographic_jp`.
- **내부·관계자 viz(L6)**: `marketing_strategy_jp`·`roadmap_vision_jp`·`execution_plan_jp`·`features_update_jp`·`mtg_briefing_jp`·`recruit_jp`·`survey_jp`.
- **초기판**: `v1_jp`·`v1_en`(i18n 데모).

### 7.3 디자인 시스템 / UI·UX 규칙
- **테마(공통 CSS 변수)**: `--mint #0fb697`(브랜드) × `--charcoal #1a2a33`(본문) × `--gold #c8941a`(강조) + red/blue 보조. `font-feature-settings:"palt"`, Noto Sans JP/KR.
- **2종 레이아웃**:
  - **슬라이드형**(`.slide` 고정 **1280×720**·`@media print @page`) = 덱/인포그래픽 7종(partner_deck·marketing_strategy·ai_contest_infographic 등). → **오버플로 필수 검증**.
  - **스크롤형**(`.container`/`.hero`·max-width 1080/820) = overview_kr·roadmap_vision 등 1-pager. → 세로 오버플로 개념 없음(per-element 측정).
- **통화 표기**: KR판=**원화 우선**+엔화「N만엔」(¥기호 금지) / JP판=¥. 환산 1엔≈9.5원. 시장규모=한국 원화. (→ [[kbeauty-currency-version-strategy]])
- **브랜딩**: KR=**속마음** / JP=**本音(ホンネ)** (한 문서 내 혼용 금지).
- **검증 루틴**(preview_eval): `fetch(url+'?v='+Date.now())` 캐시버스팅 → 슬라이드형은 `scrollHeight>clientHeight+2 || scrollWidth>clientWidth+2`로 오버플로, 스크롤형은 마지막 자식 `getBoundingClientRect()` per-element. 스크린샷 렌더러 타임아웃 잦음 → DOM 측정 우선.
- **알려진 미해결 UI**: `marketing_strategy_jp` 슬라이드 4(AARRR 퍼널, 세로 +155px)·6(+7px) 기존 오버플로 — 오늘 정합작업 무관, 레이아웃 리워크 필요(L6 부속, 후순위).
