#!/usr/bin/env python3
"""BloomShield senior-project deck (midterm), rebuilt in the product's real design system.

RUN WITH THE PROJECT VENV:
    cd "/root/bloomshield Latest" && /root/venv/bin/python data/scripts/build_senior_deck.py
    (it needs matplotlib? no - it needs python-pptx + Pillow, both in /root/venv)

Then verify:
    /root/venv/bin/python data/scripts/check_deck_layout.py

BRIEF (the examiner's list IS the spine; the item number is in every eyebrow):
  1 Problem considered
  2 Market study, and the Business Model Canvas
  3 Literature review - the studies' outcomes, and the gap each one leaves
  4 The gap, derived from 2 and 3, with the SDG and Saudi Vision 2030 alignment
  5 Problem definition, then the objectives of the software
  6 Gantt chart, project components, requirements analysis, use cases, traceability matrix

DESIGN SYSTEM - taken from the deployed product's own stylesheet, webapp/src/app/globals.css:
this is a LIGHT WARM editorial theme, not a dark one:
    bg #faf9f5 · panel #ffffff · soft #f5f3ee · line #e7e4da
    ink #1f1e1d · soft ink #3d3b38 · muted #6f6d66
    accent #c96442 (terracotta) · accent-soft #f3e3dc
    blue #3f6d9e · green #4a7a5c · amber #b07d2b · red #a8443a
Type matches the product too: the product sets headings in
"Iowan Old Style, Palatino Linotype, Palatino, Georgia, serif" - so headings here are P052 (URW's
Palatino), which the box has, and body is IBM Plex Sans.

EVERY NUMBER is measured, published, or labelled a planning assumption.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

ROOT = Path("/root/bloomshield Latest")
OUT = ROOT / "docs/SeniorProject/BloomShield_Senior_Project.pptx"
FIG = ROOT / "docs/SeniorProject/figures"

# ---- product tokens ----
BG = RGBColor(0xFA, 0xF9, 0xF5)
PANEL = RGBColor(0xFF, 0xFF, 0xFF)
SOFT = RGBColor(0xF5, 0xF3, 0xEE)
LINE = RGBColor(0xE7, 0xE4, 0xDA)
LINE_STRONG = RGBColor(0xD9, 0xD5, 0xC7)
INK = RGBColor(0x1F, 0x1E, 0x1D)
SOFT_INK = RGBColor(0x3D, 0x3B, 0x38)
MUTED = RGBColor(0x6F, 0x6D, 0x66)
ACCENT = RGBColor(0xC9, 0x64, 0x42)
ACCENT_SOFT = RGBColor(0xF3, 0xE3, 0xDC)
BLUE = RGBColor(0x3F, 0x6D, 0x9E)
GREEN = RGBColor(0x4A, 0x7A, 0x5C)
AMBER = RGBColor(0xB0, 0x7D, 0x2B)
RED = RGBColor(0xA8, 0x44, 0x3A)

SERIF = "P052"          # the product's Palatino family
SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

W, H = Inches(13.333), Inches(7.5)
M = Inches(0.82)
CW = W - 2 * M

prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]


# ---------------------------------------------------------------- primitives
def slide(rule=True):
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG
    bg.line.fill.background(); bg.shadow.inherit = False
    if rule:
        r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, M, Inches(0.50), CW, Inches(0.014))
        r.fill.solid(); r.fill.fore_color.rgb = LINE_STRONG
        r.line.fill.background(); r.shadow.inherit = False
    return s


def rect(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None, lw=Pt(0.75)):
    sh = s.shapes.add_shape(shape, x, y, w, h)
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line; sh.line.width = lw
    sh.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    return sh


def card(s, x, y, w, h, fill=PANEL, line=LINE, radius=0.035):
    return rect(s, x, y, w, h, fill=fill, line=line,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius)


def arrow(s, x, y, w, color, h=Inches(0.20)):
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x, y, w, h)
    a.fill.solid(); a.fill.fore_color.rgb = color
    a.line.fill.background(); a.shadow.inherit = False
    return a


def text(s, x, y, w, h, runs, size=14.5, color=SOFT_INK, font=SANS, bold=False, align=PP_ALIGN.LEFT,
         spacing=None, line_spacing=1.30, anchor=MSO_ANCHOR.TOP, space_after=0, italic=False):
    tb = s.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(runs, str):
        paras = [[(runs, {})]]
    elif runs and isinstance(runs[0], tuple):
        paras = [runs]
    else:
        paras = runs
    for pi, para in enumerate(paras):
        p = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        for t, ov in para:
            r = p.add_run(); r.text = t
            f = r.font
            f.name = ov.get("font", font)
            f.size = Pt(ov.get("size", size))
            f.bold = ov.get("bold", bold)
            f.italic = ov.get("italic", italic)
            f.color.rgb = ov.get("color", color)
            sp = ov.get("spacing", spacing)
            if sp:
                r._r.get_or_add_rPr().set("spc", str(int(sp * 100)))
    return tb


def eyebrow(s, num, label):
    text(s, M, Inches(0.60), Inches(0.9), Inches(0.3), num, size=11, color=ACCENT, font=MONO,
         bold=True, spacing=1.6)
    text(s, M + Inches(0.52), Inches(0.60), CW - Inches(0.52), Inches(0.3), label.upper(), size=11,
         color=ACCENT, font=MONO, bold=True, spacing=1.6)


def h1(s, head, size=31, y=Inches(0.92), w=None):
    return text(s, M, y, w or CW, Inches(1.0), head, size=size, color=INK, bold=True,
                font=SERIF, line_spacing=1.10)


def footer(s, n=None):
    n = n if n is not None else len(prs.slides._sldIdLst)
    text(s, M, H - Inches(0.46), Inches(8), Inches(0.26),
         "BloomShield  ·  Senior Project  ·  Effat University", size=9.5, color=MUTED, font=MONO)
    text(s, W - M - Inches(1), H - Inches(0.46), Inches(1), Inches(0.26), f"{n:02d}", size=9.5,
         color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)


def note(s, txt, y=None, w=None, x=None, size=10):
    text(s, x or M, y or H - Inches(0.88), w or CW, Inches(0.42), txt, size=size, color=MUTED,
         font=MONO, line_spacing=1.28)


def panel(s, x, y, w, h, title, items, accent=ACCENT, bsize=12, gap=6, title_size=9.5, fill=PANEL):
    card(s, x, y, w, h, fill=fill)
    rect(s, x, y + Inches(0.22), Inches(0.045), Inches(0.20), fill=accent)
    text(s, x + Inches(0.24), y + Inches(0.20), w - Inches(0.5), Inches(0.3), title.upper(),
         size=title_size, color=accent, font=MONO, bold=True, spacing=1.4)
    paras = [[(t, {})] for t in items]
    text(s, x + Inches(0.24), y + Inches(0.60), w - Inches(0.48), h - Inches(0.82), paras,
         size=bsize, color=SOFT_INK, line_spacing=1.30, space_after=gap)


def stat(s, x, y, w, value, label, sub=None, color=ACCENT, vsize=30, h=Inches(1.55)):
    card(s, x, y, w, h)
    text(s, x + Inches(0.26), y + Inches(0.16), w - Inches(0.5), Inches(0.55), value, size=vsize,
         color=color, font=SERIF, bold=True)
    text(s, x + Inches(0.26), y + Inches(0.78), w - Inches(0.5), Inches(0.5), label, size=12,
         color=INK, line_spacing=1.22)
    if sub:
        text(s, x + Inches(0.26), y + h - Inches(0.26), w - Inches(0.5), Inches(0.24), sub,
             size=9.5, color=MUTED, font=MONO)


def fit_image(s, path, x, y, max_w, max_h, framed=True, pad=Inches(0.10)):
    """Place an image scaled to fit the box, centred, optionally inside a white card."""
    with Image.open(path) as im:
        ar = im.size[0] / im.size[1]
    w = max_w
    h = Emu(int(w / ar))
    if h > max_h:
        h = max_h
        w = Emu(int(h * ar))
    x2 = x + Emu(int((max_w - w) / 2))
    y2 = y + Emu(int((max_h - h) / 2))
    if framed:
        card(s, x, y, max_w, max_h)
        s.shapes.add_picture(str(path), x2, y2, width=w, height=h)
        return x2, y2, w, h
    s.shapes.add_picture(str(path), x2, y2, width=w, height=h)
    return x2, y2, w, h


def full_slide(num, label, title, path, caption=None, title_size=26):
    """A slide that exists to show one image as large as the slide allows."""
    sl = slide()
    eyebrow(sl, num, label)
    h1(sl, title, size=title_size, y=Inches(0.86))
    top = Inches(1.52)
    avail_h = H - top - Inches(0.62)
    fit_image(sl, path, Inches(0.28), top, W - Inches(0.56), avail_h, framed=False)
    if caption:
        text(sl, M, H - Inches(0.62), CW - Inches(1.2), Inches(0.34), caption, size=9.5,
             color=MUTED, font=MONO)
    text(sl, W - M - Inches(1), H - Inches(0.46), Inches(1), Inches(0.26),
         f"{len(prs.slides._sldIdLst):02d}", size=9.5, color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)
    return sl


def grid(s, x, y, w, cols, header, rows, size=12, header_size=9.5, rowh=Inches(0.46),
         head_h=Inches(0.30), first_bold=True, colors=None):
    xs, acc = [], 0.0
    for c in cols:
        xs.append(x + Emu(int(w * acc))); acc += c
    ws = [Emu(int(w * c)) for c in cols]
    for i, hc in enumerate(header):
        text(s, xs[i] + Inches(0.08), y, ws[i] - Inches(0.16), head_h, hc.upper(), size=header_size,
             color=MUTED, font=MONO, bold=True, spacing=1.2, line_spacing=1.15)
    rect(s, x, y + head_h + Inches(0.02), w, Inches(0.008), fill=LINE_STRONG)
    yy = y + head_h + Inches(0.12)
    for r_i, row in enumerate(rows):
        for i, cell in enumerate(row):
            col = INK if (i == 0 and first_bold) else SOFT_INK
            if colors and (r_i, i) in colors:
                col = colors[(r_i, i)]
            text(s, xs[i] + Inches(0.08), yy, ws[i] - Inches(0.18), rowh, cell, size=size,
                 color=col, line_spacing=1.22, bold=(i == 0 and first_bold))
        yy += rowh
        if r_i < len(rows) - 1:
            rect(s, x, yy - Inches(0.05), w, Inches(0.006), fill=LINE)
    return yy


# ================================================================ 01 · TITLE
s = slide(rule=False)
rect(s, 0, 0, Inches(0.16), H, fill=ACCENT)
text(s, M, Inches(0.95), Inches(7.6), Inches(0.3),
     "EFFAT UNIVERSITY  ·  BSC COMPUTER SCIENCE  ·  SENIOR PROJECT MIDTERM", size=10.5, color=ACCENT,
     font=MONO, bold=True, spacing=1.7)
text(s, M, Inches(1.45), Inches(8.0), Inches(1.3), "BloomShield", size=64, color=INK, bold=True,
     font=SERIF, line_spacing=1.0)
text(s, M, Inches(2.72), Inches(7.4), Inches(1.2),
     "The bloom is already in the water.\nKnow days before it reaches the intake.",
     size=23, color=SOFT_INK, font=SERIF, line_spacing=1.24)
text(s, M, Inches(4.15), Inches(7.4), Inches(0.9),
     "A decision layer for seawater reverse osmosis intakes: predict harmful algal blooms and treat "
     "them without chemicals — with the plant operator in the loop, always.",
     size=14.5, color=MUTED, line_spacing=1.34)
rect(s, M, Inches(5.15), Inches(7.4), Inches(0.012), fill=LINE_STRONG)
text(s, M, Inches(5.35), Inches(7.4), Inches(1.3),
     [[("Ahmad Balubaid   ", {"bold": True, "color": INK, "size": 13}),
       ("Module 1 · data and bloom-risk model", {"color": MUTED, "size": 12.5})],
      [("Mohammed Fouad   ", {"bold": True, "color": INK, "size": 13}),
       ("Module 2 · buoy hardware and ultrasonic treatment", {"color": MUTED, "size": 12.5})],
      [("Faisal Alkhalili   ", {"bold": True, "color": INK, "size": 13}),
       ("Module 3 · dashboard, business case and market", {"color": MUTED, "size": 12.5})]],
     line_spacing=1.42)
text(s, M, Inches(6.62), Inches(7.4), Inches(0.3),
     "Supervisor: Dr. Noaman         19 October 2026  ·  version 1.0", size=10.5, color=MUTED, font=MONO)
fit_image(s, FIG / "ui_overview.png", Inches(8.75), Inches(1.45), Inches(3.75), Inches(4.4))

# ================================================================ 02 · WHAT IT IS
s = slide()
eyebrow(s, "", "What BloomShield is")
h1(s, "A decision layer that sees the bloom before the intake does")
text(s, M, Inches(1.72), Inches(11.2), Inches(0.5),
     "One buoy, two tiers, and a human decision in the middle. The whole system, in five steps.",
     size=14.5, color=SOFT_INK, line_spacing=1.30)
STEPS = [
    ("01", "Sense", "A solar buoy reads dissolved oxygen, pH, temperature and turbidity at the intake", BLUE),
    ("02", "Fuse", "Sentinel-3 and CMEMS chlorophyll-a, fused with the on-buoy record into 22 features", BLUE),
    ("03", "Predict", "A calibrated bloom-risk probability, with a ten-day median lead time", ACCENT),
    ("04", "Decide", "The operator sees the risk, the threshold and the evidence — then authorises", GREEN),
    ("05", "Treat", "Duty-cycled non-lytic ultrasound: no chemicals, and no cell rupture", AMBER),
]
_cw, _gap = Inches(2.10), Inches(0.275)
for _i, (_num, _t, _body, _c) in enumerate(STEPS):
    _x = M + _i * (_cw + _gap)
    card(s, _x, Inches(2.34), _cw, Inches(2.32))
    rect(s, _x, Inches(2.34), _cw, Inches(0.05), fill=_c)
    text(s, _x + Inches(0.20), Inches(2.54), Inches(0.6), Inches(0.3), _num, size=11, color=_c,
         font=MONO, bold=True, spacing=1.4)
    text(s, _x + Inches(0.20), Inches(2.86), Inches(1.9), Inches(0.4), _t, size=17, color=INK,
         bold=True, font=SERIF)
    text(s, _x + Inches(0.20), Inches(3.34), Inches(1.74), Inches(1.2), _body, size=11,
         color=SOFT_INK, line_spacing=1.28)
    if _i:
        arrow(s, _x - Inches(0.245), Inches(3.32), Inches(0.22), LINE_STRONG)
card(s, M, Inches(4.90), CW, Inches(1.42), fill=SOFT)
text(s, M + Inches(0.30), Inches(5.12), Inches(6.5), Inches(0.9),
     [[("The software decides nothing on its own. ", {"color": INK, "bold": True}),
       ("Treatment is reachable only through a recorded human authorisation, and every reading, "
        "score, decision and cycle is logged.", {"color": SOFT_INK})]],
     size=13, line_spacing=1.30)
for _i, (_v, _l) in enumerate([("22", "features on the daily grid"), ("0.899", "AUC on the holdout"),
                               ("10 days", "median lead time")]):
    _x = M + Inches(7.30) + _i * Inches(1.47)
    text(s, _x, Inches(5.14), Inches(1.45), Inches(0.4), _v, size=19, color=ACCENT, bold=True,
         font=SERIF)
    text(s, _x, Inches(5.60), Inches(1.45), Inches(0.6), _l, size=10.5, color=MUTED, line_spacing=1.2)
note(s, "Every number on this slide is measured; the sources are on the evidence slide.",
     y=Inches(6.50))
footer(s)

# ================================================================ 02 · 1 PROBLEM CONSIDERED
s = slide()
eyebrow(s, "1", "Problem considered")
h1(s, "One bloom took 28% of a Saudi plant's daily production")
text(s, M, Inches(2.05), Inches(6.0), Inches(1.5),
     "In August 2021 a bloom in the Red Sea shut the Shuqaiq seawater reverse osmosis plant. "
     "Production was suspended and pumping to the Asir and Jazan regions was cut by 30%.",
     size=15, color=SOFT_INK, line_spacing=1.36)
text(s, M, Inches(3.30), Inches(6.0), Inches(1.3),
     [[("The cause was pretreatment clogging, not membrane damage. ", {"color": INK, "bold": True}),
       ("Media filters and coagulant dosing could not keep up with the algal load at the intake — so "
        "the failure was sudden and total rather than gradual.", {"color": SOFT_INK})]],
     size=14.5, line_spacing=1.34)
card(s, M, Inches(4.55), Inches(6.0), Inches(1.45))
text(s, M + Inches(0.26), Inches(4.75), Inches(5.5), Inches(1.1),
     [[("And operators learn late. ", {"color": INK, "bold": True}),
       ("Satellite bulletins arrive days late and are blind under cloud; manual sampling is sparse. "
        "There is no non-chemical option at the intake, and no way to act before the plant is already "
        "in trouble.", {"color": SOFT_INK})]],
     size=13.5, line_spacing=1.30)
stat(s, Inches(7.15), Inches(2.02), Inches(2.62), "28%", "of total daily production lost",
     "SHUQAIQ, AUG 2021", color=ACCENT)
stat(s, Inches(9.92), Inches(2.02), Inches(2.60), "30%", "cut in pumping to Asir and Jazan",
     "REGIONAL SUPPLY", color=AMBER)
card(s, Inches(7.15), Inches(3.76), Inches(5.37), Inches(2.24))
text(s, Inches(7.41), Inches(3.96), Inches(4.85), Inches(1.9),
     [[("Regionally it is not a one-off. ", {"color": INK, "bold": True}),
       ("The 2008–09 Gulf of Oman and Arabian Gulf bloom shut plants for weeks to months and was "
        "accompanied by more than 650 tonnes of fish deaths.", {"color": SOFT_INK})],
      [("The exposure is recurring and regional, ", {"color": INK, "bold": True}),
       ("and it lands on plants that are already running at capacity.", {"color": SOFT_INK})]],
     size=13.5, line_spacing=1.32, space_after=10)
note(s, "Desal. Water Treat. 252 (2022) — evidence ledger E28.   Gulf event: Richlen et al. (2010), "
        "Harmful Algae — E5.", y=Inches(6.20))
footer(s)

# ================================================================ 03 · 2 MARKET STUDY
s = slide()
eyebrow(s, "2", "Market study")
h1(s, "The customer is defined; the market size is not yet measured")
c1 = Inches(3.77)
panel(s, M, Inches(1.94), c1, Inches(2.26), "Who we serve", [
    "Primary user: the plant operations manager",
    "Economic buyer: the operator or asset owner",
    "Ideal: prior bloom exposure, no in-situ layer, and no non-chemical option today"],
    accent=BLUE, bsize=11, gap=7)
panel(s, M + c1 + Inches(0.16), Inches(1.94), c1, Inches(2.26), "How we size it", [
    "TAM: SWRO intakes worldwide",
    "SAM: GCC and Red Sea open-coast intakes",
    "SOM: intakes reachable in 3–5 years",
    "The size is not measured yet — the approach is fixed, the number is not"],
    accent=AMBER, bsize=11, gap=7)
panel(s, M + 2 * (c1 + Inches(0.16)), Inches(1.94), c1, Inches(2.26), "Who we compete with", [
    "LG Sonic MPC-Buoy: solar ultrasound for lakes",
    "Conventional DAF and coagulation: chemical opex",
    "Satellite-only monitoring: no ground truth on the water"],
    accent=RED, bsize=11, gap=7)
text(s, M, Inches(4.32), Inches(7.4), Inches(0.3), "HOW WE ARE BETTER — THE THREE THAT MATTER",
     size=9.5, color=ACCENT, font=MONO, bold=True, spacing=1.4)
rows = [
    ["At a marine intake", "\u2717", "\u2717", "\u2717", "\u2713"],
    ["Ground truth on the buoy", "\u2717", "\u2717", "\u2717", "\u2713"],
    ["No chemicals added", "\u2717", "\u2717", "\u2713", "\u2713"],
    ["A validated onset forecast", "\u2717", "\u2717", "\u2717", "\u2713"],
]
grid(s, M, Inches(4.64), Inches(7.40), [0.34, 0.165, 0.165, 0.165, 0.165],
     ["", "MPC-Buoy\n(lakes)", "DAF +\ncoagulation", "Satellite-\nonly", "BloomShield"], rows,
     size=11.5, header_size=9, rowh=Inches(0.34), head_h=Inches(0.42), first_bold=False,
     colors={(i, 4): GREEN for i in range(4)})
card(s, Inches(8.42), Inches(4.32), Inches(4.10), Inches(1.96), fill=SOFT)
rect(s, Inches(8.42), Inches(4.32), Inches(0.05), Inches(1.96), fill=ACCENT)
text(s, Inches(8.72), Inches(4.52), Inches(3.60), Inches(1.6),
     [[("\u201cThe bloom is already in the water.\nKnow days before it reaches the intake.\u201d",
        {"color": INK, "font": SERIF, "size": 15.5})],
      [("the live product's own positioning, bloom-shield.com",
        {"color": MUTED, "size": 9.5, "font": MONO})]],
     line_spacing=1.22, space_after=8)
footer(s)

# ================================================================ 04 · 2 BUSINESS MODEL CANVAS
s = slide()
eyebrow(s, "2", "Business Model Canvas")
h1(s, "The project's Business Model Canvas", size=28)
fit_image(s, FIG / "biz_canvas_source.png", Inches(0.30), Inches(1.50), W - Inches(0.60),
          Inches(5.28), framed=False)
text(s, M, H - Inches(0.78), CW - Inches(1.2), Inches(0.34),
     "Business Model Canvas v1.0, 5 October 2026. A condensed, readable version is on the "
     "reference slides at the end.", size=9.5, color=MUTED, font=MONO)
footer(s)

# ================================================================ 06 · 3 LITERATURE REVIEW
s = slide()
eyebrow(s, "3", "Literature review")
h1(s, "Six studies decided the design — and each one leaves a gap")
rows = [
    ["Berman et al.\nfull-scale SWRO", "pretreatment removal of chlorophyll and SDI against TEP",
     "~90% chlorophyll, only ~30% of TEP", "the dissolved fraction survives pretreatment"],
    ["Desalination Guide ch. 9\n(Voutchkov)", "algal removal achievable in seawater DAF",
     "40–50%, against 90–99% in fresh water", "chemical pretreatment is incomplete in seawater"],
    ["Missimer et al. 2013\nKAUST", "subsurface intakes as intake and pretreatment together",
     "SDI −75–90%, nearly all algae removed, opex −5–30%", "a capital project, not a timing tool"],
    ["Richlen et al. 2010\nGulf of Oman", "regional bloom impact on Gulf plants",
     "weeks-to-months of shutdowns, >650 t fish deaths", "the exposure is regional and recurring"],
    ["Shuqaiq 2021\nDesal. Water Treat. 252", "a Saudi production-loss event at an SWRO plant",
     "28% of daily output lost, pumping −30%", "the loss is production, not membranes"],
    ["Our own measurement\nledger E66", "lag-1 autocorrelation of the daily series",
     "in-situ 0.830 against satellite 0.311, 21.2% valid pixels", "daily satellite alone cannot warn"],
]
grid(s, M, Inches(1.90), CW, [0.21, 0.27, 0.28, 0.24],
     ["Study", "What it measured", "Outcome", "The gap it leaves"], rows,
     size=11.5, rowh=Inches(0.58), head_h=Inches(0.30))
card(s, M, Inches(5.92), CW, Inches(0.88), fill=SOFT)
text(s, M + Inches(0.28), Inches(6.10), CW - Inches(0.56), Inches(0.6),
     [[("What the literature agrees on: ", {"color": INK, "bold": True}),
       ("the loss is production rather than membranes; chemical pretreatment is incomplete in "
        "seawater; and daily satellite chlorophyll cannot support a seven-day warning. None of it "
        "produces a decision an operator can act on.", {"color": SOFT_INK})]],
     size=13.5, line_spacing=1.30)
note(s, "Berman et al.; Guide ch. 9 (Voutchkov); Missimer et al. 2013; Richlen et al. 2010; Desal. "
        "Water Treat. 252 (2022); ledger E66.", y=Inches(6.74))
footer(s)

# ================================================================ 06 · 4 THE GAP + SDGs + VISION 2030
s = slide()
eyebrow(s, "4", "The gap, and where it sits")
h1(s, "Nobody couples a validated forecast to a chemical-free marine treatment")
text(s, M, Inches(1.90), Inches(5.5), Inches(0.3), "THE GAP, DERIVED FROM 2 AND 3", size=9.5,
     color=ACCENT, font=MONO, bold=True, spacing=1.4)
gap_items = [
    ("Monitoring without ground truth", "satellite products are delayed, patchy and blind under cloud."),
    ("Treatment without validation", "non-lytic ultrasound is proven for lakes, not for open-coast, high-flow intakes."),
    ("Intake design without warning", "subsurface intakes work, but they are a capital project, not a timing tool."),
    ("And no decision layer", "a cost-loss decision with no calibrated, timely, auditable evidence behind it."),
]
yy = Inches(2.28)
for k, v in gap_items:
    card(s, M, yy, Inches(5.5), Inches(0.94))
    text(s, M + Inches(0.24), yy + Inches(0.16), Inches(5.0), Inches(0.3), k, size=12.5, color=INK,
         bold=True)
    text(s, M + Inches(0.24), yy + Inches(0.48), Inches(5.0), Inches(0.4), v, size=11.5,
         color=MUTED, line_spacing=1.24)
    yy += Inches(1.02)
rect(s, M, Inches(6.36), Inches(5.5), Inches(0.02), fill=LINE_STRONG)
text(s, M + Inches(6.05), Inches(1.90), Inches(6.4), Inches(0.3), "POLICY ALIGNMENT", size=9.5,
     color=ACCENT, font=MONO, bold=True, spacing=1.4)
card(s, M + Inches(6.05), Inches(2.28), Inches(6.4), Inches(1.45), fill=SOFT)
text(s, M + Inches(6.29), Inches(2.48), Inches(5.9), Inches(1.1),
     [[("Saudi Vision 2030. ", {"color": INK, "bold": True}),
       ("The National Water Programme treats water security as a national priority, and the National "
        "Water Strategy 2030 sets the goal of a sustainable water sector by 2030 that safeguards "
        "water, the environment and the supply of high-quality services.", {"color": SOFT_INK})]],
     size=12, line_spacing=1.30)
sdgs = [("SDG 6", "clean water and sanitation — secure the source, not just the plant", GREEN),
        ("SDG 9", "resilient desalination infrastructure and innovation", BLUE),
        ("SDG 12", "less chemical use in the pretreatment stage", AMBER),
        ("SDG 13", "warming seas mean more frequent blooms", ACCENT),
        ("SDG 14", "no toxin release into the sea, and no fish kill", RED)]
yy = Inches(3.92)
for k, v, c in sdgs:
    rect(s, M + Inches(6.05), yy, Inches(0.72), Inches(0.30), fill=c,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.28)
    text(s, M + Inches(6.05), yy + Inches(0.045), Inches(0.72), Inches(0.26), k, size=9.5,
         color=PANEL, font=MONO, bold=True, align=PP_ALIGN.CENTER)
    text(s, M + Inches(6.92), yy + Inches(0.035), Inches(5.5), Inches(0.3), v, size=12,
         color=SOFT_INK)
    yy += Inches(0.50)
rect(s, M + Inches(6.05), Inches(6.44), Inches(6.4), Inches(0.02), fill=LINE_STRONG)
note(s, "Saudi Vision 2030 National Water Programme and Environment Vision; National Water Strategy "
        "2030 (Deputy Ministry of Water); UN SDGs 6, 9, 12, 13, 14.", y=Inches(6.62))
footer(s)

# ================================================================ 07 · 5 PROBLEM DEFINITION
s = slide()
eyebrow(s, "5", "Problem definition")
h1(s, "Framing the problem the project actually solves")
card(s, M, Inches(1.98), Inches(6.5), Inches(4.30))
text(s, M + Inches(0.30), Inches(2.20), Inches(5.9), Inches(0.3), "THE PROBLEM, FRAMED", size=9.5,
     color=ACCENT, font=MONO, bold=True, spacing=1.4)
text(s, M + Inches(0.30), Inches(2.62), Inches(5.9), Inches(3.4),
     [[("A Gulf or Red Sea SWRO plant cannot act on a bloom it learns about late.",
        {"color": INK, "bold": True, "size": 17, "font": SERIF})],
      [("Satellite products are delayed and blind under cloud. Pretreatment removes chlorophyll but "
        "only about a third of the dissolved fraction that causes the fouling. No chemical-free "
        "treatment has been validated at a marine intake. So the operator faces a cost-loss decision "
        "with no calibrated, timely, auditable evidence behind it, and no chemical-free option to act "
        "on.", {"color": SOFT_INK})],
      [("The software is the enabling layer. ", {"color": INK, "bold": True}),
       ("If the decision layer is right, the treatment layer becomes worth buying; if the treatment "
        "never validates, the decision layer still stands alone as a product.", {"color": SOFT_INK})]],
     size=14, line_spacing=1.34, space_after=12)
text(s, M + Inches(6.95), Inches(1.98), Inches(5.5), Inches(0.3), "THEREFORE THE PROJECT MUST",
     size=9.5, color=ACCENT, font=MONO, bold=True, spacing=1.4)
musts = [
    ("Predict at the intake, not the region", "the decision is local and the evidence has to be local too."),
    ("Say when it does not know", "a below-null result must raise a data-quality alarm, never a score."),
    ("Keep the human in charge", "the software recommends; a person authorises, and it is recorded."),
    ("Survive without the treatment tier", "the warning must stand on its own as a product."),
]
yy = Inches(2.38)
for k, v in musts:
    rect(s, M + Inches(6.95), yy + Inches(0.11), Inches(0.14), Inches(0.14), fill=ACCENT)
    text(s, M + Inches(7.30), yy, Inches(5.2), Inches(0.3), k, size=13, color=INK, bold=True)
    text(s, M + Inches(7.30), yy + Inches(0.30), Inches(5.2), Inches(0.6), v, size=12, color=MUTED,
         line_spacing=1.26)
    yy += Inches(0.94)
note(s, "Framed from the literature (slide 5) and the market (slide 3), against the gap on slide 6.",
     y=Inches(6.48))
footer(s)

# ================================================================ 08 · 5 SOFTWARE OBJECTIVES
s = slide()
eyebrow(s, "5", "Objectives of the software")
h1(s, "Five objectives — what must be inside the software")
objs = [
    ("O1", "Ingest and quality-control", "satellite and in-situ data with full provenance; never write "
     "a value it did not measure", "FR-DAT-01…05", BLUE),
    ("O2", "Estimate risk as a probability", "calibrated, with its uncertainty, and reported against "
     "the baseline it must beat", "FR-MOD-01…04", ACCENT),
    ("O3", "Turn risk into a recommendation", "using the site's own cost and loss rather than a fixed, "
     "borrowed threshold", "FR-MOD-05…06", ACCENT),
    ("O4", "Keep the operator in the loop", "no actuation path, a recorded authorisation, and an "
     "emergency stop that does not need the model", "FR-DEC-02…04", GREEN),
    ("O5", "Make every number auditable", "every claim falsifiable, including the null comparison "
     "where the model loses", "SA-ACC-01…05", AMBER),
]
yy = Inches(1.98)
for k, title_txt, body, reqs, c in objs:
    card(s, M, yy, CW, Inches(0.86))
    rect(s, M, yy + Inches(0.18), Inches(0.045), Inches(0.5), fill=c)
    text(s, M + Inches(0.26), yy + Inches(0.20), Inches(0.6), Inches(0.3), k, size=15, color=c,
         font=SERIF, bold=True)
    text(s, M + Inches(0.92), yy + Inches(0.15), Inches(3.6), Inches(0.4), title_txt, size=13.5,
         color=INK, bold=True, line_spacing=1.14)
    text(s, M + Inches(4.70), yy + Inches(0.14), Inches(5.22), Inches(0.6), body, size=12.5,
         color=SOFT_INK, line_spacing=1.26)
    text(s, M + CW - Inches(1.45), yy + Inches(0.30), Inches(1.35), Inches(0.3), reqs, size=10,
         color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)
    yy += Inches(0.94)
note(s, "Each objective maps onto identified requirements in the Software Requirements Specification; "
        "the identifiers are the SRS identifiers.", y=Inches(6.68))
footer(s)

# ================================================================ 09 · PROJECT COMPONENTS
s = slide()
eyebrow(s, "6", "Project components")
h1(s, "Five components, two tiers, one human decision")
comps = [
    ("Buoy and sensors", "DO, pH, temperature, turbidity, solar and battery, telemetry", BLUE),
    ("Data and ingestion", "Sentinel-3 / CMEMS chlorophyll-a fused with the on-buoy record", BLUE),
    ("Risk model", "22 features, calibrated probability, cost-loss threshold, persistence baseline", ACCENT),
    ("Operator dashboard", "map, trends, risk score, alerts, and a recorded authorisation", GREEN),
    ("Ultrasound tier", "duty-cycled non-lytic treatment, interlocked, non-lysis stop rule", AMBER),
]
yy = Inches(1.95)
for i, (t, body, c) in enumerate(comps):
    card(s, M, yy, Inches(5.95), Inches(0.83))
    text(s, M + Inches(0.24), yy + Inches(0.16), Inches(0.5), Inches(0.3), f"{i+1}", size=13,
         color=c, font=MONO, bold=True)
    text(s, M + Inches(0.70), yy + Inches(0.13), Inches(2.0), Inches(0.3), t, size=12.5, color=INK,
         bold=True)
    text(s, M + Inches(2.72), yy + Inches(0.13), Inches(3.0), Inches(0.6), body, size=11,
         color=MUTED, line_spacing=1.24)
    yy += Inches(0.90)
rect(s, M, Inches(6.42), Inches(5.95), Inches(0.02), fill=LINE_STRONG)
card(s, Inches(7.05), Inches(1.95), Inches(5.47), Inches(2.40))
text(s, Inches(7.29), Inches(2.13), Inches(5.0), Inches(0.3), "THE PRODUCT AS BUILT — OPERATOR VIEW",
     size=9.5, color=ACCENT, font=MONO, bold=True, spacing=1.4)
fit_image(s, FIG / "ui_plant.png", Inches(7.29), Inches(2.48), Inches(4.99), Inches(1.72),
          framed=False)
card(s, Inches(7.05), Inches(4.48), Inches(5.47), Inches(1.94))
text(s, Inches(7.29), Inches(4.66), Inches(5.0), Inches(0.3), "AND THE REGIONAL LAYER", size=9.5,
     color=ACCENT, font=MONO, bold=True, spacing=1.4)
fit_image(s, FIG / "ui_map.png", Inches(7.29), Inches(5.00), Inches(4.99), Inches(1.30), framed=False)
note(s, "Live views of the deployed product at bloom-shield.com. Screenshots captured 27 October 2026; "
        "the live panel shows a research prototype, not a certified plant system.", y=Inches(6.52))
footer(s)

# ================================================================ 11 · 6 GANTT
s = slide()
eyebrow(s, "6", "Plan")
h1(s, "The 16-week schedule, module by module")
fit_image(s, FIG / "deck_gantt_overview.png", M, Inches(1.80), CW, Inches(3.05))
PHASES = [
    ("Prototype", "built", "The fusion model, the validation protocol and the working operator "
     "dashboard", ACCENT),
    ("Pilot", "one intake", "Real plant logs, in-situ calibration and the operator workflow on site",
     BLUE),
    ("Fleet", "commercial", "Buoys, monitoring subscriptions and service across intakes", GREEN),
]
_pw = Inches(3.77)
for _i, (_t, _tag, _body, _c) in enumerate(PHASES):
    _x = M + _i * (_pw + Inches(0.16))
    card(s, _x, Inches(5.06), _pw, Inches(1.24))
    rect(s, _x, Inches(5.06), Inches(0.05), Inches(1.24), fill=_c)
    text(s, _x + Inches(0.26), Inches(5.22), Inches(2.0), Inches(0.32), _t, size=15, color=INK,
         bold=True, font=SERIF)
    text(s, _x + Inches(_pw.inches - 0.30 - 1.3), Inches(5.24), Inches(1.3), Inches(0.28), _tag,
         size=10, color=_c, font=MONO, bold=True, align=PP_ALIGN.RIGHT)
    text(s, _x + Inches(0.26), Inches(5.62), Inches(3.3), Inches(0.6), _body, size=11.5,
         color=SOFT_INK, line_spacing=1.26)
note(s, "Tasks and module ownership: the project Gantt document.  Durations: Feasibility Study "
        "section 9.  The full task-level schedule is on the reference slides.", y=Inches(6.50))
footer(s)

# ================================================================ 11 · 6 REQUIREMENTS ANALYSIS
s = slide()
eyebrow(s, "6", "Requirements analysis")
h1(s, "90 requirements, and how each one is verified")
tw, tg = Inches(1.85), Inches(0.11)
for i, (v, l, c) in enumerate([("90", "requirements in total", ACCENT),
                               ("8", "external interfaces", BLUE), ("35", "functional", ACCENT),
                               ("13", "performance", ACCENT), ("12", "design constraints", AMBER),
                               ("22", "system attributes", GREEN)]):
    x = M + i * (tw + tg)
    card(s, x, Inches(1.90), tw, Inches(1.06), fill=SOFT if i == 0 else PANEL)
    text(s, x + Inches(0.18), Inches(2.02), tw - Inches(0.36), Inches(0.5), v, size=24, color=c,
         font=SERIF, bold=True)
    text(s, x + Inches(0.18), Inches(2.50), tw - Inches(0.30), Inches(0.4), l, size=10, color=MUTED,
         line_spacing=1.18)
text(s, M, Inches(3.20), Inches(5.6), Inches(0.3), "FOUR WAYS A REQUIREMENT IS VERIFIED", size=9.5,
     color=ACCENT, font=MONO, bold=True, spacing=1.4)
vm = [("Test", "the behaviour occurs, including the cases where it must fail"),
      ("Analysis", "the property holds by construction — no actuation path, no look-ahead, no "
       "credential in an artefact"),
      ("Demonstration", "against a recorded dataset, with no live hardware present"),
      ("Measurement", "on a holdout window or a bench rig, with the protocol reported")]
yy = Inches(3.62)
for k, v in vm:
    text(s, M, yy, Inches(1.5), Inches(0.35), k, size=12.5, color=INK, bold=True)
    text(s, M + Inches(1.58), yy, Inches(4.0), Inches(0.6), v, size=11.5, color=MUTED,
         line_spacing=1.26)
    yy += Inches(0.62)
panel(s, M + Inches(6.05), Inches(3.14), Inches(6.47), Inches(3.24), "Five analysis conclusions", [
    "Separation of duties: the software decides, the operator disposes (DC-01, FR-DEC-02)",
    "Every threshold is learned from training data only — no look-ahead (DC-04, FR-FEAT-02)",
    "Validation is temporal, never a shuffled split (DC-05, FR-MOD-02)",
    "Every artefact carries its provenance: version, window, features, metrics (DC-06, FR-FEAT-05)",
    "Every claim is reported against its null, and a result the inner validation contradicts is "
    "rejected (SA-ACC-02, SA-ACC-03)"], accent=GREEN, bsize=11.5, gap=8)
note(s, "Full specification and the complete traceability matrix: Software Requirements Specification "
        "v1.0, docs/SeniorProject/.", y=Inches(6.44))
footer(s)

# ================================================================ 13 · 6 USE CASES
s = slide()
eyebrow(s, "6", "Use cases")
h1(s, "Six use cases carry the system")
uc = [
    ["UC-01", "Read the station log and quality-check it", "Scheduler and on-board controller",
     "daily, on the data close", "FR-DAT-01…05"],
    ["UC-02", "Compute the daily bloom-risk estimate", "Scheduler",
     "daily, after the aligned data grid closes", "FR-FEAT-01…05, FR-MOD-01…04"],
    ["UC-03", "Review, acknowledge and authorise", "Plant operations manager",
     "risk crosses the operating threshold", "FR-DEC-01…04, FR-UI-01…02"],
    ["UC-04", "Run an authorised treatment cycle", "On-board controller",
     "a recorded authorisation is present", "FR-CTL-01…03, FR-DEC-02"],
    ["UC-05", "Maintain the sensor suite", "Maintenance technician",
     "schedule due, or fouling suspected", "FR-OPS-01…03"],
    ["UC-06", "Audit a past decision", "Auditor, supervisor, operator",
     "an incident or a performance review", "FR-DEC-04, SA-ACC-01…04"],
]
grid(s, M, Inches(1.90), CW, [0.09, 0.30, 0.21, 0.24, 0.16],
     ["ID", "Use case", "Actor", "Trigger and outcome", "Requirements"], uc,
     size=12, rowh=Inches(0.60), head_h=Inches(0.30))
card(s, M, Inches(5.78), CW, Inches(0.92), fill=SOFT)
text(s, M + Inches(0.28), Inches(5.98), CW - Inches(0.56), Inches(0.6),
     [[("UC-03 is the pivot of the system. ", {"color": INK, "bold": True}),
       ("Every other use case exists to produce the evidence an operator needs in order to make the "
        "one decision the software is not allowed to make for them.", {"color": SOFT_INK})]],
     size=13.5, line_spacing=1.30)
note(s, "Use cases derived from the SRS; the identifiers shown are the SRS requirement identifiers.",
     y=Inches(6.76))
footer(s)

# ================================================================ 14 · 6 TRACEABILITY
s = slide()
eyebrow(s, "6", "Traceability matrix")
h1(s, "Every requirement traces to a source, a use case and a test")
tr = [
    ["FR-MOD-01", "a probability with its uncertainty", "E66, E20 — the measured onset model", "UC-02", "M"],
    ["FR-MOD-03", "the persistence baseline is computed and reported", "E4 — Saudi Gulf, 0.545 against 0.614", "UC-02", "M"],
    ["PR-05", "AUC at least 0.85 on a holdout", "E20 — measured 0.899 on 572 days", "UC-02", "M"],
    ["FR-DEC-02", "no automatic actuation path", "Feasibility §3.2 — operator in control", "UC-03, UC-04", "A, T"],
    ["FR-CTL-02", "the non-lysis stop rule", "H2 and risk R2 — toxin release", "UC-04", "T, M"],
    ["FR-OPS-02", "biofouling detected and alerted", "risk R5 — high likelihood", "UC-05", "T, D"],
    ["FR-DEC-04", "the append-only decision log", "Feasibility §6.2 — audit trail", "UC-06", "T, A"],
]
grid(s, M, Inches(1.90), CW, [0.13, 0.31, 0.30, 0.15, 0.11],
     ["Requirement", "What it demands", "Source: study, hypothesis or risk", "Use case", "Verified by"],
     tr, size=12, rowh=Inches(0.52), head_h=Inches(0.30))
card(s, M, Inches(5.74), CW, Inches(0.94), fill=SOFT)
text(s, M + Inches(0.28), Inches(5.94), CW - Inches(0.56), Inches(0.6),
     [[("A sample of seven rows. ", {"color": INK, "bold": True}),
       ("The full matrix covers all 90 requirements — each with its source, use case and verification "
        "method — in Section 4.1 of the SRS, which also records the nine groups that cannot close "
        "inside this window.", {"color": SOFT_INK})]],
     size=13, line_spacing=1.30)
note(s, "Verification codes: T test, A analysis, D demonstration, M measurement.", y=Inches(6.76))
footer(s)

# ================================================================ 15 · EVIDENCE
s = slide()
eyebrow(s, "", "Evidence — what is already measured")
h1(s, "The forecasting core reaches AUC 0.899 on a blind holdout")
mw = Inches(2.13)
for i, (v, l, sub, c) in enumerate([
        ("0.899", "AUC on the holdout", "10 OF 10 MAJOR EVENTS", ACCENT),
        ("0.703", "PR-AUC", "MEASURED", ACCENT),
        ("73.9%", "precision at 61.5% recall", "AT THE 9% THRESHOLD", GREEN),
        ("10 days", "median lead, range 2–30", "MEASURED", GREEN)]):
    stat(s, M + i * (mw + Inches(0.14)), Inches(1.84), mw, v, l, sub, color=c, vsize=26,
         h=Inches(1.50))
text(s, M, Inches(3.44), Inches(11.63), Inches(0.5),
     [[("A 572-day holdout, never inspected during development", {"color": INK, "bold": True}),
       (" — 78 positive days, 13.6% of the window. And the case where the model loses is printed "
        "beside it, not hidden.", {"color": SOFT_INK})]],
     size=13, line_spacing=1.30)
card(s, M, Inches(3.92), Inches(5.75), Inches(2.58))
fit_image(s, FIG / "deck_feature_importance.png", M + Inches(0.12), Inches(4.04),
          Inches(5.51), Inches(2.34), framed=False)
card(s, Inches(6.70), Inches(3.92), Inches(5.75), Inches(2.58))
fit_image(s, FIG / "deck_null_comparison.png", Inches(6.82), Inches(4.04), Inches(5.51),
          Inches(2.34), framed=False)
note(s, "Measured on public coastal data at one site — not a Gulf intake. Figures: ledger E20, E66, "
        "E4; data/scripts/fig_deck_figures.py.", y=Inches(6.62))
footer(s)

# ================================================================ 17 · TEAM AND NEXT STEPS
s = slide()
eyebrow(s, "", "Team and next steps")
h1(s, "Three modules, one decision per step")
mods = [("Module 1", "Data and bloom-risk model", "Ahmad Balubaid",
         "Sentinel-3 and CMEMS ingestion, the fusion model, validation and back-testing", ACCENT),
        ("Module 2", "Buoy hardware and ultrasound", "Mohammed Fouad",
         "Sensors, power budget, hull and solar, the transducer rig and duty cycling", AMBER),
        ("Module 3", "Dashboard, business case and market", "Faisal Alkhalili",
         "Operator interface, alert rules, database schema, cost model and pilot proposal", BLUE)]
for i, (k, t, who, what, c) in enumerate(mods):
    x = M + i * Inches(3.92)
    card(s, x, Inches(1.90), Inches(3.72), Inches(1.94))
    rect(s, x, Inches(1.90), Inches(3.72), Inches(0.045), fill=c)
    text(s, x + Inches(0.26), Inches(2.12), Inches(3.2), Inches(0.3), k.upper(), size=9,
         color=c, font=MONO, bold=True, spacing=1.5)
    text(s, x + Inches(0.26), Inches(2.44), Inches(3.2), Inches(0.4), t, size=14, color=INK,
         bold=True, font=SERIF, line_spacing=1.14)
    text(s, x + Inches(0.26), Inches(2.92), Inches(3.2), Inches(0.3), who, size=12, color=SOFT_INK)
    text(s, x + Inches(0.26), Inches(3.26), Inches(3.2), Inches(0.5), what, size=11, color=MUTED,
         line_spacing=1.26)
text(s, M, Inches(4.14), Inches(6.4), Inches(0.3), "THE NEXT FOUR STEPS", size=9.5, color=ACCENT,
     font=MONO, bold=True, spacing=1.4)
steps = ["Signed access to 12–24 months of intake logs, then re-run the same protocol on them.",
         "Measure the transducer's power draw, and close the energy balance on it.",
         "Retune the ultrasound for marine cultures, and fix the non-lysis limit in advance.",
         "Make the operator interface a deployable service, with no treatment tier attached."]
yy = Inches(4.54)
for i, st in enumerate(steps):
    text(s, M, yy, Inches(0.4), Inches(0.3), f"{i+1}", size=12, color=ACCENT, font=MONO, bold=True)
    text(s, M + Inches(0.42), yy, Inches(5.9), Inches(0.5), st, size=12.5, color=SOFT_INK,
         line_spacing=1.28)
    yy += Inches(0.58)
card(s, M + Inches(7.05), Inches(4.14), Inches(4.63), Inches(2.32), fill=SOFT)
text(s, M + Inches(7.35), Inches(4.42), Inches(4.0), Inches(0.3), "WHAT TO REMEMBER", size=9.5,
     color=ACCENT, font=MONO, bold=True, spacing=1.4)
text(s, M + Inches(7.35), Inches(4.86), Inches(4.0), Inches(1.4),
     "The forecast exists. The decision is the product — and no machine makes it alone.",
     size=19, color=INK, bold=True, font=SERIF, line_spacing=1.22)
footer(s)

# ================================================================ REFERENCE SLIDES
# ================================================================ REFERENCE: risks
# Kept as a Q&A backup rather than a main slide: every risk carrying its mitigation, framed forward.
s = slide()
eyebrow(s, "R", "Reference - risks and mitigations")
h1(s, "Every risk carries a mitigation and a gate", size=28)
risks = [("R1", "Ultrasound may be less effective at marine flow", "Medium",
          "Bench trials with simulated flow first, retuned per species, with early warning as the "
          "fallback product", RED),
         ("R2", "Cell lysis or toxin release in some species", "Low",
          "Leakage checks in every trial, with the non-lysis stop rule fixed before testing", AMBER),
         ("R3", "The fusion model may not beat satellite-only", "Medium",
          "Back-testing against a transparent baseline before anything is shipped", AMBER)]
yy = Inches(1.90)
for k, t, sev, mit, c in risks:
    card(s, M, yy, Inches(7.30), Inches(1.24))
    rect(s, M, yy + Inches(0.20), Inches(0.045), Inches(0.84), fill=c)
    text(s, M + Inches(0.26), yy + Inches(0.20), Inches(0.5), Inches(0.3), k, size=13, color=c,
         font=MONO, bold=True)
    text(s, M + Inches(0.84), yy + Inches(0.16), Inches(4.3), Inches(0.4), t, size=12.5, color=INK,
         bold=True, line_spacing=1.16)
    text(s, M + Inches(6.30), yy + Inches(0.18), Inches(0.75), Inches(0.3), sev, size=10, color=c,
         font=MONO, align=PP_ALIGN.RIGHT)
    text(s, M + Inches(0.84), yy + Inches(0.70), Inches(6.2), Inches(0.45), mit, size=11.5,
         color=MUTED, line_spacing=1.24)
    yy += Inches(1.36)
text(s, M + Inches(7.75), Inches(1.90), Inches(4.75), Inches(0.3), "WHAT WE ARE WORKING ON",
     size=9.5, color=ACCENT, font=MONO, bold=True, spacing=1.4)
text(s, M + Inches(7.75), Inches(2.32), Inches(4.75), Inches(2.6),
     [[("Site transfer. ", {"color": INK, "bold": True}),
       ("The pilot intake gives us the local logs, species and seasonality, which is what turns a "
        "floor into a forecast for that site.", {"color": SOFT_INK})],
      [("Marine permitting. ", {"color": INK, "bold": True}),
       ("The permit route and a noise assessment are scoped with the pilot partner, ahead of any "
        "deployment.", {"color": SOFT_INK})]],
     size=12.5, line_spacing=1.30, space_after=12)
card(s, M + Inches(7.75), Inches(5.10), Inches(4.75), Inches(0.98), fill=SOFT)
text(s, M + Inches(8.01), Inches(5.30), Inches(4.2), Inches(0.6),
     "Today the prototype sits at TRL 3-4; the pilot intake is the step that makes it a field-proven "
     "system.", size=12.5, color=INK, bold=True, line_spacing=1.28)
text(s, W - M - Inches(1), H - Inches(0.46), Inches(1), Inches(0.26),
     f"{len(prs.slides._sldIdLst):02d}", size=9.5, color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)


# Full-screen versions of the images the deck uses small, so they can be shown on their own.
# the canvas again, but condensed to a readable grid (native, so it stays crisp at any zoom)
s = slide()
eyebrow(s, "R", "Reference — the canvas, condensed")
h1(s, "The same nine blocks, at a readable size", size=28)
RGRID = [
    [("Key partners", ["SWCC / GCC SWRO operators: pilot site",
                       "MEDRC: desal R&D, intake engineering",
                       "Copernicus / Sentinel-3: free data"]),
     ("Key activities", ["Build the fusion risk model and dashboard",
                         "Validate non-lytic ultrasound at intake flow",
                         "Integrate sensors, transducer and solar"]),
     ("Value propositions", ["Predict blooms, treat without chemicals",
                             "Warning fused with on-buoy DO, pH, T",
                             "Ultrasound: cells sink intact, no toxin"])],
    [("Key resources", ["Sentinel-3 / CMEMS chlorophyll-a, free data",
                        "Hardware: sensors, transducer, solar",
                        "Lab: bench rig, test tank, cultures"]),
     ("Customer relationships", ["Operator-in-the-loop: a human approves",
                                 "Subscription: dashboard, alerts, updates",
                                 "Service: support, recalibration, antifouling"]),
     ("Customer segments", ["Mid-to-large GCC and Red Sea operators",
                            "Also independent water producers",
                            "Ideal: prior bloom exposure, no in-situ layer"])],
    [("Cost structure", ["Buoy capex per unit, after bench data",
                         "R&D: rig, tank, cultures, probes",
                         "Opex: antifouling, telemetry, boat time"]),
     ("Revenue streams", ["Buoy sale or lease per intake",
                          "Monitoring subscription and maintenance",
                          "Value anchor: avoided production loss"]),
     ("Channels", ["Mentor and Miyahthon network",
                   "Direct B2B sales to operators",
                   "Pilot demos, then the web dashboard"])],
]
_rbw, _rgap = Inches(3.98), Inches(0.16)
for _ri, _row in enumerate(RGRID):
    for _ci, (_t, _items) in enumerate(_row):
        panel(s, M + _ci * (_rbw + _rgap), Inches(1.68) + _ri * Inches(1.66), _rbw, Inches(1.54),
              _t, _items, accent=ACCENT if _ri < 2 else AMBER, bsize=11.5, gap=6, title_size=9.5)
text(s, M, H - Inches(0.60), CW - Inches(1.2), Inches(0.34),
     "Condensed from the project's Business Model Canvas; the full version is on slide 4.",
     size=9.5, color=MUTED, font=MONO)
text(s, W - M - Inches(1), H - Inches(0.60), Inches(1), Inches(0.26),
     f"{len(prs.slides._sldIdLst):02d}", size=9.5, color=MUTED, font=MONO, align=PP_ALIGN.RIGHT)
full_slide("R", "Reference — the plan, redrawn",
           "The 16-week plan, readable from the back of the room",
           FIG / "deck_gantt.png",
           caption="Redrawn from the project Gantt document; durations from Feasibility Study "
                   "section 9. Orange marks the critical path.")
full_slide("R", "Reference — the plan, source document",
           "The project's own Gantt document",
           FIG / "gantt_source.png",
           caption="Tasks, module ownership and months exactly as drawn in the project Gantt "
                   "document.", title_size=24)
full_slide("R", "Reference — the live product",
           "The operator panel, as deployed",
           FIG / "ui_plant.png",
           caption="bloom-shield.com/Live, Plant view, captured 27 October 2026.")
full_slide("R", "Reference — the live product",
           "The satellite layer and the station network",
           FIG / "ui_map.png",
           caption="bloom-shield.com/Live, Map view: detected patches, trajectories and the intake.")
full_slide("R", "Reference — the live product",
           "The live panel, status and forecast",
           FIG / "ui_overview.png",
           caption="bloom-shield.com/Live, Overview: status, onset probability and predicted peak.")

# ---------------------------------------------------------------- speaker notes
# One script, one source: data/scripts/deck_script.py feeds both the .pptx notes and the printout.
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from deck_script import NOTES as _NOTES

_attached = 0
for _i, _sl in enumerate(prs.slides, start=1):
    if _i in _NOTES:
        _title, _cue, _body = _NOTES[_i]
        _sl.notes_slide.notes_text_frame.text = f"{_title}\n[ {_cue} ]\n\n{_body}"
        _attached += 1

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print("speaker notes attached to", _attached, "slides")
print("wrote", OUT, "| slides:", len(prs.slides._sldIdLst))
