# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---- 색상 ----
MINT800=RGBColor(0x3D,0x8B,0x72); MINT600=RGBColor(0x5B,0xB8,0x9A); MINT400=RGBColor(0x7F,0xCF,0xB1)
MINT200=RGBColor(0xB8,0xE0,0xCE); MINT100=RGBColor(0xDD,0xF1,0xE5); MINT50=RGBColor(0xF0,0xF9,0xF4)
CH900=RGBColor(0x1F,0x2A,0x30); CH700=RGBColor(0x36,0x45,0x4F); CH500=RGBColor(0x5A,0x6B,0x75)
GOLD=RGBColor(0xD9,0xA4,0x41); GOLDL=RGBColor(0xFE,0xF8,0xE7); GOLDD=RGBColor(0xB8,0x88,0x1A)
RED=RGBColor(0xC4,0x45,0x36); REDL=RGBColor(0xFC,0xEF,0xED); WHITE=RGBColor(0xFF,0xFF,0xFF); GRAY=RGBColor(0xF4,0xF3,0xEE)
FONT="맑은 고딕"

prs=Presentation()
prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
BLANK=prs.slide_layouts[6]
SW=13.333; SH=7.5

def slide():
    return prs.slides.add_slide(BLANK)

def rect(s,x,y,w,h,fill=None,line=None,line_w=1.0,round=False,shadow=False):
    shp=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if round else MSO_SHAPE.RECTANGLE,
                           Inches(x),Inches(y),Inches(w),Inches(h))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb=fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb=line; shp.line.width=Pt(line_w)
    shp.shadow.inherit=False
    return shp

def txt(s,x,y,w,h,runs,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,space=None):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame
    tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=Inches(0.05); tf.margin_right=Inches(0.05); tf.margin_top=0; tf.margin_bottom=0
    first=True
    for line in runs:
        p=tf.paragraphs[0] if first else tf.add_paragraph()
        first=False; p.alignment=align
        if space is not None: p.space_after=Pt(space)
        for (t,sz,color,bold) in line:
            r=p.add_run(); r.text=t; r.font.size=Pt(sz); r.font.color.rgb=color
            r.font.bold=bold; r.font.name=FONT
    return tb

def header(s,num,title,accent=MINT600):
    rect(s,0,0,SW,1.15,fill=WHITE)
    rect(s,0,1.15,SW,0.06,fill=accent)
    # number circle
    c=s.shapes.add_shape(MSO_SHAPE.OVAL,Inches(0.55),Inches(0.30),Inches(0.62),Inches(0.62))
    c.fill.solid(); c.fill.fore_color.rgb=accent; c.line.fill.background(); c.shadow.inherit=False
    ctf=c.text_frame; ctf.word_wrap=False; p=ctf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=num; r.font.size=Pt(22); r.font.bold=True; r.font.color.rgb=WHITE; r.font.name=FONT
    txt(s,1.4,0.30,SW-1.8,0.62,[[(title,25,CH900,True)]],anchor=MSO_ANCHOR.MIDDLE)

def card(s,x,y,w,h,head,body,hc=CH900,bc=CH500,fill=MINT50,line=MINT100,hsz=15,bsz=12.5):
    rect(s,x,y,w,h,fill=fill,line=line,line_w=1.5,round=True)
    runs=[[(head,hsz,hc,True)]]
    for b in body: runs.append([(b,bsz,bc,False)])
    txt(s,x+0.22,y+0.18,w-0.44,h-0.36,runs,space=4)

# ============ S1 표지 ============
s=slide()
rect(s,0,0,SW,SH,fill=MINT50)
rect(s,0,0,SW,0.18,fill=MINT600)
rect(s,0,SH-0.18,SW,0.18,fill=MINT400)
txt(s,0.9,0.7,SW-1.8,0.5,[[("클래스메소드코리아 신규사업 · 제2회 Classmethod AI Contest C부문(창출)",14,MINT800,True)]])
txt(s,0.9,1.5,SW-1.8,1.9,[
  [("K-Beauty 속마음 리뷰",46,CH900,True)],
  [("韓国美容 本音(ホンネ)レビュー",26,MINT800,True)],
])
txt(s,0.9,3.5,SW-2.2,1.3,[
  [("AI가 광고성 리뷰(PR)와 진짜 후기(속마음)를 검증하고, 대기시간·통증·11항목까지",18,CH700,False)],
  [("구조화해 방한 일본인의 ",18,CH700,False),("「후회 없는 시술」",18,MINT800,True),("을 만드는 신뢰 큐레이션 플랫폼.",18,CH700,False)],
])
# KPI 박스 3개
kpis=[("약 60만명","일본인 미용환자/년 (2025·+36%)"),("약 4,100억원","일본인 미용시장/년 (2025·진료과별)"),("약 90%","미용의료 「후회·실패」 (외부조사)")]
bx=0.9; bw=3.7; gap=0.45
for i,(n,l) in enumerate(kpis):
    x=bx+i*(bw+gap)
    rect(s,x,5.2,bw,1.4,fill=WHITE,line=MINT200 if False else MINT100,line_w=1.5,round=True)
    col=RED if i==2 else MINT800
    txt(s,x+0.1,5.4,bw-0.2,0.7,[[(n,26,col,True)]],align=PP_ALIGN.CENTER)
    txt(s,x+0.1,6.1,bw-0.2,0.45,[[(l,11.5,CH500,True)]],align=PP_ALIGN.CENTER)
txt(s,0.9,SH-0.65,SW-1.8,0.4,[[("신부헌 (Shin Buheon) · 클래스메소드코리아 · shin.buheon@classmethod.kr  |  시장: 보건복지부·KHIDI 2025 / 문체부 2026 Q1",10.5,CH500,False)]])

# ============ S2 한눈에 (5단계) ============
s=slide()
header(s,"·","한눈에 — 배경 → 문제 → 솔루션 → 비즈니스 → 확장")
steps=[
 ("① 배경","외국인환자 200만 시대\n+ 일본인 미용 핵심","외국인환자 117만('24)→201만('25)\n일본 60만(+36%)·성형외과 1위",MINT600),
 ("② 문제","「신뢰의 공백」","미용의료 후회 약 90%(외부)\n선택실패 70% · 후기 41% 광고위장",RED),
 ("③ 솔루션","AI 본음 검증\n인프라","5단계 판정 + IAA≥80%\n11항목 + 통증지표",MINT600),
 ("④ 비즈니스","「리뷰 아닌\n검증을 판다」","5층 BM + 중립성 방화벽\n성과보수 + 인증 라이선스",GOLDD),
 ("⑤ 확장","K-뷰티 전반\n신뢰 인프라","한방·웰니스·메이크·네일\n언어 · B2G · API",MINT800),
]
n=len(steps); cw=2.28; gap=0.13; startx=(SW-(cw*n+gap*(n-1)))/2; cy=1.9; ch=3.6
for i,(tag,title,body,col) in enumerate(steps):
    x=startx+i*(cw+gap)
    rect(s,x,cy,cw,ch,fill=WHITE,line=col,line_w=2.0,round=True)
    rect(s,x,cy,cw,0.62,fill=col,round=False)
    txt(s,x+0.12,cy+0.06,cw-0.24,0.5,[[(tag,15,WHITE,True)]],align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
    txt(s,x+0.14,cy+0.78,cw-0.28,1.1,[[(l,14.5,CH900,True)] for l in [title]],align=PP_ALIGN.CENTER)
    txt(s,x+0.14,cy+1.95,cw-0.28,1.5,[[(b,11.5,CH500,False)] for b in [body]],align=PP_ALIGN.CENTER)
    if i<n-1:
        txt(s,x+cw-0.02,cy+1.3,0.2,0.5,[[("→",18,col,True)]],align=PP_ALIGN.CENTER)
txt(s,startx,cy+ch+0.25,cw*n+gap*(n-1),0.6,
    [[("시장규모 약 4,100억원/년 — 피부 약40만명×약30만원 + 성형 약10만명×약300만원 (진료과별 분리 추정)",13,MINT800,True)]],align=PP_ALIGN.CENTER)

# ============ S3 배경 ============
s=slide()
header(s,"1","배경 — 왜 지금인가",MINT600)
cards=[
 ("🌏 역대 최대 방한 수요",["2026 Q1 방한 외국인 476만명 (역대 최대)","방한 일본인 94만명 (+20.2%, 문체부)"]),
 ("🇯🇵 외국인환자 200만 시대",["2024 117만명 → 2025 201만명 (누적 706만)","일본 60만명 (2위·+36%)·성형외과 국가별 1위"]),
 ("💉 일본인은 「미용」에 집중",["피부+성형 = 약 50만명 (83%·2024 84%)","성형외과는 일본인이 국가별 1위 유지"]),
 ("✅ 이미 검증된 수익 시장",["강남언니 일본사업 흑자전환","2023 매출 417억 → 돈이 되는 시장"]),
]
cw=5.9; chh=1.9; gx=0.55; gy=0.35; x0=0.55; y0=1.6
for i,(h,b) in enumerate(cards):
    x=x0+(i%2)*(cw+gx); y=y0+(i//2)*(chh+gy)
    card(s,x,y,cw,chh,h,b,hsz=16,bsz=13)
txt(s,0.55,y0+2*(chh+gy)+0.05,SW-1.1,0.5,
    [[("핵심: 「외국인환자 200만 시대」의 중심에 ",13,CH700,False),("일본인 미용 수요",13,MINT800,True),("가 있고 — 전체 1위는 중국이지만 미용(피부·성형)의 핵심은 일본인.",13,CH700,False)]])

# ============ S4 문제 ============
s=slide()
header(s,"2","문제 — 「신뢰의 공백」이 방치돼 있다",RED)
k=[("약 90%","미용의료 「후회·실패」 (외부)"),("약 70%","그 중 「클리닉 선택」 실패 (외부)"),("41%","인플루언서 「광고 은폐 의뢰」 (외부)")]
bw=3.95; gap=0.3; x0=0.55
for i,(n,l) in enumerate(k):
    x=x0+i*(bw+gap)
    rect(s,x,1.55,bw,1.25,fill=REDL,line=RED,line_w=1.5,round=True)
    txt(s,x+0.1,1.7,bw-0.2,0.6,[[(n,28,RED,True)]],align=PP_ALIGN.CENTER)
    txt(s,x+0.1,2.35,bw-0.2,0.4,[[(l,12.5,CH700,True)]],align=PP_ALIGN.CENTER)
card(s,0.55,3.05,5.9,1.55,"📉 왜 생기나 — 정보의 비대칭",
     ["인플루언서 게시물 95%+가 PR/협찬 표기 없음","포털·앱 광고는 「순위 = 돈」으로 인지 확산","대기시간·통증·일본어 대응 정보가 어디에도 구조화 안 됨"],fill=GRAY,line=MINT100,bsz=12.5)
card(s,6.85,3.05,5.9,1.55,"🔁 클리닉의 함정 — 「소모형 집객」",
     ["광고로 일회성 고객 유입 → 기대와 다름 → 후회","재방문·소개 없음 → 신규 유입에 영원히 의존","잘될수록 부정 바이럴 1건의 타격이 커짐"],fill=GRAY,line=MINT100,bsz=12.5)
txt(s,0.55,4.8,SW-1.1,0.5,
    [[("소비자는 「믿을 정보」가 없고, 클리닉은 「다시 오는 고객」이 없다 — 둘 다 잃는 구조.",14,RED,True)]],align=PP_ALIGN.CENTER)
txt(s,0.55,5.45,SW-1.1,0.4,
    [[("출처: ㈜FoR/Medimee 「美容医療の選び方·失敗実態調査」(N=100, 2026.03) · 消費者庁 ステルスマーケティングに関する検討会 参考資料(LIDDELL, N=300, 2022)",10,CH500,False)]],align=PP_ALIGN.CENTER)

# ============ S5 솔루션 ============
s=slide()
header(s,"3","솔루션 — AI 본음 검증 인프라",MINT600)
txt(s,0.55,1.45,SW-1.1,0.5,[[("우리가 파는 것은 기능이 아니라 ",14,CH700,False),("「검증 정밀도」 그 자체",14,MINT800,True),(" — AI 5단계 + 큐레이터 2명 IAA ≥ 80% 더블체크.",14,CH700,False)]])
sol=[
 ("⭐ 본음 5단계 판정",["검증본음 ⭐⭐⭐⭐⭐ ~ PR확정 ⭐","AI 1차 → 큐레이터 IAA≥80% 더블체크"]),
 ("📋 11항목 구조화",["시술·가격·통증·상담·일본어·회복·재방문…","+ 대기시간·대기장소 질 (전 항목 원문 인용)"]),
 ("🔥 통증종합지표 (업계 유일)",["대기시간 × 대기장소 질(개실/대부방/로비)","= 체감 대기 통증을 수치화"]),
 ("✈️ 클리닉 순례 플래너",["1일 2-3곳 연속방문의 누적 부하 시뮬레이션","일본인 특유의 「클리닉 순례」 대응"]),
]
cw=5.9; chh=1.55; gx=0.55; gy=0.3; x0=0.55; y0=2.05
for i,(h,b) in enumerate(sol):
    x=x0+(i%2)*(cw+gx); y=y0+(i//2)*(chh+gy)
    card(s,x,y,cw,chh,h,b,hsz=15,bsz=12.5)
# 동선
fy=y0+2*(chh+gy)+0.0
rect(s,0.55,fy,SW-1.1,0.7,fill=MINT800,round=True)
txt(s,0.7,fy,SW-1.4,0.7,[[("유저 동선:  고민 문진  →  AI 추천  →  11항목 검증 확인  →  예약   (Trust-before-Convert)",14.5,WHITE,True)]],align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)

# ============ S6 비즈니스 ============
s=slide()
header(s,"4","비즈니스 모델 — 「리뷰가 아니라 검증을 판다」",GOLDD)
# 5층
layers=[("①","본음인증 B2B SaaS"),("②","데이터 라이선스"),("③","송객·예약 수수료"),("④","리뷰어 경제"),("⑤","B2C 구독")]
n=5; cw=2.35; gap=0.12; x0=(SW-(cw*n+gap*(n-1)))/2; ly=1.55
for i,(num,t) in enumerate(layers):
    x=x0+i*(cw+gap)
    rect(s,x,ly,cw,0.95,fill=MINT50,line=MINT400,line_w=1.5,round=True)
    txt(s,x+0.1,ly+0.1,cw-0.2,0.35,[[(num+" "+t,13.5,MINT800,True)]],align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
txt(s,x0,ly+0.62,cw*n+gap*(n-1),0.35,[[("광고 순위는 일절 팔지 않는다 (중립성)",11.5,CH500,True)]],align=PP_ALIGN.CENTER)
feats=[
 ("🛡️ 중립성 방화벽 = 모방장벽",["광고는 평가·순위에 일절 무영향(食べ로그 공정위 사례)","대형사는 광고순위 매출 의존 → 따라하면 자기 붕괴"]),
 ("💰 성과보수 + 인증 라이선스",["상담 무료, 내원 시에만 과금(도입장벽↓)","본음 인증 배지 = 광고·LP 게재권 희소 라이선스"]),
 ("💎 「美容版 Sansan」 + 중립성",["Sansan: 명함(만남)→인맥 데이터 자산(1조엔)","본음: 입소문(신뢰)→「신뢰 데이터베이스」 자산화"]),
]
cw2=4.0; gx=0.25; x0b=0.55; yb=2.95; hh=1.7
for i,(h,b) in enumerate(feats):
    x=x0b+i*(cw2+gx)
    card(s,x,yb,cw2,hh,h,b,fill=GOLDL,line=GOLD,hc=GOLDD,bsz=11.5,hsz=14)
txt(s,0.55,yb+hh+0.2,SW-1.1,0.5,
    [[("신뢰와 수익이 같은 방향 — 스케일해도 신뢰가 깎이지 않는다 (광고 모델과 정반대).",14,GOLDD,True)]],align=PP_ALIGN.CENTER)

# ============ S7 확장 ============
s=slide()
header(s,"5","확장 — 「리스트 차이」로 넓어지는 신뢰 인프라",MINT800)
txt(s,0.55,1.45,SW-1.1,0.45,[[("검증 프레임워크(AI 5단계 + IAA)는 그대로, ",13.5,CH700,False),("대상 리스트만 교체",13.5,MINT800,True),("하면 인접 영역으로 확장.",13.5,CH700,False)]])
# 카테고리 3단계
cats=[("1️⃣ 핵심 — 검증된 의료","피부과 · 성형외과\n일본인 각 43.7% 국가별 1위",MINT400),
      ("2️⃣ 웰니스 · 헬스케어","한방(일본 78.8% 압도적 1위)\n건강검진 · 웰니스 · 헬스케어",MINT600),
      ("3️⃣ 비의료 뷰티","메이크업 · 네일 아트\n의료법 부담↓ → 뷰티샵까지",GOLD)]
n=3; cw=3.95; gap=0.3; x0=0.55; cy=2.0; ch=1.85
for i,(h,b,col) in enumerate(cats):
    x=x0+i*(cw+gap)
    rect(s,x,cy,cw,ch,fill=WHITE,line=col,line_w=2.0,round=True)
    txt(s,x+0.2,cy+0.18,cw-0.4,0.5,[[(h,15,CH900,True)]])
    txt(s,x+0.2,cy+0.75,cw-0.4,1.0,[[(b,12.5,CH500,False)]])
# 나머지 축
axes=[("🌐 언어","일본어 → 영어권·중화권"),("🏛️ B2G","관광공사·지자체 의료관광 (정부 3,000만명 목표)"),("🔌 데이터","검증 DB → 신뢰검증 API → 연차 「본음 인덱스」")]
ay=4.1; aw=3.95; gap=0.3
for i,(h,b) in enumerate(axes):
    x=0.55+i*(aw+gap)
    rect(s,x,ay,aw,1.15,fill=MINT50,line=MINT100,line_w=1.5,round=True)
    txt(s,x+0.18,ay+0.14,aw-0.36,0.4,[[(h,14,MINT800,True)]])
    txt(s,x+0.18,ay+0.58,aw-0.36,0.5,[[(b,11.5,CH500,False)]])
txt(s,0.55,5.5,SW-1.1,0.5,[[("「신뢰 검증」이라는 재사용 가능한 사업 템플릿 — 美容×訪韓×중립성으로 시작해 K-뷰티 전반으로.",13.5,MINT800,True)]],align=PP_ALIGN.CENTER)

# ============ S8 현황 & 로드맵 ============
s=slide()
header(s,"·","현황 & 로드맵",MINT600)
now=[("동작 데모","15+ 페이지 (cost-free)"),("검증 framework","v1.3 + 외부 CEO 4회 피드백"),("PoC","2026 하반기 진행"),("파운딩 파트너","3-5곳 모집 중")]
bw=2.95; gap=0.2; x0=0.55
for i,(n,l) in enumerate(now):
    x=x0+i*(bw+gap)
    rect(s,x,1.55,bw,1.2,fill=MINT50,line=MINT200 if False else MINT100,line_w=1.5,round=True)
    txt(s,x+0.1,1.68,bw-0.2,0.6,[[(n,14.5,MINT800,True)]],align=PP_ALIGN.CENTER)
    txt(s,x+0.1,2.3,bw-0.2,0.4,[[(l,11.5,CH500,True)]],align=PP_ALIGN.CENTER)
# 로드맵 3단
ph=[("PoC","~2026.12","팬 1,000명 / 리뷰 500-1,000건 / 파트너 3-5곳\n5 KPI 중 3+ = Phase 2 트리거",MINT50,MINT200),
    ("Phase 2","2026.9~","Next.js 정식판 + 유치업 제휴 예약 연동\n데이터 리포트 정기화",GOLDL,GOLD),
    ("Phase 3+","FY27~","유료 멤버십 · 신뢰검증 API\n카테고리/언어 횡전개 (J커브·5년 10억엔 비전)",GRAY,MINT100)]
n=3; cw=3.95; gap=0.3; cy=3.15; ch=2.0
for i,(t,d,b,fc,lc) in enumerate(ph):
    x=0.55+i*(cw+gap)
    rect(s,x,cy,cw,ch,fill=fc,line=lc,line_w=1.8,round=True)
    txt(s,x+0.2,cy+0.18,cw-0.4,0.4,[[(d,11.5,CH500,True)]])
    txt(s,x+0.2,cy+0.55,cw-0.4,0.5,[[(t,19,CH900,True)]])
    txt(s,x+0.2,cy+1.15,cw-0.4,0.8,[[(b,12,CH700,False)]])
txt(s,0.55,cy+ch+0.2,SW-1.1,0.4,[[("라이브 데모: korea-beauty-honne-review.pages.dev   ·   응모: 제2회 Classmethod AI Contest C부문",12.5,MINT800,True)]],align=PP_ALIGN.CENTER)

# ============ S8-1 PoC 투자·회수 (비즈니스 케이스) ============
s=slide()
header(s,"·","비즈니스 케이스 핵심 (PoC 6개월) — 회사 투자판단의 정량 근거",GOLDD)
# 큰 ROI 플로우 바 (원화 병기)
rect(s,0.55,1.4,SW-1.1,0.85,fill=MINT800,round=True)
txt(s,0.7,1.4,SW-1.4,0.85,[[("투자 약 450만원(47만엔)   →   매출 약 1,900만원(200만엔)   =   ROI 4배",18,WHITE,True),("  (중간·추천)",13,MINT100,False)]],align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
# 4 카드 (2x2)
card(s,0.55,2.5,5.9,1.55,"📊 3 시나리오 (Free→Paid 전환율)",
     ["보수 (CVR 2%) 약 950만원(100만엔) = ROI 2배","중간 (CVR 3%·추천) 약 1,900만원(200만엔) = ROI 4배 ★","적극 (CVR 4.3%) 약 2,900만원(300만엔) = ROI 6배"],
     fill=GOLDL,line=GOLD,hc=GOLDD,hsz=14.5,bsz=12)
card(s,6.85,2.5,5.9,1.55,"🎯 Phase 2 트리거 = 5 KPI (3+ 달성)",
     ["① 팬 1,000명  ② CVR 3%  ③ LTV 6,000엔(CAC 900엔·6.7배)","④ AI↔검증 일치율 ≥70%","⑤ 누적 검증 리뷰 500-1,000건 = 후발 모방 불가 자산"],
     fill=MINT50,line=MINT400,hsz=14.5,bsz=12)
card(s,0.55,4.2,5.9,1.55,"💸 투자 내역 — 약 450만원(47만엔)",
     ["Cloudcode Max 9만엔 (API 과금 0)","마케팅/팬 획득 30만엔 · 큐레이터 보수 8만엔","인건비는 사내 리소스로 투자 외 처리"],
     fill=REDL,line=RED,hc=RED,hsz=14.5,bsz=12)
card(s,6.85,4.2,5.9,1.55,"💰 회수 5원천 — 약 1,900만원(200만엔)",
     ["클리닉 인증·광고 60만엔 · 월 500엔 구독","큐레이터 셰어 10만엔 · 데이터 라이선스 · 파트너 미디어","단일 매출원 의존 회피 (다각화)"],
     fill=MINT50,line=MINT600,hsz=14.5,bsz=12)
# J커브 비전 포인트 바
rect(s,0.55,5.9,SW-1.1,0.95,fill=GOLDL,line=GOLD,line_w=1.5,round=True)
txt(s,0.75,5.98,SW-1.5,0.8,[
  [("🚀 J커브 5개년 비전: ",13,GOLDD,True),("초기 매몰비용 최소화(약 450만원/47만엔) → Year1 검증 약 1,900만원 → Year3 약 9.5억원(1억엔) → Year5 약 95억원(10억엔) 규모, ROI 6→8→10배.",12,CH700,False)],
  [("※ 통화: 원화(₩) 우선, 엔화는 「N만엔」 · 환산 1엔≈9.5원   |   일본 본사 보고용 원본은 일본어·엔화 기준 별도 작성 · 상세 별첨: business_case_jp.html",10.5,CH500,False)],
],anchor=MSO_ANCHOR.MIDDLE)

# ============ S9 마무리 ============
s=slide()
rect(s,0,0,SW,SH,fill=MINT800)
rect(s,0,0,SW,0.18,fill=GOLD)
txt(s,0.9,2.1,SW-1.8,1.6,[
  [("「많이」가 아니라 「다시 오는」 고객을.",34,WHITE,True)],
  [("검증된 신뢰를, K-뷰티 전반의 인프라로.",22,MINT100,True)],
])
txt(s,0.9,4.2,SW-1.8,0.9,[
  [("AI 본음 검증으로 방한 일본인의 「후회 없는 시술」을 만들고,",16,WHITE,False)],
  [("「리뷰가 아니라 검증을 파는」 신뢰 데이터 사업으로 확장합니다.",16,WHITE,False)],
])
txt(s,0.9,SH-1.0,SW-1.8,0.6,[
  [("K-Beauty 속마음 리뷰 · 韓国美容 本音(ホンネ)レビュー",13,MINT100,True)],
  [("신부헌 (Shin Buheon) · 클래스메소드코리아 신규사업 · shin.buheon@classmethod.kr",12,MINT100,False)],
])

out="K-Beauty_속마음리뷰_사업개요_2026-06.pptx"
prs.save(out)
print("saved:", out, "| slides:", len(prs.slides._sldIdLst))
