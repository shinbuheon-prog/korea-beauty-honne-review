#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""features_update_jp.html を編集可能な .pptx へ再現 (16:9, 5枚, mint デザイン)。"""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
sys.stdout.reconfigure(encoding="utf-8")

# === palette ===
C = dict(
    mint50=RGBColor(0xF0,0xF9,0xF4), mint100=RGBColor(0xDD,0xF1,0xE5), mint200=RGBColor(0xB8,0xE0,0xCE),
    mint400=RGBColor(0x7F,0xCF,0xB1), mint600=RGBColor(0x5B,0xB8,0x9A), mint800=RGBColor(0x3D,0x8B,0x72),
    ch900=RGBColor(0x1F,0x2A,0x30), ch700=RGBColor(0x36,0x45,0x4F), ch500=RGBColor(0x5A,0x6B,0x75), ch300=RGBColor(0x8A,0x9B,0xA5),
    white=RGBColor(0xFF,0xFF,0xFF), warm=RGBColor(0xF4,0xF3,0xEE),
    gold=RGBColor(0xD9,0xA4,0x41), goldL=RGBColor(0xFE,0xF8,0xE7), goldD=RGBColor(0xB8,0x88,0x1A),
)
FONT = "Meiryo"
prs = Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
BLANK = prs.slide_layouts[6]

def slide(): return prs.slides.add_slide(BLANK)

def box(s, l,t,w,h, fill=None, line=None, lw=1.5, radius=0.06):
    shp=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                           Inches(l),Inches(t),Inches(w),Inches(h))
    if radius:
        try: shp.adjustments[0]=radius
        except Exception: pass
    if fill: shp.fill.solid(); shp.fill.fore_color.rgb=fill
    else: shp.fill.background()
    if line: shp.line.color.rgb=line; shp.line.width=Pt(lw)
    else: shp.line.fill.background()
    shp.shadow.inherit=False
    return shp

def txt(s, l,t,w,h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, sp=1.05):
    # runs: list of paragraphs; each paragraph = list of (text,size,bold,color)
    tb=s.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=Pt(2); tf.margin_right=Pt(2); tf.margin_top=Pt(1); tf.margin_bottom=Pt(1)
    for i,para in enumerate(runs):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align; p.line_spacing=sp
        for (text,size,bold,color) in para:
            r=p.add_run(); r.text=text; f=r.font
            f.size=Pt(size); f.bold=bold; f.color.rgb=color; f.name=FONT
    return tb

def title_bar(s, num, t):
    box(s, 0.7,0.55,0.62,0.62, fill=C["mint600"], radius=0.5)
    txt(s, 0.7,0.55,0.62,0.62, [[(num,18,True,C["white"])]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, 1.5,0.5,11,0.75, [[(t,26,True,C["ch900"])]], anchor=MSO_ANCHOR.MIDDLE)
    box(s, 0.7,1.3,12,0.045, fill=C["mint400"], radius=0)

# ============ Slide 1 — Cover ============
s=slide()
box(s, 0,0,13.333,7.5, fill=C["mint50"], radius=0)
box(s, 0.9,0.95,0.85,0.85, fill=C["mint400"], radius=0.5)
txt(s, 0.96,0.95,0.75,0.85, [[("★",30,True,C["white"])]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
txt(s, 0.9,2.0,11,0.4, [[("機能アップデート紹介 · 2026-06",13,True,C["mint800"])]])
txt(s, 0.9,2.45,11.5,1.7, [[
    ("お悩み問診 → 推奨 → ",38,True,C["ch900"]),("予約",38,True,C["mint800"]),(" まで",38,True,C["ch900"])],
    [("一気通貫の体験を追加しました",38,True,C["ch900"])]], sp=1.15)
txt(s, 0.9,4.5,11.2,1.0, [[("韓国美容 本音レビュー Platform · Sprint 1 ＋ Phase 2 アップデート。",16,False,C["ch500"])],
    [("「PR/本音が分からない」「待ち時間が読めない」を、入力から予約まで途切れず解決。",16,False,C["ch500"])]], sp=1.2)
chips=["🆕 新機能 6+","💬 お悩み問診 → AI 推奨","📅 3-Step 相談予約","🌐 日本語 UI"]
x=0.9
for c in chips:
    w=0.35+len(c)*0.165
    box(s, x,5.7,w,0.55, fill=C["white"], line=C["mint200"], lw=1.5, radius=0.18)
    txt(s, x,5.7,w,0.55,[[ (c,13,True,C["mint800"]) ]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    x+=w+0.18
txt(s, 0.9,7.0,8,0.3, [[("韓国美容 本音レビュー · クラスメソッドコリア",11,False,C["ch300"])]])

# ============ Slide 2 — 導線 ============
s=slide(); title_bar(s,"1","新しいユーザー導線（一気通貫）")
steps=[("🔀","2つの入口","施術を知っている／\nお悩みから相談"),
       ("💬","お悩み問診","5大悩みを選ぶ\n(ニキビ/毛穴/乾燥…)"),
       ("🤖","AI が推奨","施術 ＋ 本音点の高い\nクリニックを提案"),
       ("📅","予約方法","本音点を運びながら\nチャネル案内"),
       ("✅","3-Step 予約","日時→施術→確認\n予約番号を発行")]
bx,bw,by,bh=0.7,2.05,1.9,2.9
gap=0.42
for i,(ic,t,d) in enumerate(steps):
    x=bx+i*(bw+gap)
    box(s, x,by,bw,bh, fill=C["mint50"], line=C["mint200"], lw=1.5, radius=0.09)
    txt(s, x,by+0.35,bw,0.7,[[(ic,30,False,C["ch900"])]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, x,by+1.15,bw,0.5,[[(t,15,True,C["ch900"])]], align=PP_ALIGN.CENTER)
    txt(s, x,by+1.65,bw,1.0,[[(seg,11,False,C["ch500"])] for seg in d.split("\n")], align=PP_ALIGN.CENTER, sp=1.1)
    if i<4:
        ax=x+bw+0.02
        txt(s, ax,by+bh/2-0.35,gap,0.7,[[("→",24,True,C["mint600"])]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.7,5.95,12.0,0.95, fill=C["mint50"], line=None, radius=0.06)
box(s, 0.7,5.95,0.08,0.95, fill=C["mint600"], radius=0)
txt(s, 1.0,5.95,11.5,0.95,[[("これまで 5つの情報源に散在 していた「悩み・施術・クリニック・待ち時間・予約」を、1本の導線でつなぎました。",15,True,C["ch700"])]], anchor=MSO_ANCHOR.MIDDLE)

# ============ Slide 3 — 機能ハイライト ============
s=slide(); title_bar(s,"2","追加した主な機能")
feats=[("💬","お悩み問診","症状を選ぶと AI が施術と本音評価の高いクリニックをマッチング（日/英）。","Sprint 1",False),
       ("🔍","施術カテゴリ検索","ダッシュボードにボトックス/レーザー/リフティング等の絞り込み＋並び替え。","Sprint 1",False),
       ("📝","事前アンケート","在韓／在日で2種の Google フォームに分岐。回答は自動集計。","Sprint 1",False),
       ("📅","予約方法 ＋ 3-Step 予約","予約チャネル表示 → 日時・施術・確認の3ステップ予約フロー。","Phase 2",True),
       ("📊","問診データ分析","問診ログを集計し人気のお悩み/施術/クリニックを把握 → 高度化へ。","Phase 2",True),
       ("🌐","日本語化 ＋ UI 圧縮","韓国語混在を自然な日本語へ。本音レビュー中心に画面を整理。","品質",False)]
cw,ch_,gx,gy=3.85,2.45,0.3,0.25
ox,oy=0.7,1.55
for i,(ic,t,p,tag,is2) in enumerate(feats):
    r,c=divmod(i,3)
    x=ox+c*(cw+gx); y=oy+r*(ch_+gy)
    box(s, x,y,cw,ch_, fill=C["white"], line=C["mint100"], lw=1.25, radius=0.08)
    box(s, x,y,cw,0.09, fill=(C["gold"] if is2 else C["mint400"]), radius=0)
    txt(s, x+0.25,y+0.22,cw-0.5,0.6,[[(ic,26,False,C["ch900"])]])
    txt(s, x+0.25,y+0.85,cw-0.5,0.5,[[(t,16,True,C["ch900"])]])
    txt(s, x+0.25,y+1.35,cw-0.5,0.85,[[(p,12,False,C["ch500"])]], sp=1.15)
    tw=0.3+len(tag)*0.13
    box(s, x+0.25,y+ch_-0.5,tw,0.34, fill=(C["goldL"] if is2 else C["mint100"]), radius=0.2)
    txt(s, x+0.25,y+ch_-0.5,tw,0.34,[[(tag,10.5,True,(C["goldD"] if is2 else C["mint800"]))]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# ============ Slide 4 — 待ち時間 ============
s=slide(); title_bar(s,"3","「待ち時間」の定義（認識合わせ）")
def defbox(x, fill, line, label, lcolor, title, sub, use):
    bw2=5.85
    box(s, x,1.55,bw2,3.55, fill=fill, line=line, lw=2, radius=0.07)
    txt(s, x+0.35,1.8,bw2-0.7,0.4,[[(label,13,True,lcolor)]])
    txt(s, x+0.35,2.2,bw2-0.7,0.6,[[(title,24,True,C["ch900"])]])
    txt(s, x+0.35,2.85,bw2-0.7,0.5,[[(sub,15,False,C["ch700"])]])
    box(s, x+0.35,3.55,bw2-0.7,1.35, fill=C["white"], radius=0.08)
    txt(s, x+0.6,3.7,bw2-1.1,1.1,[[(u,13.5,False,C["ch700"])] for u in use], anchor=MSO_ANCHOR.MIDDLE, sp=1.25)
defbox(0.7, C["mint50"], C["mint200"], "① 苦痛指標に使う", C["mint800"], "待ち時間",
       "受付 〜 施術開始まで（＝待たされている時間）",
       ["「待機場所の質(個室/大部屋/ロビー)」と掛け合わせて \"苦痛総合\" を算出。","待っている間がいちばんつらい部分を指標化。"])
defbox(6.78, C["goldL"], RGBColor(0xF4,0xDD,0xA7), "② 別概念", C["goldD"], "トータル所要時間",
       "受付 〜 退院までの滞在全体",
       ["「1日プランナー(はしご)」の累積計算に使用。","フォームでは聞かず、プランナーで自動算出。"])
box(s, 0.7,5.35,12.2,1.45, fill=C["ch900"], radius=0.07)
txt(s, 1.0,5.35,11.6,1.45,[
    [("📋 アンケート方針",15,True,C["mint400"])],
    [("待ち時間＝任意（「受付〜施術開始」の一言を添える／◯分の代わりに ~30分・30〜60分… の選択式でもOK）",13.5,False,C["white"])],
    [("トータル所要＝フォームでは聞かない　|　年齢＝任意",13.5,False,C["white"])]], anchor=MSO_ANCHOR.MIDDLE, sp=1.25)

# ============ Slide 5 — 現状 + リンク ============
s=slide(); title_bar(s,"4","現状サマリー ＆ デモ")
txt(s, 0.7,1.55,6,0.45,[[("🗺️ ロードマップ上の現在地",15,True,C["ch900"])]])
road=[("今ここ","W3 デモ画面 拡張（問診・予約・分析を追加）",True),
      ("6/18〜","W4 SNS 開設 ＋ レビュアー募集開始",False),
      ("7/15","デモ会（担当者 ＋ 関係者）",False),
      ("9月〜","Phase 2 Web 本格構築（Next.js ＋ Supabase）",False)]
y=2.1
for rd,t,now in road:
    if now: box(s, 0.7,y-0.05,6.0,0.55, fill=C["mint50"], radius=0.1)
    txt(s, 0.8,y,1.0,0.5,[[(rd,13,True,C["mint800"])]], anchor=MSO_ANCHOR.MIDDLE)
    txt(s, 1.85,y,4.8,0.5,[[(t,13.5,now,C["ch900"] if now else C["ch700"])]], anchor=MSO_ANCHOR.MIDDLE)
    y+=0.62
txt(s, 0.7,4.85,6.2,1.8,[
    [("今回のアップデート",13.5,True,C["mint800"])],
    [("Sprint1: 問診 ＋ 2入口 ＋ 施術検索 ＋ アンケート",12.5,False,C["ch700"])],
    [("Phase2: 予約方法 ＋ 3-Step予約 ＋ 問診分析 / 日本語化",12.5,False,C["ch700"])]], sp=1.5)
links=[("▶ ライブデモ（全体）","korea-beauty-honne-review.pages.dev"),
       ("💬 お悩み問診","…/monshin_jp.html"),
       ("📅 相談予約フロー","…/booking_jp.html"),
       ("🏥 クリニック比較(待ち時間×待機場所)","…/clinics_jp.html"),
       ("⌨️ ソース(GitHub)","github.com/shinbuheon-prog/korea-beauty-honne-review")]
y=1.55
for lt,lu in links:
    box(s, 7.1,y,5.5,0.92, fill=C["warm"], radius=0.1)
    txt(s, 7.35,y+0.1,5.0,0.4,[[(lt,13,True,C["ch900"])]])
    txt(s, 7.35,y+0.48,5.0,0.38,[[(lu,11.5,False,C["mint800"])]])
    y+=1.05
txt(s, 0.7,7.05,9,0.3,[[("韓国美容 本音レビュー · 2026-06-11",11,False,C["ch300"])]])

OUT="features_update_2026-06.pptx"
prs.save(OUT)
print("✅ saved:", OUT, "/ slides:", len(prs.slides._sldIdLst))
