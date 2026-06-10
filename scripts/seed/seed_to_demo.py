#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
seed_to_demo.py — ナツミさん提供 CSV → デモ用 JS/JSON データ 変換 + 検証

【目的】(プロンプト⑦ データシーディング骨格)
  clinic_list / influencer_list / reviews の CSV を読み込み、
  既存デモ (clinics_jp.html の CLINICS / monshin_jp.html の CLINICS / v1_jp.html の REVIEWS)
  と整合するデータ構造に変換して _out/ に出力する。

【方針】
  - cost-free: 標準ライブラリのみ (外部 API・課金なし)
  - 非破壊: デモ HTML は触らず、_out/ に生成物 + 検証レポートを出すだけ
  - Excel 由来 BOM (utf-8-sig) を許容

【使い方】
  1) ナツミさんが templates/*.csv をコピーして seed/input/ に実データを記入
  2)  python scripts/seed/seed_to_demo.py
  3) seed/_out/ に生成: clinics.generated.js / influencers.generated.json /
     reviews.generated.js / _validation_report.txt
  4) 生成物をデモへ反映 (README.md 参照)

  input/ が無い場合は templates/ をデモ実行用サンプルとして使用する。
"""

import csv
import json
import os
import re
import sys

# Windows コンソール (cp949 等) でも日本語を出力できるように
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

BASE = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE, "input")
TEMPLATE_DIR = os.path.join(BASE, "templates")
OUT_DIR = os.path.join(BASE, "_out")

# === マッピング定義 (既存デモと整合) ===
JP_SUPPORT = {
    "◎": ("doctor", "医師・スタッフが日本語対応"),
    "○": ("staff", "日本人スタッフが常駐"),
    "△": ("interpreter", "通訳経由で対応"),
    "×": ("none", "翻訳アプリのみ (要注意)"),
}

# 施術名キーワード → monshin の procedure id
PROC_KEYWORDS = [
    (r"リジュラン", "rejuran"),
    (r"スキンブースター|水光", "skinbooster"),
    (r"ボトックス", "botox"),
    (r"ウルセラ", "ulthera"),
    (r"ハイフ|シュリンク|HIFU", "shrink"),
    (r"糸リフト", "thread"),
    (r"ポテンツァ", "potenza"),
    (r"フラクセル", "fraxel"),
    (r"ピコ", "pico_toning"),
    (r"レーザートーニング|トーニング|シミ取り", "laser_toning"),
    (r"LDM|ピーリング", "ldm"),
    (r"脂肪移植", "fat_graft"),
    (r"ヒアルロン|フィラー", "kuma_filler"),
]

REVIEW_SOURCE = {"IG": "instagram", "Instagram": "instagram", "Q&A": "qa",
                 "ブログ": "blog", "blog": "blog", "YouTube": "youtube"}

warnings = []


def warn(msg):
    warnings.append(msg)


def read_csv(name):
    """input/ 優先、無ければ templates/ を使用。(path, rows, source) を返す。"""
    p_in = os.path.join(INPUT_DIR, name)
    p_tpl = os.path.join(TEMPLATE_DIR, name.replace(".csv", "_template.csv"))
    path, source = (p_in, "input") if os.path.exists(p_in) else (p_tpl, "template")
    if not os.path.exists(path):
        warn(f"[skip] {name}: 見つかりません ({p_in} / {p_tpl})")
        return path, [], source
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]
    return path, rows, source


def split_multi(s):
    return [x.strip() for x in re.split(r"[;；]", s or "") if x.strip()]


def derive_procs(specialties):
    ids, seen = [], set()
    for sp in specialties:
        for pat, pid in PROC_KEYWORDS:
            if re.search(pat, sp) and pid not in seen:
                seen.add(pid)
                ids.append(pid)
    return ids


def build_clinics(rows):
    clinics, names = [], set()
    for i, r in enumerate(rows):
        name = (r.get("clinic_name") or "").strip()
        if not name:
            warn(f"[clinic row {i+1}] clinic_name が空 → スキップ")
            continue
        if name in names:
            warn(f"[clinic] 重複クリニック名: {name}")
        names.add(name)

        jp_sym = (r.get("japanese_support") or "△").strip()
        if jp_sym not in JP_SUPPORT:
            warn(f"[clinic '{name}'] japanese_support '{jp_sym}' 不正 → △ 扱い")
            jp_sym = "△"
        lang_level, lang_text = JP_SUPPORT[jp_sym]

        specialties = split_multi(r.get("main_procedures"))
        if not specialties:
            warn(f"[clinic '{name}'] main_procedures が空")
        procs = derive_procs(specialties)

        channels = []
        for key, ch in [("official_url", "official"), ("line_url", "line"),
                        ("instagram_url", "instagram"), ("kakao_url", "kakao"), ("phone", "phone")]:
            if (r.get(key) or "").strip():
                channels.append({"ch": ch, "value": r[key].strip()})

        clinics.append({
            "id": f"c-{101 + len(clinics)}",
            "name": name,
            "area": (r.get("area") or "").strip(),
            "official_url": (r.get("official_url") or "").strip(),
            "lang_level": lang_level,
            "lang_text": lang_text,
            "jp_support_badge": jp_sym,
            "specialties": specialties,
            "procs": procs,
            "booking_channels": channels,
            "review_count": 0,
            "avg_grade": None,         # レビュー収集後に算出
            "avg_wait": None,
            "status": "データ収集中",
            "notes": (r.get("notes") or "").strip(),
        })
    return clinics


def build_influencers(rows):
    out = []
    for i, r in enumerate(rows):
        name = (r.get("name") or "").strip()
        if not name:
            warn(f"[influencer row {i+1}] name が空 → スキップ")
            continue
        out.append({
            "name": name,
            "platform": (r.get("platform") or "").strip(),
            "url": (r.get("url") or "").strip(),
            "followers": (r.get("followers") or "").strip(),
            "focus_area": (r.get("focus_area") or "").strip(),
            "recommended_clinics": split_multi(r.get("recommended_clinics")),
            "notes": (r.get("notes") or "").strip(),
        })
    return out


def build_reviews(rows):
    out = []
    for i, r in enumerate(rows):
        text = (r.get("text") or "").strip()
        if not text:
            warn(f"[review row {i+1}] text が空 → スキップ")
            continue
        try:
            grade = int(float(r.get("rating") or 0))
        except ValueError:
            warn(f"[review row {i+1}] rating 不正 → 3 扱い")
            grade = 3
        try:
            wait = int(float(r["wait_minutes"])) if (r.get("wait_minutes") or "").strip() else None
        except ValueError:
            wait = None
        plat = (r.get("source_platform") or "").strip()
        out.append({
            "id": f"seed-{i+1:03d}",
            "clinic": (r.get("clinic_name") or "").strip(),
            "procedure": (r.get("procedure") or "").strip(),
            "price": (r.get("price") or "").strip(),
            "grade": max(1, min(5, grade)),
            "text": text,
            "source_platform": REVIEW_SOURCE.get(plat, plat or "unknown"),
            "source_url": (r.get("source_url") or "").strip(),
            "visited_at": (r.get("visited_at") or "").strip(),
            "wait_minutes": wait,
            "verified": False,
            "origin": "seed",     # AI 判定前 (キュレーター/AI で後付け)
        })
    return out


def write_js(path, varname, data):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"// 自動生成 — seed_to_demo.py / 手動編集しないこと\n")
        f.write(f"window.{varname} = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    c_path, c_rows, c_src = read_csv("clinic_list.csv")
    i_path, i_rows, i_src = read_csv("influencer_list.csv")
    r_path, r_rows, r_src = read_csv("reviews.csv")

    clinics = build_clinics(c_rows)
    influencers = build_influencers(i_rows)
    reviews = build_reviews(r_rows)

    write_js(os.path.join(OUT_DIR, "clinics.generated.js"), "SEED_CLINICS", clinics)
    write_js(os.path.join(OUT_DIR, "reviews.generated.js"), "SEED_REVIEWS", reviews)
    with open(os.path.join(OUT_DIR, "influencers.generated.json"), "w", encoding="utf-8") as f:
        json.dump(influencers, f, ensure_ascii=False, indent=2)

    # デモが直接読み込む結合ファイル (demo/seed_data.js) を生成
    # ※ 既定スタブを上書きする。実レビューを含む場合はコミット前に個人情報を確認。
    demo_seed = os.path.join(BASE, "..", "..", "demo", "seed_data.js")
    if os.path.isdir(os.path.dirname(demo_seed)):
        with open(demo_seed, "w", encoding="utf-8") as f:
            f.write("// 自動生成 — scripts/seed/seed_to_demo.py / デモが読み込む実データ\n")
            f.write("window.SEED_CLINICS = ")
            json.dump(clinics, f, ensure_ascii=False, indent=2)
            f.write(";\n")
            f.write("window.SEED_REVIEWS = ")
            json.dump(reviews, f, ensure_ascii=False, indent=2)
            f.write(";\n")

    # 검증 리포트
    lines = []
    lines.append("=== K-Beauty シーディング 検証レポート ===")
    lines.append(f"clinics    : {len(clinics):3d} 件  (source: {c_src})")
    lines.append(f"influencers: {len(influencers):3d} 件  (source: {i_src})")
    lines.append(f"reviews    : {len(reviews):3d} 件  (source: {r_src})")
    lines.append("")
    # 50 件ガード (빈 페이지 방지 목표)
    if len(clinics) < 50:
        lines.append(f"⚠ クリニックが {len(clinics)} 件 — 「空ページ防止」目標 50 件に未達。")
    # 日本語対応 分布
    dist = {}
    for c in clinics:
        dist[c["jp_support_badge"]] = dist.get(c["jp_support_badge"], 0) + 1
    if dist:
        lines.append("日本語対応 分布: " + ", ".join(f"{k}={v}" for k, v in sorted(dist.items())))
    # 施術カバレッジ
    proc_all = sorted({p for c in clinics for p in c["procs"]})
    lines.append(f"施術 id カバレッジ ({len(proc_all)}): " + ", ".join(proc_all))
    lines.append("")
    if warnings:
        lines.append(f"--- 警告 {len(warnings)} 件 ---")
        lines.extend(warnings)
    else:
        lines.append("警告なし ✅")

    report = "\n".join(lines)
    with open(os.path.join(OUT_DIR, "_validation_report.txt"), "w", encoding="utf-8") as f:
        f.write(report + "\n")

    print(report)
    print(f"\n→ 出力先: {OUT_DIR}")
    if c_src == "template":
        print("※ input/ が無いため templates/ をサンプル使用 (デモ実行モード)。")


if __name__ == "__main__":
    sys.exit(main())
