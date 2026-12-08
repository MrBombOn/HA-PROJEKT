#!/usr/bin/env python3
"""Generate 16 full-slide 1920x1080 SVGs for Presentation 2 visual fix."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "00-project/assets/presentation-2/full"
ICONS = json.loads(Path("/tmp/p2-proof/icons.json").read_text())

W, H = 1920, 1080
BG = "#151B26"
SECONDARY = "#111827"
CARD = "#222E3E"
ACCENT = "#67E8F9"
PRIMARY = "#164E63"
PRIMARY_B = "#0891B2"
NEURAL = "#312E81"
PURPLE = "#818CF8"
TEXT = "#E2E8F0"
MUTED = "#94A3B8"
BORDER = "#475569"
POS = "#86EFAC"
SUS = "#FCA5A5"
RISK = "#FDBA74"
MASK_BG = "#78350F"
MASK_B = "#F59E0B"
FONT = "Segoe UI, Arial, Helvetica, sans-serif"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def text(x, y, s, *, size=28, fill=TEXT, weight="400", anchor="start", family=FONT):
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-family="{family}" '
        f'font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>'
    )


def tspan_lines(x, y, lines, *, size=26, fill=TEXT, weight="400", anchor="start", leading=1.35):
    """Multi-line text with explicit tspans (word-boundary breaks provided by caller)."""
    if not lines:
        return ""
    parts = [
        f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-family="{FONT}" '
        f'font-weight="{weight}" text-anchor="{anchor}">'
    ]
    for i, line in enumerate(lines):
        dy = 0 if i == 0 else int(size * leading)
        parts.append(f'<tspan x="{x}" dy="{dy}">{esc(line)}</tspan>')
    parts.append("</text>")
    return "".join(parts)


def rect(x, y, w, h, *, fill=CARD, stroke=BORDER, sw=2, rx=16):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"/>'
    )


def line(x1, y1, x2, y2, *, stroke=ACCENT, sw=3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'


def arrow_right(x1, y, x2):
    return (
        line(x1, y, x2 - 14, y, stroke=ACCENT, sw=3)
        + f'<polygon points="{x2 - 16},{y - 9} {x2 - 16},{y + 9} {x2},{y}" fill="{ACCENT}"/>'
    )


def arrow_down(cx, y1, y2):
    return (
        line(cx, y1, cx, y2 - 14, stroke=ACCENT, sw=3)
        + f'<polygon points="{cx - 9},{y2 - 16} {cx + 9},{y2 - 16} {cx},{y2}" fill="{ACCENT}"/>'
    )


def icon(name: str, x: float, y: float, size: float = 28, stroke: str = ACCENT, sw: float = 2.0) -> str:
    body = ICONS[name]
    # Lucide viewBox is 0 0 24 24
    scale = size / 24.0
    return (
        f'<g transform="translate({x},{y}) scale({scale})" fill="none" stroke="{stroke}" '
        f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
    )


def title_block(main: str, sub: str | None = None, *, y: int = 88):
    parts = [text(960, y, main, size=56, fill=ACCENT, weight="700", anchor="middle")]
    if sub:
        parts.append(text(960, y + 48, sub, size=32, fill=MUTED, weight="400", anchor="middle"))
    return "".join(parts)


def slide_shell(inner: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">\n'
        f'<rect width="{W}" height="{H}" fill="{BG}"/>\n'
        f"{inner}\n</svg>\n"
    )


def stacked_fraction(x, y, numer, denom, *, size=26, fill=TEXT, width=560):
    mid = x + width / 2
    return "".join(
        [
            text(mid, y, numer, size=size, fill=fill, weight="600", anchor="middle"),
            f'<line x1="{x + 16}" y1="{y + 16}" x2="{x + width - 16}" y2="{y + 16}" stroke="{fill}" stroke-width="2.4"/>',
            text(mid, y + 46, denom, size=size, fill=fill, weight="600", anchor="middle"),
        ]
    )


# ---------- slides ----------


def slide_01() -> str:
    parts = [
        text(960, 340, "Hálózati anomáliák felismerése", size=64, fill=ACCENT, weight="700", anchor="middle"),
        text(960, 420, "önfelügyelt gépi tanulással", size=64, fill=ACCENT, weight="700", anchor="middle"),
        line(720, 470, 1200, 470, stroke=ACCENT, sw=2),
        text(960, 540, "Kezdeti technikai javaslat", size=34, fill=TEXT, weight="600", anchor="middle"),
        text(960, 640, "Horváth Ádám · DJLZI4", size=30, fill=TEXT, weight="400", anchor="middle"),
        text(960, 700, "2026-ST-02", size=30, fill=TEXT, weight="700", anchor="middle"),
        text(960, 780, "Témavezető: Storcz Tamás", size=28, fill=MUTED, weight="400", anchor="middle"),
    ]
    return slide_shell("".join(parts))


def slide_02() -> str:
    stages = [
        ("01", "Első prezentáció", "Probléma, célok és funkciók"),
        ("02", "Témavezetői visszajelzés", "Kizárólag önfelügyelt módszerek"),
        ("03", "Technikai kutatás", "Modellek, adatok és technológiák kiválasztása"),
        ("04", "Jelenlegi állapot", "Részletes megvalósítási és kiértékelési terv"),
    ]
    parts = [title_block("A funkcionális tervtől a technikai megvalósításig")]
    # 2x2 cards
    positions = [(100, 200), (1000, 200), (100, 560), (1000, 560)]
    for (x, y), (num, title, body) in zip(positions, stages):
        parts.append(rect(x, y, 820, 280, fill=CARD, stroke=PRIMARY_B, sw=2, rx=18))
        parts.append(text(x + 40, y + 70, num, size=42, fill=ACCENT, weight="700"))
        parts.append(text(x + 40, y + 140, title, size=34, fill=ACCENT, weight="700"))
        parts.append(tspan_lines(x + 40, y + 200, [body], size=26, fill=TEXT))
    parts.append(
        text(
            960,
            1020,
            "Két önfelügyelt modell összehasonlítása passzív hálózati elemzéshez.",
            size=26,
            fill=MUTED,
            weight="400",
            anchor="middle",
        )
    )
    return slide_shell("".join(parts))


def slide_03() -> str:
    parts = [title_block("Követelmények és megvalósításuk")]
    # table header
    parts.append(rect(120, 180, 1680, 70, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=12))
    parts.append(text(160, 225, "Követelmény", size=30, fill=ACCENT, weight="700"))
    parts.append(text(900, 225, "Tervezett megoldás", size=30, fill=ACCENT, weight="700"))
    rows = [
        ("Funkcionális", None, True),
        ("Adatfeldolgozás", "Automatikus ellenőrzés és tisztítás", False),
        ("Anomáliafelismerés", "Két önfelügyelt modell", False),
        ("Összehasonlítás", "Egységes mérési módszer", False),
        ("Nem-funkcionális", None, True),
        ("Megbízhatóság", "Automatizált tesztek és adatellenőrzés", False),
        ("Reprodukálhatóság", "Mentett konfigurációk", False),
        ("Erőforrás-hatékonyság", "Kötegelt adatfeldolgozás", False),
    ]
    y = 270
    for left, right, section in rows:
        if section:
            parts.append(rect(120, y, 1680, 54, fill=PRIMARY, stroke=PRIMARY_B, sw=1.5, rx=10))
            parts.append(text(160, y + 36, left, size=26, fill=ACCENT, weight="700"))
            y += 64
        else:
            parts.append(rect(120, y, 1680, 58, fill=CARD, stroke=BORDER, sw=1.2, rx=10))
            parts.append(text(160, y + 38, left, size=26, fill=TEXT, weight="600"))
            parts.append(text(900, y + 38, right, size=26, fill=TEXT, weight="400"))
            y += 66
    parts.append(
        text(
            960,
            1000,
            "Eredmények bemutatása és exportja a tervezett felületen.",
            size=26,
            fill=MUTED,
            anchor="middle",
        )
    )
    return slide_shell("".join(parts))


def slide_04() -> str:
    parts = [
        title_block("Adathalmaz és előfeldolgozás"),
        text(960, 150, "CIC-IDS2017", size=36, fill=ACCENT, weight="700", anchor="middle"),
        text(960, 190, "Példa flow-sorok (nem mérési eredmény)", size=24, fill=MUTED, anchor="middle"),
    ]
    # table
    headers = ["Időtartam (µs)", "Csomagok", "Bájtok", "Címke"]
    rows = [
        ["120 000", "10", "850", "Normál"],
        ["155 000", "12", "1 020", "Normál"],
        ["80 000", "950", "85 000", "Támadás"],
    ]
    cols = [420, 280, 320, 320]
    x0, y0 = 200, 230
    parts.append(rect(x0, y0, sum(cols), 64, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=10))
    cx = x0
    for h, w in zip(headers, cols):
        parts.append(text(cx + w / 2, y0 + 42, h, size=26, fill=ACCENT, weight="700", anchor="middle"))
        cx += w
    for i, row in enumerate(rows):
        y = y0 + 70 + i * 70
        parts.append(rect(x0, y, sum(cols), 64, fill=CARD, stroke=BORDER, sw=1.2, rx=10))
        cx = x0
        for j, (val, w) in enumerate(zip(row, cols)):
            fill = TEXT
            if j == 3:
                fill = POS if val == "Normál" else SUS
            parts.append(text(cx + w / 2, y + 42, val, size=26, fill=fill, weight="600", anchor="middle"))
            cx += w
    # pipeline
    blocks = ["Tisztítás", "Felosztás", "Skálázás", "Modell"]
    bw, bh = 300, 100
    by = 620
    gap = 80
    start = 160
    for i, b in enumerate(blocks):
        x = start + i * (bw + gap)
        parts.append(rect(x, by, bw, bh, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=16))
        parts.append(text(x + bw / 2, by + 62, b, size=30, fill=ACCENT, weight="700", anchor="middle"))
        if i < 3:
            parts.append(arrow_right(x + bw + 8, by + bh / 2, x + bw + gap - 8))
    parts.append(text(960, 820, "A címke nem kerül a modell bemenetébe.", size=28, fill=TEXT, anchor="middle"))
    parts.append(text(960, 870, "A skálázó csak a normális tanítóadatokon tanul.", size=28, fill=TEXT, anchor="middle"))
    return slide_shell("".join(parts))


def slide_05() -> str:
    parts = [title_block("Önfelügyelt tanulás a projektben")]
    # top
    parts.append(rect(610, 180, 700, 110, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=16))
    parts.append(text(960, 230, "Normális hálózati adatok", size=32, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(text(960, 268, "Tanítóhalmaz", size=24, fill=MUTED, anchor="middle"))
    parts.append(arrow_down(960, 300, 360))
    parts.append(rect(560, 360, 800, 130, fill=CARD, stroke=ACCENT, sw=2.5, rx=16))
    parts.append(text(960, 415, "Önfelügyelt tanulás (SSL)", size=34, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(text(960, 460, "Az adatból képzett tanulási feladat", size=26, fill=MUTED, anchor="middle"))
    # branches
    parts.append(line(760, 490, 420, 560, stroke=ACCENT, sw=3))
    parts.append(line(1160, 490, 1500, 560, stroke=PURPLE, sw=3))
    parts.append(rect(160, 560, 560, 180, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=16))
    parts.append(text(440, 620, "Masked DAE", size=34, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(text(440, 670, "Helyreállítással tanul", size=26, fill=TEXT, anchor="middle"))
    parts.append(text(440, 710, "Rekonstrukciós módszer", size=24, fill=MUTED, anchor="middle"))
    parts.append(rect(1200, 560, 560, 180, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=16))
    parts.append(text(1480, 620, "NeuTraL AD", size=34, fill=PURPLE, weight="700", anchor="middle"))
    parts.append(text(1480, 670, "Összehasonlítással tanul", size=26, fill=TEXT, anchor="middle"))
    parts.append(text(1480, 710, "Kontrasztív módszer", size=24, fill=MUTED, anchor="middle"))
    # statements
    stmts = [
        "A modell normális forgalmi mintákból tanul.",
        "A tanulási cél nem a támadási címke megjóslása.",
        "Két különböző önfelügyelt módszer összehasonlítása.",
    ]
    y = 820
    for s in stmts:
        parts.append(rect(220, y, 1480, 58, fill=CARD, stroke=BORDER, sw=1.5, rx=12))
        parts.append(text(960, y + 38, s, size=26, fill=TEXT, anchor="middle"))
        y += 70
    return slide_shell("".join(parts))


def slide_06() -> str:
    parts = [
        title_block("Masked Denoising Autoencoder – Felépítés", "Maszkolt, zajmentesítő autoenkóder")
    ]
    # network layout
    layers = [
        ("Bemenet", [80, 160, 240, 320], ["x₁", "?", "x₃", "x₄"], True),
        ("Enkóder", [120, 280], ["", ""], False),
        ("Belső reprezentáció", [200], ["z"], False),
        ("Dekóder", [120, 280], ["", ""], False),
        ("Kimenet", [80, 160, 240, 320], ["x̂₁", "x̂₂", "x̂₃", "x̂₄"], False),
    ]
    xs = [220, 520, 820, 1120, 1420]
    centers = []
    for i, ((label, ys, labs, has_mask), x) in enumerate(zip(layers, xs)):
        parts.append(text(x, 180, label, size=24, fill=ACCENT, weight="700", anchor="middle"))
        layer_centers = []
        for j, (yy, lab) in enumerate(zip(ys, labs)):
            cy = 220 + yy
            r = 28 if len(ys) > 1 else 34
            if has_mask and j == 1:
                fill, stroke = MASK_BG, MASK_B
            elif i in (0,) and not (has_mask and j == 1):
                fill, stroke = NEURAL, PURPLE
            elif i in (1, 3):
                fill, stroke = NEURAL, PURPLE
            else:
                fill, stroke = PRIMARY, ACCENT
            parts.append(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
            if lab:
                parts.append(text(x, cy + 8, lab, size=18, fill=TEXT, weight="700", anchor="middle"))
            layer_centers.append((x, cy))
        centers.append(layer_centers)
    # connections
    for a, b in zip(centers, centers[1:]):
        for x1, y1 in a:
            for x2, y2 in b:
                parts.append(f'<line x1="{x1+30}" y1="{y1}" x2="{x2-30}" y2="{y2}" stroke="{BORDER}" stroke-width="1.4"/>')
    # legend
    parts.append(rect(220, 620, 28, 28, fill=MASK_BG, stroke=MASK_B, sw=2, rx=6))
    parts.append(text(265, 642, "Maszkolt érték", size=24, fill=MUTED))
    stmts = [
        "Az enkóder tömör belső reprezentációt készít.",
        "A dekóder megpróbálja helyreállítani az eredeti adatokat.",
        "A helyreállítási hibából anomáliapontszám számítható.",
    ]
    y = 700
    for s in stmts:
        parts.append(rect(220, y, 1480, 70, fill=CARD, stroke=BORDER, sw=1.5, rx=14))
        parts.append(text(960, y + 46, s, size=28, fill=TEXT, anchor="middle"))
        y += 90
    return slide_shell("".join(parts))


def slide_07() -> str:
    # Keep authoritative source next to other full slides after first generation;
    # regenerate from dedicated layout below for reproducibility.
    left_x = 90
    card_w, card_h = 150, 88
    gap = 28
    row1_y = 210
    parts = [
        title_block("Masked DAE – Működés számpéldával", "Tanulás az adatok helyreállításával"),
    ]
    labels = [
        (row1_y, "Eredeti adatok", "Tanítási cél", ["12", "80", "34"], False, False),
        (row1_y + 190, "Maszkolt adatok", "A modell bemenete", ["12", "?", "34"], True, False),
        (row1_y + 380, "Helyreállított adatok", "A modell kimenete", ["13", "78", "33"], False, True),
    ]
    for y, title, sub, vals, masked_mid, out_style in labels:
        parts.append(text(left_x, y - 18, title, size=28, fill=ACCENT, weight="700"))
        parts.append(text(left_x + 320, y - 18, sub, size=24, fill=MUTED))
        for i, v in enumerate(vals):
            cx = left_x + i * (card_w + gap)
            if masked_mid and i == 1:
                fill, stroke = MASK_BG, MASK_B
            elif out_style:
                fill, stroke = PRIMARY, ACCENT
            else:
                fill, stroke = PRIMARY, PRIMARY_B
            parts.append(rect(cx, y, card_w, card_h, fill=fill, stroke=stroke, sw=2.5, rx=14))
            parts.append(text(cx + card_w / 2, y + card_h / 2 + 14, v, size=42, fill=TEXT, weight="700", anchor="middle"))
    parts.append(arrow_down(left_x + card_w * 1.5 + gap, row1_y + card_h + 8, row1_y + 190 - 28))
    parts.append(arrow_down(left_x + card_w * 1.5 + gap, row1_y + 190 + card_h + 8, row1_y + 380 - 28))
    mx, my, mw, mh = 980, 200, 850, 380
    parts.append(rect(mx, my, mw, mh, fill=CARD, stroke=BORDER, sw=2, rx=18))
    parts.append(text(mx + mw / 2, my + 58, "Helyreállítási hiba", size=34, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(text(mx + 48, my + 120, "MSE =", size=30, fill=TEXT, weight="700"))
    parts.append(stacked_fraction(mx + 160, my + 105, "(12 − 13)² + (80 − 78)² + (34 − 33)²", "3", size=26, fill=TEXT, width=640))
    parts.append(text(mx + 48, my + 230, "MSE =", size=30, fill=TEXT, weight="700"))
    parts.append(stacked_fraction(mx + 160, my + 215, "1 + 4 + 1", "3", size=28, fill=TEXT, width=280))
    parts.append(text(mx + 500, my + 245, "= 2", size=42, fill=ACCENT, weight="700"))
    parts.append(text(mx + mw / 2, my + 320, "MSE — Mean Squared Error / Átlagos négyzetes hiba", size=24, fill=MUTED, anchor="middle"))
    by = 860
    bw = 860
    bh = 140
    parts.append(rect(90, by, bw, bh, fill=CARD, stroke=PRIMARY_B, sw=2.5, rx=18))
    parts.append(text(120, by + 52, "Tanítás", size=32, fill=ACCENT, weight="700"))
    parts.append(text(120, by + 100, "A modell megtanulja helyreállítani a módosított adatokat.", size=26, fill=TEXT))
    parts.append(rect(970, by, bw, bh, fill=CARD, stroke=PURPLE, sw=2.5, rx=18))
    parts.append(text(1000, by + 52, "Anomáliafelismerés", size=32, fill=PURPLE, weight="700"))
    parts.append(text(1000, by + 100, "Teljes bemenet esetén a nagy helyreállítási hiba gyanús eseményre utalhat.", size=24, fill=TEXT))
    return slide_shell("".join(parts))


def slide_08() -> str:
    parts = [title_block("NeuTraL AD – Felépítés", "Neural Transformation Learning for Anomaly Detection")]
    parts.append(rect(710, 180, 500, 90, fill=CARD, stroke=BORDER, sw=2, rx=14))
    parts.append(text(960, 235, "Eredeti adat", size=30, fill=ACCENT, weight="700", anchor="middle"))
    # four branches
    labels = [
        ("Változatlan", SECONDARY, BORDER),
        ("Átalakítás 1", NEURAL, PURPLE),
        ("Átalakítás 2", NEURAL, PURPLE),
        ("Átalakítás 3", NEURAL, PURPLE),
    ]
    xs = [140, 560, 980, 1400]
    for x, (lab, fill, stroke) in zip(xs, labels):
        parts.append(line(960, 270, x + 170, 340, stroke=ACCENT if lab == "Változatlan" else PURPLE, sw=2.5))
        parts.append(rect(x, 350, 340, 100, fill=fill, stroke=stroke, sw=2.5, rx=14))
        parts.append(text(x + 170, 410, lab, size=28, fill=TEXT if lab != "Változatlan" else MUTED, weight="700", anchor="middle"))
    # merge lines to encoder
    for x in xs:
        parts.append(line(x + 170, 450, 960, 530, stroke=BORDER, sw=2))
    parts.append(rect(710, 530, 500, 90, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=14))
    parts.append(text(960, 585, "Közös kódoló", size=30, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(arrow_down(960, 630, 690))
    parts.append(rect(710, 690, 500, 80, fill=CARD, stroke=ACCENT, sw=2.5, rx=14))
    parts.append(text(960, 740, "Összehasonlítás", size=30, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(arrow_down(960, 780, 840))
    parts.append(rect(710, 840, 500, 80, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=14))
    parts.append(text(960, 890, "Anomáliapontszám", size=30, fill=PURPLE, weight="700", anchor="middle"))
    stmts = [
        "Az eredeti adatból több átalakított változat készül.",
        "A modell összehasonlítja a belső reprezentációkat.",
        "A szokatlan minták magasabb pontszámot kaphatnak.",
    ]
    # put statements as footer strip without crowding connectors - left column under unused space? Use bottom strip
    # Actually architecture fills space - put three short lines at very bottom
    y = 960
    for s in stmts:
        parts.append(text(960, y, s, size=24, fill=MUTED, anchor="middle"))
        y += 34
    return slide_shell("".join(parts))


def slide_09() -> str:
    parts = [title_block("NeuTraL AD – Működés példával", "Tanulás az adatok összehasonlításával")]
    # original
    parts.append(text(960, 180, "Eredeti hálózati adat", size=28, fill=ACCENT, weight="700", anchor="middle"))
    for i, v in enumerate(["10", "20", "30"]):
        x = 780 + i * 130
        parts.append(rect(x, 200, 110, 80, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=12))
        parts.append(text(x + 55, 252, v, size=34, fill=TEXT, weight="700", anchor="middle"))
    # orthogonal connectors: down then left/right then down to branches
    parts.append(line(905, 280, 905, 330, stroke=ACCENT, sw=3))
    parts.append(line(1015, 280, 1015, 330, stroke=PURPLE, sw=3))
    parts.append(line(420, 330, 905, 330, stroke=ACCENT, sw=3))
    parts.append(line(1015, 330, 1500, 330, stroke=PURPLE, sw=3))
    parts.append(line(420, 330, 420, 370, stroke=ACCENT, sw=3))
    parts.append(line(1500, 330, 1500, 370, stroke=PURPLE, sw=3))
    # labels in dedicated space ABOVE cards, not crossed
    parts.append(text(420, 360, "Átalakítás 1", size=26, fill=PURPLE, weight="700", anchor="middle"))
    parts.append(text(1500, 360, "Átalakítás 2", size=26, fill=PURPLE, weight="700", anchor="middle"))
    for i, v in enumerate(["11", "18", "30"]):
        x = 260 + i * 120
        parts.append(rect(x, 390, 100, 74, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=12))
        parts.append(text(x + 50, 438, v, size=30, fill=TEXT, weight="700", anchor="middle"))
    for i, v in enumerate(["8", "24", "27"]):
        x = 1340 + i * 120
        parts.append(rect(x, 390, 100, 74, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=12))
        parts.append(text(x + 50, 438, v, size=30, fill=TEXT, weight="700", anchor="middle"))
    # merge orthogonal
    parts.append(line(420, 464, 420, 510, stroke=ACCENT, sw=3))
    parts.append(line(1500, 464, 1500, 510, stroke=PURPLE, sw=3))
    parts.append(line(420, 510, 1500, 510, stroke=BORDER, sw=3))
    parts.append(line(960, 510, 960, 540, stroke=ACCENT, sw=3))
    parts.append(rect(560, 540, 800, 110, fill=CARD, stroke=ACCENT, sw=2.5, rx=16))
    parts.append(text(960, 585, "Kódolás és összehasonlítás", size=30, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(
        text(
            960,
            625,
            "Az eredeti és az átalakított változatok közötti kapcsolatok vizsgálata.",
            size=22,
            fill=MUTED,
            anchor="middle",
        )
    )
    parts.append(text(960, 700, "Példa — lehetséges pontszámok két különböző eseménynél", size=24, fill=MUTED, anchor="middle"))
    # outcome cards
    parts.append(rect(280, 740, 580, 220, fill=CARD, stroke=POS, sw=2.5, rx=18))
    parts.append(text(570, 820, "0,15", size=56, fill=POS, weight="700", anchor="middle"))
    parts.append(text(570, 880, "Alacsony pontszám", size=28, fill=TEXT, weight="700", anchor="middle"))
    parts.append(text(570, 925, "Megszokott mintázatra utalhat", size=24, fill=MUTED, anchor="middle"))
    parts.append(rect(1060, 740, 580, 220, fill=CARD, stroke=SUS, sw=2.5, rx=18))
    parts.append(text(1350, 820, "1,80", size=56, fill=SUS, weight="700", anchor="middle"))
    parts.append(text(1350, 880, "Magas pontszám", size=28, fill=TEXT, weight="700", anchor="middle"))
    parts.append(text(1350, 925, "Gyanús mintázatra utalhat", size=24, fill=MUTED, anchor="middle"))
    return slide_shell("".join(parts))


def slide_10() -> str:
    parts = [title_block("Modellek összehasonlítása és kiértékelése")]
    stages = [("Tanítás", "Normális adatok"), ("Validáció", "Küszöbérték"), ("Tesztelés", "Vegyes adatok")]
    for i, (a, b) in enumerate(stages):
        x = 180 + i * 560
        parts.append(rect(x, 170, 480, 120, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=16))
        parts.append(text(x + 240, 220, a, size=32, fill=ACCENT, weight="700", anchor="middle"))
        parts.append(text(x + 240, 260, b, size=24, fill=MUTED, anchor="middle"))
        if i < 2:
            parts.append(arrow_right(x + 490, 230, x + 550))
    parts.append(text(960, 340, "Azonos értékelési feltételek", size=26, fill=MUTED, anchor="middle"))
    parts.append(rect(280, 370, 620, 100, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=14))
    parts.append(text(590, 430, "Masked DAE", size=32, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(rect(1020, 370, 620, 100, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=14))
    parts.append(text(1330, 430, "NeuTraL AD", size=32, fill=PURPLE, weight="700", anchor="middle"))
    metrics = [
        ("target", "Recall", "Mennyi támadást ismerek fel?"),
        ("bell", "FPR", "Mennyi normális eseményt jelölök meg tévesen?"),
        ("chart-line", "AUROC / AP", "Mennyire jól különülnek el és rangsorolhatók az anomáliák?"),
        ("timer", "Teljesítmény", "Mennyi idő és erőforrás szükséges?"),
    ]
    positions = [(180, 520), (1000, 520), (180, 760), (1000, 760)]
    for (x, y), (ic, title, body) in zip(positions, metrics):
        parts.append(rect(x, y, 740, 200, fill=CARD, stroke=BORDER, sw=2, rx=16))
        parts.append(icon(ic, x + 36, y + 40, 36, ACCENT, 2.2))
        parts.append(text(x + 100, y + 70, title, size=32, fill=ACCENT, weight="700"))
        # wrap body at word boundaries
        words = body.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if len(trial) > 34:
                lines.append(cur)
                cur = w
            else:
                cur = trial
        if cur:
            lines.append(cur)
        parts.append(tspan_lines(x + 100, y + 120, lines, size=26, fill=TEXT))
    parts.append(
        text(
            960,
            1025,
            "Modellenként külön küszöbérték, közös mérési módszertan.",
            size=26,
            fill=MUTED,
            anchor="middle",
        )
    )
    return slide_shell("".join(parts))


def slide_11() -> str:
    parts = [title_block("Az alkalmazás technikai felépítése")]
    layers = [
        (
            "database",
            "01",
            "Adatkezelési réteg",
            "Betöltés, ellenőrzés, tisztítás és skálázás",
            "pandas · NumPy · Parquet · scikit-learn",
            "Kimenet: Feldolgozott, modellnek átadható adatok",
            PRIMARY_B,
        ),
        (
            "brain",
            "02",
            "Gépi tanulási réteg",
            "Tanítás, felismerés és kiértékelés",
            "PyTorch · Masked DAE · NeuTraL AD",
            "Kimenet: Betanított modellek és anomáliapontszámok",
            PURPLE,
        ),
        (
            "monitor",
            "03",
            "Megjelenítési réteg",
            "Eredmények, szűrés és exportálás",
            "Streamlit",
            "Kimenet: Felhasználó számára értelmezhető eredmények",
            ACCENT,
        ),
    ]
    y = 170
    for i, (ic, num, title, resp, tech, out, stroke) in enumerate(layers):
        parts.append(rect(140, y, 1640, 220, fill=CARD, stroke=stroke, sw=2.5, rx=18))
        parts.append(icon(ic, 180, y + 40, 40, stroke, 2.2))
        parts.append(text(250, y + 70, f"{num}  {title}", size=34, fill=ACCENT, weight="700"))
        parts.append(text(250, y + 115, resp, size=26, fill=TEXT))
        parts.append(line(250, y + 135, 1680, y + 135, stroke=BORDER, sw=1.5))
        parts.append(text(250, y + 170, tech, size=24, fill=MUTED))
        parts.append(text(250, y + 205, out, size=24, fill=TEXT, weight="600"))
        if i < 2:
            parts.append(arrow_down(960, y + 230, y + 270))
        y += 270
    parts.append(
        text(
            960,
            1025,
            "Elkülönített, önállóan fejleszthető és tesztelhető rétegek.  ·  Python · GitHub · pytest",
            size=24,
            fill=MUTED,
            anchor="middle",
        )
    )
    return slide_shell("".join(parts))


def slide_12() -> str:
    parts = [
        title_block("Rendszerarchitektúra", "Tervezett"),
    ]
    # vertical main column left-center, support cards right
    main_x, main_w = 160, 1100
    blocks = [
        (190, "Hálózati adatok", "CSV / Parquet", SECONDARY, BORDER, TEXT),
        (320, "Adatfeldolgozó modul", "pandas · NumPy · RobustScaler", PRIMARY, PRIMARY_B, ACCENT),
    ]
    for y, t, s, fill, stroke, tc in blocks:
        parts.append(rect(main_x, y, main_w, 100, fill=fill, stroke=stroke, sw=2.5, rx=14))
        parts.append(text(main_x + main_w / 2, y + 45, t, size=30, fill=tc, weight="700", anchor="middle"))
        parts.append(text(main_x + main_w / 2, y + 78, s, size=22, fill=MUTED, anchor="middle"))
    parts.append(arrow_down(main_x + main_w / 2, 290, 320))
    parts.append(arrow_down(main_x + main_w / 2, 420, 470))
    # parallel models
    parts.append(rect(main_x, 470, 520, 110, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=14))
    parts.append(text(main_x + 260, 520, "Masked DAE", size=28, fill=PURPLE, weight="700", anchor="middle"))
    parts.append(text(main_x + 260, 555, "PyTorch", size=22, fill=MUTED, anchor="middle"))
    parts.append(rect(main_x + 580, 470, 520, 110, fill=NEURAL, stroke=PURPLE, sw=2.5, rx=14))
    parts.append(text(main_x + 840, 520, "NeuTraL AD", size=28, fill=PURPLE, weight="700", anchor="middle"))
    parts.append(text(main_x + 840, 555, "PyTorch", size=22, fill=MUTED, anchor="middle"))
    # orthogonal merge
    parts.append(line(main_x + 260, 580, main_x + 260, 620, stroke=BORDER, sw=3))
    parts.append(line(main_x + 840, 580, main_x + 840, 620, stroke=BORDER, sw=3))
    parts.append(line(main_x + 260, 620, main_x + 840, 620, stroke=BORDER, sw=3))
    parts.append(line(main_x + main_w / 2, 620, main_x + main_w / 2, 650, stroke=ACCENT, sw=3))
    parts.append(rect(main_x, 650, main_w, 110, fill=PRIMARY, stroke=PRIMARY_B, sw=2.5, rx=14))
    parts.append(text(main_x + main_w / 2, 700, "Kiértékelési modul", size=30, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(text(main_x + main_w / 2, 738, "Pontszámok · Küszöbértékek · Metrikák", size=22, fill=MUTED, anchor="middle"))
    parts.append(arrow_down(main_x + main_w / 2, 760, 810))
    parts.append(rect(main_x, 810, main_w, 110, fill=CARD, stroke=ACCENT, sw=2.5, rx=14))
    parts.append(text(main_x + main_w / 2, 860, "Streamlit felhasználói felület", size=30, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(text(main_x + main_w / 2, 898, "Eredmények · Riasztások · Exportálás", size=22, fill=MUTED, anchor="middle"))
    # support cards
    support = [
        ("layers", "Python", "Egységes fejlesztés"),
        ("brain", "PyTorch", "Egyedi tanulómodellek"),
        ("monitor", "Streamlit", "Gyors felületfejlesztés"),
        ("git-branch", "GitHub + pytest", "Követhetőség és tesztelés"),
    ]
    y = 190
    for ic, t, s in support:
        parts.append(rect(1340, y, 480, 150, fill=CARD, stroke=BORDER, sw=2, rx=14))
        parts.append(icon(ic, 1370, y + 40, 34, ACCENT, 2.1))
        parts.append(text(1430, y + 65, t, size=28, fill=ACCENT, weight="700"))
        parts.append(text(1430, y + 110, s, size=22, fill=MUTED))
        y += 180
    return slide_shell("".join(parts))


def slide_13() -> str:
    parts = [title_block("Technológiai döntések")]
    rows = [
        ("Python", "Egységes fejlesztési környezet"),
        ("pandas / NumPy", "Hatékony adatfeldolgozás"),
        ("PyTorch", "Egyedi neurális hálózatok"),
        ("scikit-learn", "Skálázás és kiértékelés"),
        ("Parquet", "Hatékony adattárolás"),
        ("Streamlit", "Egyszerű elemzőfelület"),
        ("pytest", "Automatizált tesztelés"),
        ("GitHub", "Verziókezelés és dokumentáció"),
    ]
    y = 180
    parts.append(rect(160, y, 1600, 64, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=10))
    parts.append(text(220, y + 42, "Technológia", size=28, fill=ACCENT, weight="700"))
    parts.append(text(820, y + 42, "Feladata és előnye", size=28, fill=ACCENT, weight="700"))
    y += 80
    for tech, role in rows:
        parts.append(rect(160, y, 1600, 70, fill=CARD, stroke=BORDER, sw=1.2, rx=10))
        parts.append(text(220, y + 46, tech, size=28, fill=ACCENT, weight="700"))
        parts.append(text(820, y + 46, role, size=26, fill=TEXT))
        y += 78
    parts.append(
        text(
            960,
            1010,
            "Adatfeldolgozás → Modellek → Kiértékelés → Felület",
            size=28,
            fill=MUTED,
            anchor="middle",
        )
    )
    return slide_shell("".join(parts))


def slide_14() -> str:
    parts = [title_block("Az alkalmazás felületi terve")]
    # 2x2 wireframes
    screens = [
        (80, 160, "database", "1 · Adathalmaz", "upload"),
        (1000, 160, "filter", "2 · Előfeldolgozás", "circle-check"),
        (80, 560, "brain", "3 · Modellek", "play"),
        (1000, 560, "shield-alert", "4 · Anomáliák", "search"),
    ]
    for x, y, hic, title, _ in screens:
        parts.append(rect(x, y, 840, 360, fill=CARD, stroke=BORDER, sw=2, rx=16))
        parts.append(rect(x, y, 840, 52, fill=SECONDARY, stroke=BORDER, sw=1, rx=16))
        # cover bottom round of header
        parts.append(rect(x, y + 30, 840, 22, fill=SECONDARY, stroke="none", sw=0, rx=0))
        parts.append(icon(hic, x + 24, y + 12, 26, ACCENT, 2))
        parts.append(text(x + 70, y + 35, title, size=24, fill=ACCENT, weight="700"))

    # screen 1 content
    x, y = 80, 160
    parts.append(rect(x + 30, y + 80, 360, 140, fill=SECONDARY, stroke=PRIMARY_B, sw=1.5, rx=12))
    parts.append(icon("upload", x + 50, y + 110, 28, MUTED, 2))
    parts.append(text(x + 210, y + 140, "CSV / Parquet betöltése", size=22, fill=MUTED, anchor="middle"))
    parts.append(text(x + 210, y + 180, "CIC-IDS2017", size=24, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(rect(x + 420, y + 80, 390, 140, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=12))
    parts.append(text(x + 440, y + 115, "Oszlopáttekintés", size=20, fill=MUTED))
    parts.append(text(x + 440, y + 150, "FlowDuration · TotPkts", size=20, fill=TEXT))
    parts.append(text(x + 440, y + 180, "TotBytes · Label · …", size=20, fill=TEXT))
    parts.append(rect(x + 30, y + 240, 780, 90, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=12))
    parts.append(text(x + 50, y + 275, "Előnézet", size=20, fill=MUTED))
    parts.append(text(x + 50, y + 310, "120000 · 10 · 850 · Normál", size=20, fill=TEXT))

    # screen 2
    x, y = 1000, 160
    checks = [
        (30, 80, "Oszlopellenőrzés"),
        (430, 80, "Adattisztítás"),
        (30, 150, "Duplikációk kezelése"),
        (430, 150, "Adathalmaz felosztása"),
        (30, 220, "Skálázás"),
    ]
    for dx, dy, lab in checks:
        parts.append(rect(x + dx, y + dy, 370, 55, fill=SECONDARY, stroke=PRIMARY_B, sw=1.5, rx=10))
        parts.append(icon("circle-check", x + dx + 16, y + dy + 14, 22, POS, 2))
        parts.append(text(x + dx + 55, y + dy + 36, lab, size=20, fill=TEXT))
    parts.append(rect(x + 430, y + 220, 370, 100, fill=PRIMARY, stroke=PRIMARY_B, sw=2, rx=12))
    parts.append(text(x + 450, y + 265, "Feldolgozási összefoglaló", size=20, fill=ACCENT, weight="700"))
    parts.append(text(x + 450, y + 300, "train / val / test kész", size=20, fill=TEXT))

    # screen 3
    x, y = 80, 560
    parts.append(rect(x + 30, y + 80, 360, 140, fill=SECONDARY, stroke=PRIMARY_B, sw=2, rx=12))
    parts.append(text(x + 50, y + 120, "Masked DAE", size=24, fill=ACCENT, weight="700"))
    parts.append(rect(x + 50, y + 145, 120, 40, fill=PRIMARY, stroke=PRIMARY_B, sw=1.5, rx=8))
    parts.append(icon("play", x + 65, y + 153, 20, TEXT, 2))
    parts.append(text(x + 115, y + 172, "Futtatás", size=18, fill=TEXT))
    parts.append(rect(x + 420, y + 80, 390, 140, fill=SECONDARY, stroke=PURPLE, sw=2, rx=12))
    parts.append(text(x + 440, y + 120, "NeuTraL AD", size=24, fill=PURPLE, weight="700"))
    parts.append(rect(x + 440, y + 145, 120, 40, fill=NEURAL, stroke=PURPLE, sw=1.5, rx=8))
    parts.append(icon("play", x + 455, y + 153, 20, TEXT, 2))
    parts.append(text(x + 505, y + 172, "Futtatás", size=18, fill=TEXT))
    # chart mockup
    parts.append(rect(x + 30, y + 240, 780, 90, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=12))
    parts.append(text(x + 50, y + 270, "Példa összehasonlítás", size=18, fill=MUTED))
    # bars
    for i, (hgt, col) in enumerate([(40, PRIMARY_B), (28, PURPLE), (34, PRIMARY_B), (22, PURPLE)]):
        bx = x + 80 + i * 160
        parts.append(rect(bx, y + 310 - hgt, 50, hgt, fill=col, stroke="none", sw=0, rx=4))

    # screen 4
    x, y = 1000, 560
    parts.append(rect(x + 30, y + 80, 520, 48, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=10))
    parts.append(icon("search", x + 45, y + 92, 22, MUTED, 2))
    parts.append(text(x + 85, y + 112, "Keresés / szűrés…", size=20, fill=MUTED))
    parts.append(rect(x + 570, y + 80, 240, 48, fill=PRIMARY, stroke=PRIMARY_B, sw=2, rx=10))
    parts.append(icon("download", x + 595, y + 92, 22, TEXT, 2))
    parts.append(text(x + 640, y + 112, "Export", size=20, fill=TEXT, weight="700"))
    parts.append(rect(x + 30, y + 150, 780, 180, fill=SECONDARY, stroke=BORDER, sw=1.5, rx=12))
    parts.append(text(x + 50, y + 185, "Esemény", size=18, fill=MUTED))
    parts.append(text(x + 520, y + 185, "Pontszám", size=18, fill=MUTED))
    for i, (flow, score) in enumerate([("Flow-01", "0,94"), ("Flow-02", "0,87"), ("Flow-03", "0,76")]):
        yy = y + 220 + i * 35
        parts.append(text(x + 50, yy, flow, size=22, fill=TEXT))
        parts.append(text(x + 560, yy, score, size=22, fill=SUS, weight="700"))

    parts.append(text(960, 1025, "Tervezett felhasználói felület · Streamlit", size=26, fill=MUTED, anchor="middle"))
    return slide_shell("".join(parts))


def slide_15() -> str:
    parts = [
        title_block("A megvalósítás lépései", "Második féléves terv"),
    ]
    cards = [
        ("database", "01", "Adatok előkészítése", "Adathalmaz, tisztítás, skálázás", "Használható tanító- és tesztadatok"),
        ("brain", "02", "Modellek megvalósítása", "Masked DAE és NeuTraL AD fejlesztése", "Két működő, betanított modell"),
        ("chart-line", "03", "Tudományos kiértékelés", "Kísérletek, metrikák, összehasonlítás", "Mérési eredmények és következtetések"),
        ("monitor", "04", "Alkalmazás véglegesítése", "Felület, integráció, tesztelés", "Működő és dokumentált alkalmazás"),
    ]
    positions = [(100, 200), (1000, 200), (100, 580), (1000, 580)]
    for (x, y), (ic, num, title, body, deliver) in zip(positions, cards):
        parts.append(rect(x, y, 820, 300, fill=CARD, stroke=PRIMARY_B, sw=2.5, rx=18))
        parts.append(icon(ic, x + 40, y + 40, 36, ACCENT, 2.2))
        parts.append(text(x + 100, y + 70, f"{num}  {title}", size=30, fill=ACCENT, weight="700"))
        parts.append(text(x + 40, y + 140, body, size=24, fill=TEXT))
        parts.append(line(x + 40, y + 175, x + 780, y + 175, stroke=BORDER, sw=1.5))
        parts.append(text(x + 40, y + 230, "Eredmény", size=22, fill=MUTED))
        parts.append(text(x + 40, y + 270, deliver, size=26, fill=ACCENT, weight="700"))
    return slide_shell("".join(parts))


def slide_16() -> str:
    parts = [title_block("Kockázatok és összefoglalás")]
    rows = [
        ("database", "Adatminőség", "Ellenőrzés és tisztítás"),
        ("shield-check", "Adatszivárgás", "Elkülönített tanítás, validáció és tesztelés"),
        ("bell-ring", "Téves riasztások", "Validációs küszöbérték"),
        ("cpu", "Erőforrásigény", "Teljesítménymérés és optimalizálás"),
        ("scan-search", "Ismeretlen támadások", "Általánosítási képesség vizsgálata"),
    ]
    y = 170
    for ic, risk, fix in rows:
        parts.append(rect(140, y, 1640, 88, fill=CARD, stroke=BORDER, sw=2, rx=14))
        parts.append(icon(ic, 175, y + 26, 34, RISK, 2.2))
        parts.append(text(240, y + 55, risk, size=28, fill=TEXT, weight="700"))
        parts.append(text(820, y + 55, "→", size=28, fill=ACCENT, weight="700"))
        parts.append(text(900, y + 55, fix, size=26, fill=TEXT))
        y += 100
    parts.append(rect(240, 720, 1440, 200, fill=CARD, stroke=ACCENT, sw=3, rx=18))
    parts.append(text(960, 780, "A projekt végső célja", size=32, fill=ACCENT, weight="700", anchor="middle"))
    parts.append(
        tspan_lines(
            960,
            840,
            [
                "Egy működő hálózati anomáliafelismerő alkalmazás,",
                "két önfelügyelt modell tudományos összehasonlításával.",
            ],
            size=26,
            fill=TEXT,
            anchor="middle",
        )
    )
    parts.append(text(960, 1000, "Köszönöm a figyelmet!", size=34, fill=ACCENT, weight="700", anchor="middle"))
    return slide_shell("".join(parts))


GENERATORS = {
    1: slide_01,
    2: slide_02,
    3: slide_03,
    4: slide_04,
    5: slide_05,
    6: slide_06,
    7: slide_07,
    8: slide_08,
    9: slide_09,
    10: slide_10,
    11: slide_11,
    12: slide_12,
    13: slide_13,
    14: slide_14,
    15: slide_15,
    16: slide_16,
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for n, fn in GENERATORS.items():
        svg = fn()
        path = OUT / f"slide-{n:02d}.svg"
        path.write_text(svg, encoding="utf-8")
        # basic checks
        assert 'viewBox="0 0 1920 1080"' in svg
        assert BG in svg
        print(f"wrote {path.name} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
