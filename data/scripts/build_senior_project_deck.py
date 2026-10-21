#!/usr/bin/env python3
"""Build the BloomShield senior-project defence deck.  v2 - density and type scale fixed.

WHAT v1 GOT WRONG (found by rendering all 12 slides and reading them as a designer)
-------------------------------------------------------------------------------------
1. TYPE TOO SMALL. Body text sat at 11-13.5 pt on a 13.33 in canvas, which projects at roughly
   4-5 pt from the back of a room. Minimum body is now 14.5 pt, card body 12.5-13 pt, table rows
   12.5 pt, footnotes 10 pt.
2. OVER-DENSE. Slides 3, 4, 7, 9 and 11 carried too many words at too small a size. The copy is
   cut: every slide states one idea, and the detail that was cut lives in the SRS.
3. THE SYSTEM DIAGRAM WAS CRAMPED AND MISALIGNED. Re-gridded as four equal columns, equal boxes,
   one baseline, one invariant bar underneath.
4. THE TWO RASTER FIGURES WERE ILLEGIBLE. docs/figures/*.png are research figures whose labels are
   9 pt on a 16.5 in canvas - about 4 pt once scaled to a slide. They are replaced by two figures
   re-plotted at presentation scale from the same measured numbers
   (data/scripts/fig_senior_deck_figures.py).
5. SCALE INCONSISTENCY. Oversized KPI numerals against undersized body text. Metrics and body now
   share a scale.

Design system: the deployed product's own tokens (frontend/src/app/globals.css), so the deck and
bloom-shield.com are one system. Type is IBM Plex Sans, the family's own typeface.
"""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

ROOT = Path("/root/bloomshield Latest")
OUT = ROOT / "docs/SeniorProject/BloomShield_Senior_Project.pptx"
FIG = ROOT / "docs/SeniorProject/figures"

BG = RGBColor(0x06, 0x12, 0x1A)
SURFACE = RGBColor(0x0B, 0x1B, 0x26)
LINE = RGBColor(0x1D, 0x36, 0x44)
INK = RGBColor(0xE8, 0xF2, 0xF6)
MUTED = RGBColor(0x8A, 0xA4, 0xB2)
FAINT = RGBColor(0x5F, 0x7B, 0x8A)
CYAN = RGBColor(0x43, 0xE8, 0xD8)
TEAL = RGBColor(0x2F, 0xD0, 0xA0)
AMBER = RGBColor(0xFF, 0xB4, 0x54)
RED = RGBColor(0xFF, 0x5D, 0x5D)
BLUE = RGBColor(0x6D, 0xB4, 0xE8)
SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

W, H = Inches(13.333), Inches(7.5)
M = Inches(0.85)
CW = W - 2 * M

prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]


def slide():
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG
    bg.line.fill.background(); bg.shadow.inherit = False
    return s


def rect(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None):
    sh = s.shapes.add_shape(shape, x, y, w, h)
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(1)
    sh.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    return sh


def text(s, x, y, w, h, runs, size=15, color=INK, font=SANS, bold=False, align=PP_ALIGN.LEFT,
         spacing=None, line_spacing=1.28, anchor=MSO_ANCHOR.TOP, space_after=0):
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
            f.color.rgb = ov.get("color", color)
            sp = ov.get("spacing", spacing)
            if sp:
                r._r.get_or_add_rPr().set("spc", str(int(sp * 100)))
    return tb


def eyebrow(s, label, y=Inches(0.58)):
    rect(s, M, y + Inches(0.055), Inches(0.32), Inches(0.055), fill=CYAN)
    text(s, M + Inches(0.48), y, CW - Inches(0.48), Inches(0.3), label.upper(), size=11, color=CYAN,
         font=MONO, bold=True, spacing=1.6)


def headline(s, head, y=Inches(0.95), size=31, w=None):
    return text(s, M, y, w or CW, Inches(1.3), head, size=size, color=INK, bold=True,
                line_spacing=1.12)


def footer(s, n):
    text(s, M, H - Inches(0.50), Inches(8), Inches(0.25),
         "BloomShield  ·  Senior Project  ·  Effat University", size=9.5, color=FAINT, font=MONO)
    text(s, W - M - Inches(1), H - Inches(0.50), Inches(1), Inches(0.25), f"{n:02d}", size=9.5,
         color=FAINT, font=MONO, align=PP_ALIGN.RIGHT)


def source(s, txt, y=None, w=None, x=None):
    text(s, x or M, y or H - Inches(0.92), w or CW, Inches(0.6), txt, size=10.5, color=MUTED,
         font=MONO, line_spacing=1.3)


def metric(s, x, y, w, value, label, note=None, color=CYAN, h=Inches(1.40), vsize=26):
    rect(s, x, y, w, h, fill=SURFACE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    text(s, x + Inches(0.24), y + Inches(0.18), w - Inches(0.48), Inches(0.5), value, size=vsize,
         color=color, font=MONO, bold=True)
    text(s, x + Inches(0.24), y + Inches(0.66), w - Inches(0.48), Inches(0.5), label, size=12,
         color=INK, line_spacing=1.22)
    if note:
        text(s, x + Inches(0.24), y + h - Inches(0.24), w - Inches(0.48), Inches(0.24), note,
             size=9.5, color=FAINT, font=MONO)


def card(s, x, y, w, h, title, body, accent=CYAN, tsize=14, bsize=12.5):
    rect(s, x, y, w, h, fill=SURFACE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    rect(s, x, y + Inches(0.30), Inches(0.05), Inches(0.30), fill=accent)
    text(s, x + Inches(0.28), y + Inches(0.28), w - Inches(0.54), Inches(0.6), title, size=tsize,
         color=INK, bold=True, line_spacing=1.14)
    text(s, x + Inches(0.28), y + Inches(0.95), w - Inches(0.54), h - Inches(1.1), body,
         size=bsize, color=MUTED, line_spacing=1.34)


def arrow(s, x, y, w, color):
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x, y, w, Inches(0.30))
    a.fill.solid(); a.fill.fore_color.rgb = color
    a.line.fill.background(); a.shadow.inherit = False
    return a


def caption(s, x, y, w, txt):
    text(s, x, y, w, Inches(0.5), txt, size=10.5, color=FAINT, font=MONO, line_spacing=1.3)


# ================================================================ 01 · TITLE
s = slide()
rect(s, 0, 0, Inches(0.14), H, fill=CYAN)
text(s, M, Inches(1.25), CW, Inches(0.3),
     "EFFAT UNIVERSITY  ·  BACHELOR OF SCIENCE IN COMPUTER SCIENCE", size=11.5, color=CYAN,
     font=MONO, bold=True, spacing=1.8)
text(s, M, Inches(1.80), CW, Inches(1.3), "BloomShield", size=68, color=INK, bold=True,
     line_spacing=1.0)
text(s, M, Inches(3.10), Inches(9.6), Inches(1.1),
     "Early warning and chemical-free intake protection\nfor seawater reverse osmosis desalination",
     size=22, color=MUTED, line_spacing=1.30)
rect(s, M, Inches(4.95), Inches(11.63), Inches(0.012), fill=LINE)
rect(s, M, Inches(5.53), Inches(11.63), Inches(0.012), fill=LINE)
rect(s, M + Inches(2.2), Inches(4.95), Inches(0.05), Inches(0.60), fill=CYAN)
o = s.shapes.add_shape(MSO_SHAPE.OVAL, M + Inches(2.11), Inches(4.32), Inches(0.24), Inches(0.24))
o.fill.solid(); o.fill.fore_color.rgb = CYAN; o.line.fill.background(); o.shadow.inherit = False
caption(s, M, Inches(5.72), Inches(6.4), "one buoy  ·  two tiers  ·  the operator authorises everything")
text(s, M, Inches(6.38), Inches(7.0), Inches(0.95),
     [[("Ahmad Balubaid", {"bold": True, "color": INK, "size": 13.5}),
       ("     Module 1 · data and bloom-risk model", {"color": MUTED, "size": 12.5})],
      [("Mohammed Fouad", {"bold": True, "color": INK, "size": 13.5}),
       ("     Module 2 · buoy hardware and ultrasonic treatment", {"color": MUTED, "size": 12.5})],
      [("Faisal Alkhalili", {"bold": True, "color": INK, "size": 13.5}),
       ("     Module 3 · dashboard, business case and market", {"color": MUTED, "size": 12.5})]],
     line_spacing=1.42)
text(s, W - M - Inches(4.0), Inches(6.38), Inches(4.0), Inches(0.95),
     [[("SUPERVISOR", {"color": FAINT, "size": 10, "font": MONO, "spacing": 1.4})],
      [("Dr. Noaman", {"color": INK, "size": 14, "bold": True})],
      [("19 October 2026  ·  version 1.0", {"color": FAINT, "size": 10, "font": MONO})]],
     align=PP_ALIGN.RIGHT, line_spacing=1.42)

# ================================================================ 02 · PROBLEM
s = slide()
eyebrow(s, "The problem")
headline(s, "One bloom cost a Saudi plant 28% of its daily production")
text(s, M, Inches(2.10), Inches(6.05), Inches(2.2),
     "In August 2021 a bloom in the Red Sea shut the Shuqaiq seawater reverse osmosis plant. "
     "Production was suspended, pumping to the Asir and Jazan regions was cut by 30%, and roughly "
     "28% of the plant's total daily output was lost.",
     size=15, color=MUTED, line_spacing=1.36)
text(s, M, Inches(3.60), Inches(6.05), Inches(1.5),
     [[("The cause was pretreatment clogging, not membrane damage. ", {"color": INK, "bold": True}),
       ("Existing media filters and coagulant dosing could not keep up with the algal load arriving "
        "at the intake — which is why the failure was sudden and total rather than gradual.",
        {"color": MUTED})]],
     size=15, line_spacing=1.36)
text(s, M, Inches(5.05), Inches(6.05), Inches(1.0),
     [[("Regionally it is not a one-off. ", {"color": INK, "bold": True}),
       ("The 2008–09 Gulf of Oman and Arabian Gulf bloom shut plants for weeks to months and was "
        "accompanied by more than 650 tonnes of fish deaths.", {"color": MUTED})]],
     size=14.5, line_spacing=1.34)
metric(s, W - M - Inches(5.45), Inches(2.10), Inches(2.58), "28%", "of total daily production lost",
       "SHUQAIQ, AUG 2021", color=RED, h=Inches(1.50))
metric(s, W - M - Inches(2.65), Inches(2.10), Inches(2.65), "30%", "cut in pumping to Asir and Jazan",
       "REGIONAL SUPPLY", color=AMBER, h=Inches(1.50))
text(s, W - M - Inches(5.45), Inches(3.85), Inches(5.45), Inches(1.1),
     "One event removed more than a month of output in a single day of operation. The loss is "
     "measured in production days, not in membranes.",
     size=14.5, color=MUTED, line_spacing=1.34)
source(s, "Desal. Water Treat. 252 (2022) — evidence ledger E28.   "
          "Gulf event: Richlen et al. (2010), Harmful Algae — E5.", y=Inches(6.45))
footer(s, 2)

# ================================================================ 03 · PRIOR ART
s = slide()
eyebrow(s, "Why it is still open")
headline(s, "Operators find out late, and every existing answer is partial")
cw, gap = Inches(2.78), Inches(0.17)
for i, (t, b, c) in enumerate([
        ("Satellite-only monitoring", "Blind under cloud, delayed by days.", BLUE),
        ("Chemical pretreatment", "Seawater DAF removes only 40–50% of algae.", AMBER),
        ("Intake design", "It works, but it changes the plant.", TEAL),
        ("Non-lytic ultrasound", "TRL 9 for lakes; unvalidated at sea.", RED)]):
    card(s, M + i * (cw + gap), Inches(2.20), cw, Inches(1.95), t, b, accent=c, tsize=14.5,
         bsize=13.5)
rect(s, M, Inches(4.70), CW, Inches(1.25), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.36), Inches(4.95), CW - Inches(0.72), Inches(0.9),
     [[("No system couples a validated in-situ forecast to a chemical-free, marine-intake-validated "
        "treatment. ", {"color": INK, "bold": True}),
       ("That is the gap — and it is a software problem before it is a hardware problem.",
        {"color": MUTED})]],
     size=15, line_spacing=1.34)
source(s, "Seawater DAF 40–50%: Guide ch. 9.  Subsurface intakes: Missimer et al. 2013.  "
          "Ultrasound TRL: Feasibility Study §4.3, §5.1.", y=Inches(6.35))
footer(s, 3)

# ================================================================ 04 · THE SYSTEM
s = slide()
eyebrow(s, "The system")
headline(s, "One buoy, two tiers, one human in the loop")
bw, bgap = Inches(2.55), Inches(0.47)
by, bh = Inches(2.05), Inches(2.80)
boxes = [
    ("INPUTS", CYAN, ["Satellite chlorophyll-a (Sentinel-3)",
                      "On-buoy sensors: DO, pH, T, turbidity",
                      "The plant's own turbidity and SDI record"]),
    ("TIER 1 · EARLY WARNING", CYAN, ["Ingestion and quality control",
                                      "22 features on the daily grid",
                                      "Risk model, then the decision rule"]),
    ("OPERATOR", TEAL, ["Reviews the risk and the recommendation",
                        "Acknowledges, authorises or refuses",
                        "The emergency stop never depends on the model"]),
    ("TIER 2 · TREATMENT", AMBER, ["Duty-cycled non-lytic ultrasound on the buoy",
                                   "Interlocks and a non-lysis stop rule",
                                   "No chemicals added to the feed water"]),
]
for i, (label, c, lines) in enumerate(boxes):
    x = M + i * (bw + bgap)
    _fill = RGBColor(0x0D, 0x2A, 0x28) if label == "OPERATOR" else SURFACE
    rect(s, x, by, bw, bh, fill=_fill, line=c, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    text(s, x + Inches(0.26), by + Inches(0.26), bw - Inches(0.5), Inches(0.3), label, size=11,
         color=c, font=MONO, bold=True, spacing=1.4)
    # one text frame per box: natural wrapping, no hand-placed baselines to collide with
    text(s, x + Inches(0.26), by + Inches(0.82), bw - Inches(0.52), bh - Inches(1.0),
         [[(ln, {})] for ln in lines], size=13, color=MUTED, line_spacing=1.24, space_after=9)
for i, c in enumerate([CYAN, TEAL, AMBER]):
    arrow(s, M + (i + 1) * bw + i * bgap + Inches(0.08), by + Inches(1.25), Inches(0.31), c)
rect(s, M, Inches(5.05), CW, Inches(1.30), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.36), Inches(5.28), CW - Inches(0.72), Inches(0.95),
     [[("The forecast is consumed, never asserted. ", {"color": INK, "bold": True}),
       ("The software holds no automatic actuation path: a treatment cycle is reachable only through "
        "a recorded human authorisation, and every reading, score, decision and cycle goes to an "
        "append-only log. If the treatment tier never validates, the early-warning tier still "
        "carries the product.", {"color": MUTED})]],
     size=14.5, line_spacing=1.34)
source(s, "Architecture per Feasibility Study §3.2, §5.2.  Software behaviour specified as 90 "
          "traced requirements — docs/SeniorProject/.", y=Inches(6.55))
footer(s, 4)

# ================================================================ 05 · MEASURED CORE
s = slide()
eyebrow(s, "What is already measured")
headline(s, "The forecasting core reaches AUC 0.899 on a holdout")
mw = Inches(2.20)
for i, (v, l, n, c) in enumerate([
        ("0.899", "AUC on the holdout", "MEASURED", CYAN),
        ("0.703", "PR-AUC", "MEASURED", CYAN),
        ("73.9%", "precision at 61.5% recall", "AT THE 9% THRESHOLD", TEAL),
        ("10 days", "median lead (range 2–30)", "MEASURED", TEAL)]):
    metric(s, M + i * (mw + Inches(0.16)), Inches(2.10), mw, v, l, n, color=c, h=Inches(1.50),
           vsize=25)
text(s, M, Inches(3.80), Inches(5.30), Inches(2.2),
     [[("10 of 10 major events, 2 of 2 medium events, 12 of 12 periods", {"color": INK, "bold": True}),
       (" captured on a 572-day holdout never inspected during development, with 78 positive days "
        "(13.6% of the window).", {"color": MUTED})],
      [("The strongest signals are not physical. ", {"color": INK, "bold": True}),
       ("Permutation importance on the frozen holdout puts the plant's own memory statistics first, "
        "while every external physical feature contributes approximately zero.", {"color": MUTED})]],
     size=14.5, line_spacing=1.34, space_after=10)
s.shapes.add_picture(str(FIG / "deck_feature_importance.png"), M + Inches(5.70), Inches(3.62),
                     width=Inches(5.93))
caption(s, M + Inches(5.70), Inches(6.55), Inches(5.93),
        "Permutation importance, Tampa frozen holdout — the plant's own record leads.")
source(s, "Measured on public data at one site — not a Gulf intake.", y=Inches(6.55), x=M,
       w=Inches(5.30))
footer(s, 5)

# ================================================================ 06 · WHY IN SITU
s = slide()
eyebrow(s, "The measurement that changed the design")
headline(s, "The in-situ record is the load-bearing input, not an enhancement")
metric(s, M, Inches(2.10), Inches(2.60), "0.830", "lag-1 autocorrelation, daily in-situ series",
       "MEASURED", color=CYAN, h=Inches(1.50))
metric(s, M + Inches(2.80), Inches(2.10), Inches(2.60), "0.311", "daily satellite box mean",
       "21.2% VALID PIXELS", color=AMBER, h=Inches(1.50))
text(s, M, Inches(3.85), Inches(5.30), Inches(2.2),
     [[("A seven-day warning needs a series that remembers. ", {"color": INK, "bold": True}),
       ("Daily satellite chlorophyll does not: its day-to-day change exceeds the variance of the "
        "series itself, so a seven-day extrapolation is noise.", {"color": MUTED})],
      [("We also report the null. ", {"color": INK, "bold": True}),
       ("On satellite-only data the pipeline scored 0.545 against a 0.614 persistence baseline — below "
        "the null. The software now raises a data-quality alarm instead of publishing the score.",
        {"color": MUTED})]],
     size=14.5, line_spacing=1.34, space_after=10)
s.shapes.add_picture(str(FIG / "deck_null_comparison.png"), M + Inches(5.70), Inches(2.35),
                     width=Inches(5.93))
caption(s, M + Inches(5.70), Inches(4.80), Inches(5.93),
        "a  forecastability  ·  b  the null, on satellite-only data")
source(s, "Autocorrelation and null comparisons: ledger E66, E4; Saudi Gulf case study.",
       y=Inches(6.60), x=M, w=Inches(5.30))
footer(s, 6)

# ================================================================ 07 · THE SOFTWARE
s = slide()
eyebrow(s, "The software")
headline(s, "90 requirements, every one traced and verifiable")
for i, (v, l) in enumerate([("8", "external interfaces"), ("35", "functional"), ("13", "performance"),
                             ("12", "design constraints"), ("22", "system attributes")]):
    x = M + i * Inches(2.34)
    text(s, x, Inches(2.05), Inches(2.2), Inches(0.45), v, size=27, color=CYAN, font=MONO, bold=True)
    text(s, x, Inches(2.56), Inches(2.2), Inches(0.4), l, size=12, color=MUTED)
    if i:
        rect(s, x - Inches(0.22), Inches(2.10), Inches(0.008), Inches(0.80), fill=LINE)
text(s, M, Inches(3.35), Inches(5.6), Inches(0.35), "FOUR WAYS A REQUIREMENT IS VERIFIED", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
vm = [("Test", "the behaviour occurs, including the cases where it must fail"),
      ("Analysis", "the property holds by construction — no actuation path, no look-ahead, no "
       "credential in an artefact"),
      ("Demonstration", "against a recorded dataset, with no live hardware present"),
      ("Measurement", "on a holdout window or a bench rig, with the protocol reported")]
yy = Inches(3.80)
for k, v in vm:
    text(s, M, yy, Inches(1.6), Inches(0.4), k, size=13, color=INK, bold=True)
    text(s, M + Inches(1.70), yy, Inches(4.05), Inches(0.6), v, size=12.5, color=MUTED, line_spacing=1.26)
    yy += Inches(0.64)
rect(s, M + Inches(6.15), Inches(3.20), Inches(5.48), Inches(3.32), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, M + Inches(6.45), Inches(3.46), Inches(4.9), Inches(0.35), "WHAT THE SPECIFICATION FORCES",
     size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
items = [("Every number is labelled.", "Measured and reproducible, or assumption."),
         ("Every claim has a null.", "Persistence on the same holdout, reported beside the model."),
         ("Every requirement can fail.", "If it cannot be shown to be violated, it is not a "
          "requirement."),
         ("The gaps are stated.", "Nine groups cannot close in this window; each one is listed.")]
yy = Inches(3.92)
for k, v in items:
    text(s, M + Inches(6.45), yy, Inches(4.9), Inches(0.3), k, size=13.5, color=INK, bold=True)
    text(s, M + Inches(6.45), yy + Inches(0.30), Inches(4.9), Inches(0.6), v, size=12.5, color=MUTED,
         line_spacing=1.26)
    yy += Inches(0.70)
source(s, "Software Requirements Specification v1.0 — 44 pages, A4, built from the supplied template "
          "in docs/SeniorProject/.", y=Inches(6.68))
footer(s, 7)

# ================================================================ 08 · VALIDATION
s = slide()
eyebrow(s, "How we will know")
headline(s, "Four hypotheses, and the bench is the critical path")
hy = [("H1", "Non-lytic settings stay effective under marine flow",
       "Bench rig, marine cultures, simulated current", CYAN),
      ("H2", "Treatment does not rupture cells",
       "Chlorophyll and protein leakage against control; a stop rule on every trial", CYAN),
      ("H3", "Fusion improves lead time and accuracy",
       "Back-test against historical satellite data and logged sensors", TEAL),
      ("H4", "The power budget fits the solar supply",
       "Measure the transducer draw, then model the energy balance", TEAL)]
for i, (k, t, m, c) in enumerate(hy):
    x = M + (i % 2) * Inches(5.90)
    y = Inches(2.05) + (i // 2) * Inches(1.40)
    rect(s, x, y, Inches(5.60), Inches(1.22), fill=SURFACE, line=LINE,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    text(s, x + Inches(0.26), y + Inches(0.22), Inches(0.6), Inches(0.3), k, size=13.5, color=c,
         font=MONO, bold=True)
    text(s, x + Inches(0.92), y + Inches(0.20), Inches(4.4), Inches(0.4), t, size=13.5, color=INK,
         bold=True, line_spacing=1.16)
    text(s, x + Inches(0.92), y + Inches(0.74), Inches(4.4), Inches(0.45), m, size=12, color=MUTED,
         line_spacing=1.26)
text(s, M, Inches(4.95), Inches(5.0), Inches(0.35), "FOUR DECISION GATES", size=10.5, color=CYAN,
     font=MONO, bold=True, spacing=1.5)
for i, (g, t) in enumerate([("1", "bench evidence"), ("2", "economics"), ("3", "pilot path"),
                             ("4", "safety & compliance")]):
    x = M + (i % 2) * Inches(2.85)
    y = Inches(5.35) + (i // 2) * Inches(0.68)
    rect(s, x, y, Inches(2.65), Inches(0.58), fill=SURFACE, line=LINE,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.10)
    text(s, x + Inches(0.22), y + Inches(0.15), Inches(0.4), Inches(0.3), g, size=13.5, color=CYAN,
         font=MONO, bold=True)
    text(s, x + Inches(0.64), y + Inches(0.16), Inches(1.9), Inches(0.3), t, size=12, color=INK)
text(s, M + Inches(6.75), Inches(4.95), Inches(5.73), Inches(1.5),
     [[("An honest negative bench result is a valid outcome, and is reported as one. ",
        {"color": INK, "bold": True}),
       ("If the ultrasound does not work at marine flow, the project pivots to the early-warning "
        "service and says so, rather than quietly widening the claim. The commercial case is built "
        "to survive that pivot.", {"color": MUTED})]],
     size=13.5, line_spacing=1.34)
footer(s, 8)

# ================================================================ 09 · FEASIBILITY
s = slide()
eyebrow(s, "Feasibility")
headline(s, "USD 8,049–23,574, 13–14 weeks, and no sea deployment")
text(s, M, Inches(2.02), Inches(6.0), Inches(0.32), "PROTOTYPE AND VALIDATION BUDGET (USD)",
     size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
rows = [("Ultrasonic transducer and signal generator", "1,500", "4,000"),
        ("Water-quality probes (DO, pH, temperature, turbidity)", "2,000", "6,000"),
        ("Test tank, pump and flow rig", "500", "1,500"),
        ("Algae cultures and laboratory analysis", "1,000", "3,000"),
        ("Controller, telemetry and wiring", "500", "1,500"),
        ("Solar panel and battery", "500", "1,500"),
        ("Buoy housing and mounting prototype", "1,000", "3,000"),
        ("Contingency (15%)", "1,050", "3,075"),
        ("Total", "8,049", "23,574")]
yy = Inches(2.44)
for i, (item, lo, hi) in enumerate(rows):
    last = i == len(rows) - 1
    if last:
        rect(s, M, yy - Inches(0.06), Inches(6.05), Inches(0.44), fill=RGBColor(0x10, 0x26, 0x2C))
        rect(s, M, yy - Inches(0.06), Inches(6.05), Inches(0.44), fill=None, line=CYAN)
    text(s, M + Inches(0.08), yy, Inches(4.2), Inches(0.3), item, size=12.5,
         color=INK if last else MUTED, bold=last)
    text(s, M + Inches(4.32), yy, Inches(0.8), Inches(0.3), lo, size=12.5, color=MUTED, font=MONO,
         align=PP_ALIGN.RIGHT, bold=last)
    text(s, M + Inches(5.22), yy, Inches(0.8), Inches(0.3), hi, size=12.5,
         color=INK if last else MUTED, font=MONO, align=PP_ALIGN.RIGHT, bold=last)
    yy += Inches(0.395)
    if not last:
        rect(s, M, yy - Inches(0.06), Inches(6.05), Inches(0.008), fill=LINE)
text(s, M + Inches(6.55), Inches(2.02), Inches(5.0), Inches(0.32), "WHAT THE WINDOW ALLOWS",
     size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
for i, (k, v, c) in enumerate([
        ("Bench validation", "inside the window — the critical path", TEAL),
        ("Sea prototype", "not achievable in 13–14 weeks", AMBER),
        ("Signed pilot", "not achievable in this window", AMBER),
        ("Regulatory approval", "permits and noise limits unresolved", RED)]):
    y = Inches(2.48) + i * Inches(0.72)
    rect(s, M + Inches(6.55), y + Inches(0.11), Inches(0.11), Inches(0.11), fill=c)
    text(s, M + Inches(6.88), y, Inches(2.4), Inches(0.3), k, size=13.5, color=INK, bold=True)
    text(s, M + Inches(9.32), y, Inches(2.2), Inches(0.45), v, size=12.5, color=MUTED, line_spacing=1.22)
text(s, M + Inches(6.55), Inches(5.45), Inches(5.0), Inches(1.2),
     [[("The system as a marine-intake product sits at TRL 3–4, ", {"color": INK, "bold": True}),
       ("and every material in this project states that readiness level openly. Field deployment "
        "follows only if the bench criteria are met.", {"color": MUTED})]],
     size=13.5, line_spacing=1.34)
source(s, "Feasibility Study §8.1, §9, §5.1, §11.3.  Planning assumptions, not supplier quotations.",
       y=Inches(6.55))
footer(s, 9)

# ================================================================ 10 · BUSINESS CASE
s = slide()
eyebrow(s, "The business case")
headline(s, "The value case is one avoided shutdown; early warning carries it alone")
for i, (v, l, n, c) in enumerate([
        ("100,000 m³/d", "reference plant capacity", "PLANNING CASE", CYAN),
        ("USD 100,000", "one day of shutdown at USD 1.00/m³", "PLANNING CASE", AMBER),
        ("USD 410,000", "five-year cost of the deployment", "2 BUOYS · 100K EACH", CYAN),
        ("≈ 4.1 days", "of avoided shutdown to break even", "OVER FIVE YEARS", TEAL)]):
    metric(s, M + i * Inches(2.90), Inches(2.10), Inches(2.72), v, l, n, color=c, h=Inches(1.50),
           vsize=20)
text(s, M, Inches(3.95), Inches(6.05), Inches(2.2),
     [[("Revenue is three streams: ", {"color": INK, "bold": True}),
       ("buoy sale or lease per intake, an annual subscription for the dashboard, prediction and "
        "monitoring service, and maintenance contracts. The entry route is a pilot at one intake.",
        {"color": MUTED})],
      [("The economics are favourable when blooms are frequent or treatment is effective, and weak "
        "when both are low. ", {"color": INK, "bold": True}),
       ("That is why measured effectiveness and site-specific bloom history are the two inputs we "
        "most need from a pilot partner.", {"color": MUTED})]],
     size=14.5, line_spacing=1.34, space_after=10)
rect(s, M + Inches(6.55), Inches(3.95), Inches(5.08), Inches(1.95), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(6.85), Inches(4.22), Inches(4.4), Inches(0.3), "THE FALLBACK IS DELIBERATE",
     size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(6.85), Inches(4.66), Inches(4.4), Inches(1.1),
     "If the ultrasound proves ineffective at sea, the monitoring service still carries a revenue "
     "case at lower capex. We sell the warning first and the treatment only once it is validated.",
     size=13, color=MUTED, line_spacing=1.34)
source(s, "Feasibility Study §8.2–§8.4.  Every figure is a planning assumption — plant size, water "
          "value, unit cost, operating ratio, subscription fee, 30-day avoided event — not a quotation.",
       y=Inches(6.45))
footer(s, 10)

# ================================================================ 11 · LIMITS
s = slide()
eyebrow(s, "What could kill this")
headline(s, "The treatment tier is unproven; the forecast is not yet local")
risks = [("R1", "Ultrasound is ineffective at marine flow or for local species", "Medium / High",
          "Early bench trials with simulated flow; retune per species; fall back to early warning",
          RED),
         ("R2", "Cell lysis or toxin release in some species", "Low / High",
          "Leakage checks in every trial, with a stop rule fixed in advance", AMBER),
         ("R3", "The fusion model does not beat satellite-only", "Medium / Medium",
          "Early back-testing against a simple, transparent baseline", AMBER)]
yy = Inches(2.10)
for k, t, sev, mit, c in risks:
    rect(s, M, yy, Inches(7.40), Inches(1.18), fill=SURFACE, line=LINE,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    text(s, M + Inches(0.28), yy + Inches(0.22), Inches(0.5), Inches(0.3), k, size=13, color=c,
         font=MONO, bold=True)
    text(s, M + Inches(0.90), yy + Inches(0.20), Inches(4.5), Inches(0.45), t, size=13, color=INK,
         bold=True, line_spacing=1.16)
    text(s, M + Inches(5.50), yy + Inches(0.22), Inches(1.7), Inches(0.3), sev, size=11, color=c,
         font=MONO, align=PP_ALIGN.RIGHT)
    text(s, M + Inches(0.90), yy + Inches(0.76), Inches(6.3), Inches(0.35), mit, size=12,
         color=MUTED)
    yy += Inches(1.32)
text(s, M + Inches(7.85), Inches(2.10), Inches(4.58), Inches(0.32),
     "AND TWO THINGS WE CANNOT YET FIX", size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(7.85), Inches(2.56), Inches(4.58), Inches(2.7),
     [[("The forecast is measured on public data at one site, ", {"color": INK, "bold": True}),
       ("on a different coastline, with different species and seasonality. It sets a floor for the "
        "target site; it does not forecast what the target site will do.", {"color": MUTED})],
      [("Permitting and underwater noise limits are unresolved, ", {"color": INK, "bold": True}),
       ("and no deployment is possible until a marine permit route and a noise assessment exist. "
        "Both are scoped before any pilot conversation.", {"color": MUTED})]],
     size=13.5, line_spacing=1.34, space_after=12)
rect(s, M + Inches(7.85), Inches(5.30), Inches(4.58), Inches(1.05), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
text(s, M + Inches(8.15), Inches(5.52), Inches(3.98), Inches(0.7),
     "Readiness level is stated openly in every material: the system as a marine-intake product is "
     "at TRL 3–4.", size=13, color=INK, bold=True, line_spacing=1.30)
source(s, "Risk register R1–R10 and readiness assessment: Feasibility Study §10, §11.3.", y=Inches(6.55))
footer(s, 11)

# ================================================================ 12 · TEAM & NEXT
s = slide()
eyebrow(s, "Team and next steps")
headline(s, "Three modules, thirteen weeks, one decision per step")
mods = [("Module 1", "Data and bloom-risk model", "Ahmad Balubaid",
         "Sentinel-3 and CMEMS ingestion, the fusion model, validation and back-testing", CYAN),
        ("Module 2", "Buoy hardware and ultrasound", "Mohammed Fouad",
         "Sensors, power budget, hull and solar, the transducer rig and duty cycling", AMBER),
        ("Module 3", "Dashboard, business case and market", "Faisal Alkhalili",
         "Operator interface, alert rules, database schema, cost model and pilot proposal", TEAL)]
for i, (k, t, who, what, c) in enumerate(mods):
    x = M + i * Inches(3.92)
    rect(s, x, Inches(2.10), Inches(3.72), Inches(1.95), fill=SURFACE, line=LINE,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    text(s, x + Inches(0.28), Inches(2.30), Inches(3.2), Inches(0.3), k.upper(), size=10, color=c,
         font=MONO, bold=True, spacing=1.5)
    text(s, x + Inches(0.28), Inches(2.64), Inches(3.2), Inches(0.4), t, size=14, color=INK,
         bold=True, line_spacing=1.14)
    text(s, x + Inches(0.28), Inches(3.12), Inches(3.2), Inches(0.3), who, size=12.5, color=c)
    text(s, x + Inches(0.28), Inches(3.48), Inches(3.2), Inches(0.5), what, size=11.5, color=MUTED,
         line_spacing=1.26)
text(s, M, Inches(4.40), Inches(6.4), Inches(0.32), "THE NEXT FOUR STEPS", size=10.5, color=CYAN,
     font=MONO, bold=True, spacing=1.5)
steps = ["Signed access to 12–24 months of intake logs, then re-run the same protocol on them.",
         "Measure the transducer's power draw, and close the energy balance on it.",
         "Retune the ultrasound for marine cultures, and fix the non-lysis limit in advance.",
         "Make the operator interface a deployable service, with no treatment tier attached."]
yy = Inches(4.80)
for i, st in enumerate(steps):
    text(s, M, yy, Inches(0.4), Inches(0.3), f"{i+1}", size=12, color=CYAN, font=MONO, bold=True)
    text(s, M + Inches(0.45), yy, Inches(6.0), Inches(0.55), st, size=12.5, color=MUTED,
         line_spacing=1.28)
    yy += Inches(0.58)
rect(s, M + Inches(7.05), Inches(4.40), Inches(4.58), Inches(1.85), fill=SURFACE, line=CYAN,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(7.35), Inches(4.70), Inches(3.9), Inches(0.3), "WHAT TO REMEMBER", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(7.35), Inches(5.10), Inches(3.9), Inches(1.0),
     "The forecast exists. The decision is the product — and no machine makes it alone.",
     size=17, color=INK, bold=True, line_spacing=1.24)
footer(s, 12)

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print("wrote", OUT, "| slides:", len(prs.slides._sldIdLst))
