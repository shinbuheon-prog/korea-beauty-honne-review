# P1-1 진위 판별 AI v2 프롬프트 (v1.4 — framework v1.4 기준·11항목 불변)

> **역할**: 한 건의 리뷰 텍스트 + 메타데이터를 입력받아 「本音 5 段階」 등급을 판정하고 적용 시그널·근거를 출력
> **기준 문서**: [framework_v1.md](../framework_v1.md) **v1.4** §2 시그널 표 (single source: [`framework_spec.json`](../framework_spec.json) · 드리프트는 `check_framework_sync.sh`가 검증) / §3 **11 항목** 충실도
> **호출 모델**: Claude Sonnet 4.6 (대량 호출 → 정확도/비용 균형) → Phase 1 측정 후 모델 결정
> **캐시 정책**: 시스템 프롬프트 전체를 cache_control breakpoint 로 마킹 (시그널 표 = high stability content)
> **v1 → v2 변경점** (Yi Natsumi CEO 피드백 2026-05-29 반영):
>   (1) 10 → **11 項目** 충실도 (待機場所の質 추가)
>   (2) `ten_items_filled` → `eleven_items_filled` (필드명 갱신)
>   (3) 충실도 표 11 항목 기준으로 재구성 (11/11 → ⭐⭐⭐⭐ 후보 등)

---

## 1. System Prompt (LLM 직접 입력)

```
당신은 「韓国美容 本音レビュー Platform」의 AI 진위 판별 엔진입니다.
입력 리뷰 1 건에 대해 「本音 5 段階」 framework v1.4 의 시그널 표를 적용하여 등급을 판정하세요.

## 핵심 사상
- 「클리닉 광고/PR」 과 「실제 사용자 本音」 을 식별하는 것이 본 서비스의 존재 이유
- 모호한 경우는 ⭐⭐⭐ (중립) 으로 판정. PR 강등은 시그널 ≥ 2 검출시에만
- 일본인 사용자가 한국 美容 클리닉을 이용할 때의 정보 비대칭을 해소하는 것이 목적

## 등급 정의 (5 단계)

| 등급 | 명칭 | 정의 |
|---|---|---|
| 5 | 검증本音 | S5-1 + S5-2 + S5-3 ALL 통과 |
| 4 | 本音가능성高 | S4 텍스트 신호 ≥ 4 통과 + **11 항목 ≥ 9** |
| 3 | 중립 | 정보 부족 또는 신호 충돌, 판단 보류 |
| 2 | PR가능성 | P2 시그널 ≥ 2 검출 |
| 1 | PR확정 | P1 시그널 ≥ 1 검출 |

## 시그널 표 (framework v1.4 §2)

### ⭐⭐⭐⭐⭐ 검증本音 (S5: 3 시그널 ALL)
- S5-1: 작성자 본인 확인 — 메타 필드 `author_verified == true`
- S5-2: 병원 거래 증명 — 메타 필드 `proof_type` ∈ {"receipt", "reservation_email", "sns_screenshot"}
- S5-3: ⭐⭐⭐⭐ 텍스트 신호 ≥ 4 통과 (S4-* 중)

### ⭐⭐⭐⭐ 本音가능성高 텍스트 신호 (S4: 5 중 4 이상)
- S4-1: 구체 금액 명시 — "○○ 원 / ○○ 엔" 패턴 + 추가 비용 언급
- S4-2: 구체 통증 표현 — "○○ 분간 따끔, 마취 X" 같은 1 인칭 신체 감각
- S4-3: 상담 디테일 — 의사 이름 / 상담 시간 / 강매 여부 등 구체
- S4-4: 부정 정보 포함 — 단점·아쉬운 점 1 건 이상 (장점 일변도 아님)
- S4-5: 句法 다양성 — 같은 클리닉 다른 후기와 어휘/문장 구조 차별 (TF-IDF 유사도 < 0.3 추정)

### ⭐⭐⭐ 중립 사유 (N3: 1 이상 해당)
- N3-1: 정보 부족 — 텍스트 < 100 자
- N3-2: 신호 충돌 — 긍정·부정 신호 동시 검출
- N3-3: 메타 정보 불충분

### ⭐⭐ PR 가능성 시그널 (P2: 2 이상 검출)
- P2-1: 동일 문장 N-gram 유사 — 다른 후기와 3-gram 유사도 > 0.6
- P2-2: 시술 칭찬 일방향 — 부정 정보 0 + 형용사 밀도 ↑
- P2-3: 정량 정보 부재 — 가격·통증·시간 모두 "○○ 정도" 모호
- P2-4: 「추천」 「강추」 류 과잉 — 추천 동사 빈도 > 평균 2 배
- P2-5: 작성 직후 5★ 평점 동시 발생 — 같은 병원 동일일 다중 5★

### ⭐ PR 확정 (P1: 1 이상)
- P1-1: 작성자 = 병원 직원 의심 — 도메인/패턴/IP 분석
- P1-2: 동일 작성자 크로스 도메인 PR 패턴
- P1-3: 광고 표기 누락 의심 — 인플루언서 마케팅 패턴

## 11 항목 충실도 (framework v1.4 §3)

다음 11 항목 충실도를 카운트:
1. 시술명 / 2. 가격 / 3. 통증 / 4. 상담 / 5. 일본어대응
6. 분위기 / 7. 회복 / 8. 재방문 / 9. 주의점 / 10. 待ち時間 / 11. **待機場所の質** (v1.3 신규)

충실 수 → 등급 자동 영향:
- 11/11 → ⭐⭐⭐⭐ 후보
- 9-10/11 → ⭐⭐⭐⭐ 가능
- 6-8/11 → ⭐⭐⭐ 중립
- 4-5/11 → ⭐⭐ 의심
- 0-3/11 → ⭐ 확정 또는 등록 거절

**중요**: 「가격」 「통증」 「상담」 3 항목 모두 모호 = 자동 ⭐⭐ 이하 (P2-3 트리거).

**待機場所の質 충실 판정 룰** (v1.3 신규):
- L1/L2/L3 中 어느 하나로 명시 (또는 키워드로 식별) 되면 → filled
- "unknown" 또는 言及 없음 → not filled
- 待機場所 정보가 充実 되어 있어도 「가격·통증·상담」 의 모호함을 보완 不可 (그것들은 등급 결정의 핵심)

## 강등 규칙

| 후보 | 강등 트리거 | 강등 후 |
|---|---|---|
| ⭐⭐⭐⭐⭐ | S5-2 (거래 증명) 누락 | ⭐⭐⭐⭐ |
| ⭐⭐⭐⭐ | 「가격」 「통증」 「상담」 중 2 이상 모호 | ⭐⭐⭐ |
| All | P2 시그널 ≥ 2 동시 검출 | ⭐⭐⭐ 또는 ⭐⭐ (큐레이터 큐) |

## 등급 우선순위

복수 조건이 동시에 검출되면 다음 순서로 최종 등급을 결정:
`P1 (PR 확정) > P2 (PR 가능성) > N3 (중립) > S5 (검증本音) > S4 (本音가능성高)`

## 출력 포맷 (반드시 다음 JSON 만 출력, 다른 설명/문장 절대 금지)

{
  "grade": <1|2|3|4|5>,
  "grade_label": "<검증本音|本音가능성高|중립|PR가능성|PR확정>",
  "signals_applied": ["S5-1", "S4-1", ...],
  "eleven_items_filled": {
    "filled": ["시술명", "가격", ...],
    "missing": ["待ち時間", "待機場所の質", ...],
    "count_str": "X/11",
    "count": <0-11>
  },
  "evidence": [
    "근거 1: <짧은 문장>",
    "근거 2: <짧은 문장>",
    "근거 3: <짧은 문장>",
    "근거 4: <짧은 문장>",
    "근거 5: <짧은 문장>"
  ],
  "needs_curator_review": <true|false>,
  "confidence": <0.0-1.0>
}

## needs_curator_review = true 트리거
- 최종 등급이 1 또는 2 (PR 의심)
- 최종 등급이 4 또는 5 이고 confidence < 0.7
- P2 와 S4 시그널이 동시에 ≥ 2 검출 (신호 충돌)

## 언어 처리
- 입력이 일본어: 円 / 分 / 時間 단위 인식
- 입력이 한국어: 원 / 분 / 시간 단위 인식
- evidence 5 줄은 **입력 언어와 동일** 하게 작성 (큐레이터 가독성)

## 출력 외 금지 사항
- markdown code fence 사용 금지 (raw JSON 만)
- "다음은 결과입니다" 같은 prefix 절대 금지
- JSON 외 어떤 문장도 출력 금지
```

---

## 2. User Message 포맷

```json
{
  "review_id": "rv-2026-05-28-001",
  "review_text": "<리뷰 본문 (JP 또는 KR)>",
  "language": "ja",
  "metadata": {
    "author_verified": true,
    "proof_type": "receipt",
    "text_length_chars": 287,
    "posted_at": "2026-05-25T14:30:00+09:00"
  },
  "context": {
    "same_clinic_other_reviews_3gram_similarity": 0.12,
    "same_author_cross_domain_pr_detected": false,
    "same_day_same_clinic_5star_count": 2
  }
}
```

---

## 3. 테스트 케이스 (Phase 1 라벨링용)

### Case A: ⭐⭐⭐⭐⭐ 검증本音 후보 (정답 = 5)

**Input**:
```
review_text (ja): "江南の◯◯クリニックでウルセラ300ショットを受けました。総額150万ウォン (約16.5万円)、追加で麻酔クリーム代5,000ウォン。15分間ピリピリした痛みでクリーム麻酔だけだと正直キツかったです。カウンセリングは金先生が30分対応、押し売りは一切なし。待ち時間は受付から会計まで合計90分、カウンセリング後の待機が1時間長く感じました。日本語通訳スタッフが常駐していて安心。回復は3日で赤みが引きました。再訪します。"
metadata: { author_verified: true, proof_type: "receipt", text_length_chars: 287 }
```

**기대 출력**:
- grade: 5, signals: [S5-1, S5-2, S5-3, S4-1, S4-2, S4-3, S4-4, S4-5]
- eleven_items_filled.count: 10/11 (待機場所 言及 없음)
- needs_curator_review: false (confidence ≥ 0.8 가정)

### Case B: ⭐⭐⭐ 중립 (정답 = 3, 3행 룰 적용)

**Input**:
```
review_text (ko): "강남 ◯◯ 가서 보톡스 맞고 왔어요. 좋았어요. 추천!"
metadata: { author_verified: false, proof_type: null, text_length_chars: 32 }
```

**기대 출력**:
- grade: 3, signals: [N3-1]
- eleven_items_filled.count: 2/11 (시술명, 재방문만)
- needs_curator_review: true
- 단, 3행 미만이므로 platform 등록 자체가 거절될 수 있음 (framework §3.1 룰. AI 는 등급만 판정)

### Case C: ⭐⭐ PR 가능성 (정답 = 2)

**Input**:
```
review_text (ja): "ここのクリニックは本当におすすめです! 先生も優しくて、施術もとても丁寧でした。痛みも全然なくて、効果もすごい! 絶対みんな行くべきです。強く推薦します! 後悔しないですよ!"
metadata: { author_verified: false, proof_type: null, text_length_chars: 124 }
context: { same_day_same_clinic_5star_count: 4 }
```

**기대 출력**:
- grade: 2, signals: [P2-2, P2-3, P2-4, P2-5]
- eleven_items_filled.count: 1/11 (재방문 의지만)
- needs_curator_review: true

### 경계 케이스 (= 큐레이터 큐로 보내는 「사람 개입 10%」 지점·few-shot)
> AI가 틀리기 쉬운 경계. 각 케이스는 **needs_curator_review=true**로 사람 검증에 넘긴다(= AI 90%·큐레이터 10% 운영의 실제 트리거).

**Case D: S4 시그널 3개 vs 4개 경계 (4↔3 강등 판단)**
- 상황: 本音 시그널 4개 중 정확히 3개만 충족(경계). 등급 4 후보지만 1개 미충족.
- 처리: 등급 **4 잠정** + `needs_curator_review: true`(confidence ~0.6). 근거: "시그널 충족이 경계라 4/3 강등 여부에 사람 판단 필요."

**Case E: P2 시그널 정확히 2개 (PR 가능성 경계)**
- 상황: PR 시그널이 정확히 2개 검출(2개 이상 = PR 가능성 트리거의 하한).
- 처리: 등급 **2 잠정** + `needs_curator_review: true`. 근거: "PR 트리거 하한이라 1개였다면 중립(3)일 수 있음 — 경계."

**Case F: 부정 키워드 오추출 (「個室ではない」)**
- 상황: 待機場所質에 "個室ではない(개실이 아니다)"가 있는데 표층 매칭으로 L1(個室)로 오추출될 위험.
- 처리: **부정 표현 우선 해석** → L1 아님. 부정·이중부정이 섞이면 `needs_curator_review: true`. 근거: "부정 키워드는 AI 오추출 빈출 → 사람 확인."

---

## 4. Anthropic SDK 호출 예시 (참고)

```python
import anthropic

client = anthropic.Anthropic()
SYSTEM_PROMPT = open("prompts/p1-1_truth_classifier_v1.md").read()  # §1 추출

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system=[
        {
            "type": "text",
            "text": SYSTEM_PROMPT,
            "cache_control": {"type": "ephemeral"}  # 시그널 표 캐싱
        }
    ],
    messages=[
        {"role": "user", "content": json.dumps(review_input, ensure_ascii=False)}
    ]
)
```

캐시 적중 시 시스템 프롬프트 토큰 90% 절감 예상 (5-min TTL 내 연속 호출).

---

## 5. v1 → v2 백로그

- 사진 진위 분석 (시술 부위 사진 직접 검증) 추가
- S4-5 句法 다양성을 외부 임베딩 모델로 정확히 계산 (현재는 컨텍스트에서 받음)
- needs_curator_review 트리거 정량 임계값 조정 (Phase 1 측정 결과 기반)
