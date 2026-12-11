#!/usr/bin/env python3
"""Build the 11 KINETIKK SVG diagrams. Palette only: Carbon #141414,
Paper #F4F4F2, Volt Yellow #DFFF00, Titanium #8E9299.
Fonts: Archivo/Neue Haas Grotesk (display, ALL-CAPS, -3% tracking), IBM Plex Mono (technical).
No shadows, no gradients, no rounded container strokes.
The portal icon is the K-portal: an angular K monogram on a 12x12 grid —
vertical stem, upper arm +45 deg, lower leg -45 deg, sharp articulation point.
In lockups its height is 0.9X where X = wordmark cap-height."""
import pathlib, math
OUT = pathlib.Path(__file__).resolve().parent / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)
INK = "#141414"; PAPER = "#F4F4F2"; VOLT = "#DFFF00"; TIT = "#8E9299"
MUT = "#8E9299"; FAINT = "#B9BBB8"; LINE = "#D8D8D4"; GREY = "#C9C9C4"; GREY2 = "#E9E9E7"; GREY3 = "#6E7278"
DISP = "Archivo, 'Neue Haas Grotesk', 'Helvetica Neue', Arial, sans-serif"
MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def svg(w, h, body, bg=PAPER):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">\n<rect width="{w}" height="{h}" fill="{bg}"/>\n{body}\n</svg>\n'''

def figlabel(x, y, txt):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{INK}">{esc(txt)}</text>'

def mono(x, y, s, size=16, fill=INK, anchor="start", ls="1.5", weight="400"):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def disp(x, y, s, size=100, fill=INK, anchor="start", ls="-3", weight="700"):
    return f'<text x="{x}" y="{y}" font-family="{DISP}" font-size="{size}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>'

def k_mark(x, y, h, fill=INK):
    """Angular K monogram: (x,y) top-left, height h. Stem + two 45deg arms from one articulation point."""
    sw = max(6, h * 0.16)
    jx, jy = x + sw, y + h * 0.52
    arm_len = h * 0.78
    return (
        f'<rect x="{x:.0f}" y="{y:.0f}" width="{sw:.0f}" height="{h:.0f}" fill="{fill}"/>'
        f'<rect x="{jx:.0f}" y="{jy - sw:.0f}" width="{arm_len:.0f}" height="{sw:.0f}" fill="{fill}" transform="rotate(-45 {jx:.0f} {jy:.0f})"/>'
        f'<rect x="{jx:.0f}" y="{jy:.0f}" width="{arm_len:.0f}" height="{sw:.0f}" fill="{fill}" transform="rotate(45 {jx:.0f} {jy:.0f})"/>'
    )

def k_small(cx, cy, h, fill=INK):
    """K centred at (cx,cy) roughly: width ~0.85h."""
    return k_mark(cx - h * 0.42, cy - h / 2, h, fill)

# ---- 02.1 k-lockup 1600x500 ----
b = []
b.append(figlabel(64, 52, "FIG 02.1 — PRIMARY HORIZONTAL LOCKUP"))
b.append('<rect x="217" y="86" width="1000" height="330" fill="none" stroke="#B9BBB8" stroke-width="1" stroke-dasharray="6 5"/>')
b.append(mono(217, 78, "CLEAR SPACE — 1 K-PORTAL-HEIGHT", 13, FAINT))
b.append(k_mark(300, 196, 110))
b.append(disp(520, 312, "KINETIKK", 170).replace("<text ", '<text textLength="560" lengthAdjust="spacingAndGlyphs" '))
b.append(f'<text x="1096" y="222" font-family="{MONO}" font-size="42" fill="{INK}">®</text>')
b.append(f'<line x1="430" y1="345" x2="520" y2="345" stroke="{INK}" stroke-width="2"/><line x1="430" y1="339" x2="430" y2="351" stroke="{INK}" stroke-width="2"/><line x1="520" y1="339" x2="520" y2="351" stroke="{INK}" stroke-width="2"/>')
b.append(mono(475, 372, "0.5X", 15, INK, "middle"))
b.append(f'<line x1="270" y1="196" x2="270" y2="306" stroke="{INK}" stroke-width="2"/><line x1="264" y1="196" x2="276" y2="196" stroke="{INK}" stroke-width="2"/><line x1="264" y1="306" x2="276" y2="306" stroke="{INK}" stroke-width="2"/>')
b.append(f'<text x="248" y="251" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{INK}" text-anchor="middle" transform="rotate(-90 248 251)">0.9X = K-PORTAL HEIGHT</text>')
b.append(mono(64, 478, "K-PORTAL 0.5X LEFT OF WORDMARK · OPTICALLY CENTRED TO CAP-CENTRE · MIN. 16 PX / 6 MM", 13, MUT))
(OUT / "k-lockup.svg").write_text(svg(1600, 500, "\n".join(b)))

# ---- 02.2 k-mantra-lockup 1600x420 ----
b = []
b.append(figlabel(64, 52, "FIG 02.2 — MANTRA LOCKUP"))
b.append(k_mark(260, 164, 74))
b.append(disp(400, 242, "KINETIKK", 114).replace("<text ", '<text textLength="380" lengthAdjust="spacingAndGlyphs" '))
b.append(f'<text x="796" y="180" font-family="{MONO}" font-size="34" fill="{INK}">®</text>')
b.append(f'<rect x="846" y="160" width="4" height="82" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(mono(848, 300, "2 PT", 13, INK, "middle"))
b.append(f'<text x="888" y="228" font-family="{MONO}" font-size="44" letter-spacing="6.2" fill="{INK}">ARTICULATED.</text>')
b.append(mono(64, 380, "DIVIDER FULL CAP-HEIGHT · 0.5X OFFSET · TERMINAL FULL STOP MANDATORY", 13, MUT))
(OUT / "k-mantra-lockup.svg").write_text(svg(1600, 420, "\n".join(b)))

# ---- 02.3 misuse grid 1600x900, 3x2 ----
def mini_k(cx, cy, h, fill=INK, transform=""):
    g = k_small(cx - 150, cy, h, fill)
    return f'<g transform="{transform}">{g}</g>' if transform else g

panels = [
    ("1 · TILT (8°)", "tilt"), ("2 · HORIZONTAL STRETCH", "stretch"), ("3 · DROP SHADOW", "shadow"),
    ("4 · NEXT TO THE WORD “WARM”", "warm"), ("5 · USED AS A BULLET POINT", "bullet"), ("6 · RE-COLOURED VOLT YELLOW", "recolour"),
]
b = [figlabel(64, 52, "FIG 02.3 — LOCKUP MISUSE GRID")]
pw, ph = 480, 360
for i, (cap, kind) in enumerate(panels):
    ox = 64 + (i % 3) * (pw + 32); oy = 84 + (i // 3) * (ph + 32)
    b.append(f'<rect x="{ox}" y="{oy}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')
    b.append(f'<rect x="{ox}" y="{oy}" width="120" height="10" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
    cx, cy = ox + pw // 2, oy + ph // 2 - 10
    if kind == "tilt":
        b.append(f'<g transform="rotate(8 {cx} {cy})">{k_small(cx - 190, cy, 64)}{disp(cx - 90, cy + 22, "KINETIKK", 44)}</g>')
    elif kind == "stretch":
        b.append(f'<g transform="translate({cx - 190} {cy - 32}) scale(1.6 1)">{k_small(0, 32, 64)}</g>{disp(cx - 40, cy + 22, "KINETIKK", 44)}')
    elif kind == "shadow":
        b.append(k_small(cx - 190 + 10, cy + 10, 64, GREY) + k_small(cx - 190, cy, 64) + disp(cx - 90, cy + 22, "KINETIKK", 44))
    elif kind == "warm":
        b.append(k_small(cx - 190, cy, 64) + disp(cx - 90, cy + 22, "KINETIKK", 44) + mono(cx - 90, cy + 62, "WARM", 30, MUT))
    elif kind == "bullet":
        b.append(mono(ox + 40, cy + 10, "•", 40) + k_small(cx - 120, cy, 48) + disp(cx - 30, cy + 18, "KINETIKK", 36))
    else:
        b.append(k_small(cx - 190, cy, 64, VOLT) + disp(cx - 90, cy + 22, "KINETIKK", 44, fill=VOLT))
        b.append(f'<rect x="{ox + 60}" y="{cy - 40}" width="360" height="80" fill="none" stroke="{INK}" stroke-width="1"/>')
    b.append(mono(ox + 16, oy + ph - 18, cap, 14, INK))
    # red X over each panel
    b.append(f'<line x1="{ox + pw - 46}" y1="{oy + 18}" x2="{ox + pw - 18}" y2="{oy + 46}" stroke="#C8102E" stroke-width="4"/><line x1="{ox + pw - 18}" y1="{oy + 18}" x2="{ox + pw - 46}" y2="{oy + 46}" stroke="#C8102E" stroke-width="4"/>')
(OUT / "lockup-misuse-grid.svg").write_text(svg(1600, 900, "\n".join(b)))

# ---- 03.1 index-anatomy 1600x520 ----
b = [figlabel(64, 52, "FIG 03.1 — BROADCAST INDEX BAR ANATOMY")]
b.append(f'<rect x="180" y="150" width="4" height="90" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(f'<rect x="1420" y="150" width="4" height="90" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(f'<line x1="184" y1="195" x2="1420" y2="195" stroke="{INK}" stroke-width="1"/>')
b.append(disp(800, 215, "4,200 M · −8°C · OVERCAST", 44, anchor="middle"))
b.append(mono(182, 140, "2 PT TICK", 13, INK, "middle"))
b.append(mono(1422, 140, "2 PT TICK", 13, INK, "middle"))
b.append(mono(800, 285, "0.5X MIN PADDING · CAP-HEIGHT + 20% · MONO +18% TRACKING", 14, MUT, "middle"))
b.append(f'<rect x="180" y="360" width="4" height="60" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(f'<rect x="700" y="360" width="4" height="60" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(disp(440, 405, "ARTICULATED", 40, anchor="middle"))
b.append(mono(800, 400, "FILLED EXAMPLE — TELEMETRY BETWEEN TICKS", 14, MUT))
b.append(f'<line x1="900" y1="400" x2="1500" y2="400" stroke="#C8102E" stroke-width="3"/>')
b.append(mono(1200, 440, "WRONG — INTRUSIVE TICK-MARK THROUGH THE WORD", 14, "#C8102E", "middle"))
(OUT / "index-anatomy.svg").write_text(svg(1600, 520, "\n".join(b)))

# ---- 03.2 topographic-overlay 1600x900 ----
b = [figlabel(64, 52, "FIG 03.2 — TOPOGRAPHIC OVERLAY SPECIMEN")]
for i, (cx, cy, rx, ry) in enumerate([(800, 620, 700, 260), (800, 620, 560, 200), (800, 620, 420, 150), (800, 620, 280, 100), (800, 620, 150, 55)]):
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
for i in range(5):
    y = 300 + i * 90
    b.append(f'<path d="M64 {y} C 400 {y - 40}, 900 {y + 40}, 1536 {y - 20}" fill="none" stroke="{INK}" stroke-width="1" opacity="0.12"/>')
b.append(f'<rect x="550" y="120" width="500" height="140" fill="{PAPER}" stroke="{TIT}" stroke-width="1" stroke-dasharray="6 5"/>')
b.append(mono(800, 190, "MASKED CLEAR FIELD — 1 K-PORTAL-HEIGHT", 14, MUT, "middle"))
b.append(mono(800, 220, "LOCKUP SITS HERE, CONTOURS NEVER ENTER", 14, MUT, "middle"))
b.append(mono(64, 860, "CONTOURS 0.5 PT · 10–14% OPACITY · NO CLOSED ISLAND SMALLER THAN A K-PORTAL-HEIGHT", 13, MUT))
(OUT / "topographic-overlay.svg").write_text(svg(1600, 900, "\n".join(b)))

# ---- 04.1 type-specimen 1600x900 ----
b = [figlabel(64, 52, "FIG 04.1 — TYPE SPECIMEN")]
rows = [
    ("H1 — SECTION TITLE", "ARTICULATED.", 72, "BOLD · 48 PT · −3% · ALL-CAPS"),
    ("H2", "MODULAR WIND-TUNNEL OUTERWEAR", 40, "BOLD · 24 PT · −3% · ALL-CAPS"),
    ("H3", "THE K-PORTAL IS A JOINT", 26, "BOLD · 14 PT · −1% · ALL-CAPS"),
    ("LEDE", "Every panel moves exactly as designed.", 24, "BOOK · 11 PT · 0 · SENTENCE CASE"),
    ("BODY", "The garment is a building worn at altitude.", 20, "BOOK · 9.5 PT · 0 · SENTENCE CASE"),
    ("CAPTION", "Fig 04.1 — Display ladder, tracking at the margin.", 16, "BOOK · 7 PT · +2% · SENTENCE CASE"),
]
y = 130
for label, txt, size, ann in rows:
    b.append(mono(64, y, label, 13, MUT))
    b.append(disp(300, y + 8, txt, size) if "LEDE" not in label and "BODY" not in label and "CAPTION" not in label else
             f'<text x="300" y="{y + 8}" font-family="{DISP}" font-size="{size}" fill="{INK}">{esc(txt)}</text>')
    b.append(mono(1560, y, ann, 12, MUT, "end"))
    y += 96
b.append(f'<line x1="64" y1="720" x2="1536" y2="720" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64, 760, "PROHIBITED:", 14, INK))
for i, t in enumerate(["Sentence case headline", "Positive tracking", "Wrong trademark ™"]):
    yy = 800 + i * 0  # single row
    b.append(f'<text x="{300 + i * 420}" y="800" font-family="{DISP}" font-size="22" fill="{INK}">{esc(t)}</text>')
    b.append(f'<line x1="{300 + i * 420}" y1="792" x2="{300 + i * 420 + 300}" y2="792" stroke="#C8102E" stroke-width="3"/>')
b.append(mono(64, 860, "NUMBERS IN MONO · ONE H1 PER PAGE · NO HEADING SKIPS", 13, MUT))
(OUT / "type-specimen.svg").write_text(svg(1600, 900, "\n".join(b)))

# ---- 05.1 volume-tiers 1600x700 ----
b = [figlabel(64, 52, "FIG 05.1 — COLOR & VOLUME TIERS")]
tiers = [
    ("LOW", 90, 10, 0, "LOOKBOOK / FIELD RECORD — PHOTOGRAPHY SPEAKS"),
    ("MEDIUM", 60, 30, 10, "COMMERCE / DOCUMENTATION — THIS SITE"),
    ("HIGH", 0, 20, 80, "ALERTS / DROPS / STORM WARNINGS"),
]
y = 110
for name, photo, carbon, volt, ctx in tiers:
    b.append(mono(64, y + 28, name, 20, INK, weight="600"))
    x = 220
    if photo:
        b.append(f'<rect x="{x}" y="{y}" width="{photo * 11}" height="56" fill="{GREY}"/>')
        b.append(mono(x + photo * 11 / 2, y + 34, f"PHOTO {photo}%", 14, INK, "middle"))
        x += photo * 11
    if carbon:
        b.append(f'<rect x="{x}" y="{y}" width="{carbon * 11}" height="56" fill="{INK}"/>')
        b.append(mono(x + carbon * 11 / 2, y + 34, f"{carbon}%", 14, PAPER, "middle"))
        x += carbon * 11
    if volt:
        b.append(f'<rect x="{x}" y="{y}" width="{volt * 11}" height="56" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
        b.append(mono(x + volt * 11 / 2, y + 34, f"{volt}%", 14, INK, "middle"))
    b.append(mono(220, y + 84, ctx, 13, MUT))
    y += 150
b.append(mono(64, 640, "VOLUME ESCALATES, IT DOES NOT BLEND · HIGH = VOLT GROUND, CARBON TYPE, NO PHOTOGRAPHY", 13, MUT))
(OUT / "volume-tiers.svg").write_text(svg(1600, 700, "\n".join(b)))

# ---- 06.2 zdepth-framing 1600x900 ----
b = [figlabel(64, 52, "FIG 06.2 — Z-DEPTH FRAMING")]
b.append(f'<polygon points="64,900 64,640 500,560 900,660 1200,600 1536,700 1536,900" fill="{GREY3}"/>')
b.append(mono(200, 820, "FOREGROUND RIDGE ≥ 18%", 14, PAPER))
b.append(f'<rect x="640" y="380" width="320" height="420" fill="{INK}"/>')
b.append(mono(800, 600, "SUBJECT", 16, PAPER, "middle"))
b.append(f'<polygon points="64,420 400,300 800,380 1200,300 1536,400 1536,180 64,180" fill="{GREY}" opacity="0.55"/>')
b.append(mono(800, 260, "BACKGROUND RIDGE + PAPER SKY", 14, MUT, "middle"))
b.append(k_mark(700, 420, 180, VOLT))
b.append(f'<line x1="140" y1="520" x2="620" y2="520" stroke="{INK}" stroke-width="1"/>')
b.append(mono(140, 500, "FOREGROUND ≥ 18%", 13, INK))
b.append(mono(1080, 500, "K-PORTAL HEIGHT = 0.9X", 13, INK))
# wind-flow arrows
for (ax, ay) in [(1050, 420), (1150, 470), (1250, 430)]:
    b.append(f'<line x1="{ax}" y1="{ay}" x2="{ax + 110}" y2="{ay}" stroke="{VOLT}" stroke-width="5"/><polygon points="{ax + 110},{ay - 10} {ax + 110},{ay + 10} {ax + 132},{ay}" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(mono(1050, 400, "WIND-FLOW ARROWS — VOLT, OVER SHOULDERS, NEVER ACROSS THE FACE", 13, INK))
b.append(mono(64, 860, "THREE PLANES · SUBJECT SHARP · PORTAL OVERLAPS MIDGROUND", 13, MUT))
(OUT / "zdepth-framing.svg").write_text(svg(1600, 900, "\n".join(b)))

# ---- 07.1 index-glide-storyboard 1600x700 ----
b = [figlabel(64, 52, "FIG 07.1 — INDEX GLIDE STORYBOARD")]
for i in range(6):
    ox = 64 + i * 252
    b.append(f'<rect x="{ox}" y="110" width="220" height="300" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')
    tx = ox + 20 + i * 30
    b.append(f'<rect x="{tx}" y="200" width="4" height="70" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
    b.append(mono(ox + 110, 250, "ARTICULATED", 13, INK, "middle"))
    b.append(mono(ox + 110, 380, f"FRAME {i + 1}", 13, MUT, "middle"))
b.append(f'<path d="M100 520 C 500 470, 900 560, 1500 480" fill="none" stroke="{INK}" stroke-width="2"/>')
b.append(mono(100, 500, "EASING — CUBIC-BEZIER(.22,.61,.36,1)", 13, INK))
b.append(f'<rect x="1480" y="110" width="10" height="300" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64, 640, "MIN VELOCITY 4% · NEVER 0 · SEAMLESS LOOP, NO VISIBLE RESET", 13, MUT))
(OUT / "index-glide-storyboard.svg").write_text(svg(1600, 700, "\n".join(b)))

# ---- 08.1 labels-exploded 1600x1100 ----
b = [figlabel(64, 52, "FIG 08.1 — LABELS EXPLODED VIEW")]
# (a) zipper pull
b.append(mono(64, 120, "(A) WATERPROOF ZIPPER PULL", 16, INK, weight="600"))
b.append(f'<rect x="120" y="160" width="60" height="180" rx="0" fill="{INK}"/>')
b.append(k_small(150, 250, 40, PAPER))
b.append(f'<line x1="150" y1="340" x2="150" y2="420" stroke="{VOLT}" stroke-width="6"/>')
b.append(mono(220, 220, "MOULDED CARBON PULL", 14, INK))
b.append(mono(220, 250, "K-PORTAL EMBOSSED, 6 MM", 14, MUT))
b.append(mono(220, 280, "VOLT CORD LOOP, 3 MM", 14, MUT))
# (b) woven collar label
b.append(mono(700, 120, "(B) WOVEN COLLAR LABEL", 16, INK, weight="600"))
b.append(f'<rect x="700" y="160" width="420" height="150" fill="{INK}"/>')
b.append(k_small(790, 235, 60, PAPER))
b.append(disp(850, 245, "KINETIKK", 44, fill=PAPER))
b.append(mono(850, 285, "YOU ARE NOW ARTICULATED.", 13, PAPER))
b.append(mono(700, 350, "SATIN RIBBON 40 × 18 MM · DAMASK · PAPER THREAD", 13, MUT))
# (c) care tag
b.append(mono(64, 500, "(C) SEAM-SEALED CARE TAG", 16, INK, weight="600"))
b.append(f'<rect x="64" y="540" width="420" height="220" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')
for i, ln in enumerate(["WASH COLD.", "ARTICULATED AT 4,200 M.", "3-LAYER · TAPED SEAMS.", "MADE FOR THE RIDGE."]):
    b.append(mono(90, 590 + i * 42, ln, 16, INK))
b.append(mono(520, 600, "IBM PLEX MONO 6 PT · +4%", 14, MUT))
b.append(mono(520, 630, "SEAM-SEALED, NOT STITCHED", 14, MUT))
b.append(mono(520, 660, "THROUGH THE MEMBRANE", 14, MUT))
# (d) hem tab
b.append(mono(700, 500, "(D) EXTERIOR HEM TAB", 16, INK, weight="600"))
b.append(f'<rect x="700" y="540" width="150" height="150" fill="{VOLT}" stroke="{INK}" stroke-width="1"/>')
b.append(k_small(775, 615, 80, INK))
b.append(mono(890, 600, "12 × 12 MM · VOLT GROUND", 14, INK))
b.append(mono(890, 630, "K-PORTAL 6 MM · PAPER THREAD", 14, MUT))
b.append(mono(890, 660, "BOTTOM LEFT HEM, 25 MM", 14, MUT))
b.append(mono(890, 690, "FROM SIDE SEAM", 14, MUT))
b.append(f'<line x1="64" y1="860" x2="1536" y2="860" stroke="{INK}" stroke-width="1"/>')
b.append(mono(64, 900, "DIMENSIONS IN MONO · STITCH / BARTACK AS HAIRLINES · LOCKUP FIRST, REMINDER SECOND", 13, MUT))
b.append(mono(64, 1040, "QUALITY GATE: LABEL CENTRED ±1 MM · LEGIBLE AT 300 MM / 400 LUX · K-PORTAL STRAIGHT AT 45°", 13, MUT))
(OUT / "labels-exploded.svg").write_text(svg(1600, 1100, "\n".join(b)))

# ---- 09.1 cobrand-lockup 1600x700 ----
b = [figlabel(64, 52, "FIG 09.1 — CO-BRAND LOCKUP")]
b.append(k_mark(120, 180, 90))
b.append(disp(280, 255, "KINETIKK", 110).replace("<text ", '<text textLength="360" lengthAdjust="spacingAndGlyphs" '))
b.append(f'<rect x="700" y="180" width="2" height="90" fill="{INK}"/>')
b.append(mono(760, 240, "PARTNER", 44, MUT))
b.append(mono(64, 330, "KINETIKK AT 1.2X · 1 PT RULE, ONE K-PORTAL-HEIGHT · PARTNER AT 1.0X", 13, MUT))
b.append(mono(64, 400, "STACKED VARIANT", 14, INK, weight="600"))
b.append(k_small(200, 470, 48))
b.append(disp(280, 480, "KINETIKK", 52))
b.append(mono(280, 520, "PARTNER", 24, MUT))
b.append(mono(700, 470, "EQUAL SIZING — PROHIBITED", 16, "#C8102E", weight="600"))
b.append(disp(700, 540, "KINETIKK = PARTNER", 36, fill="#C8102E"))
b.append(f'<line x1="690" y1="500" x2="1250" y2="560" stroke="#C8102E" stroke-width="4"/>')
b.append(mono(64, 640, "CLEAR SPACE ONE K-PORTAL-HEIGHT AROUND THE COMPOSITE · MIN. WIDTH 120 PX / 40 MM", 13, MUT))
(OUT / "cobrand-lockup.svg").write_text(svg(1600, 700, "\n".join(b)))

print("wrote 11 SVGs to", OUT)
