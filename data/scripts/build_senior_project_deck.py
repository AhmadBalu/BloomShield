#!/usr/bin/env python3
"""Build the BloomShield senior-project defence deck (10-minute structure).

STRUCTURE REQUIRED BY THE EXAMINER
  1  Problem considered
  2  Market study and Business Model Canvas
  3  Literature review - the studies whose outcomes decided the design
  4  The gap, derived from 2 and 3, with the SDG and Vision 2030 alignment
  5  Problem definition, then the objectives of the software
  6  Gantt chart, requirements analysis, use cases, ending on the traceability matrix

DESIGN (claude-design): surface is Decide/Learn - a defence talk, so one idea per slide and the
headline states the takeaway. Tokens are lifted verbatim from the deployed product's own stylesheet
(frontend/src/app/globals.css) so the deck and bloom-shield.com are one system. Type is IBM Plex
Sans, the typeface the project figures are set in.

EVERY NUMBER is measured, published, or labelled a planning assumption. No figure is invented, and
no source document's excluded claims are propagated.

VERIFY WITH:  python3 data/scripts/check_deck_layout.py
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


# ---------------------------------------------------------------- primitives
def slide():
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG
    bg.line.fill.background(); bg.shadow.inherit = False
    return s


def rect(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None, lw=Pt(1)):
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


def eyebrow(s, label):
    rect(s, M, Inches(0.635), Inches(0.32), Inches(0.055), fill=CYAN)
    text(s, M + Inches(0.48), Inches(0.58), CW - Inches(0.48), Inches(0.3), label.upper(), size=11,
         color=CYAN, font=MONO, bold=True, spacing=1.6)


def headline(s, head, size=31, w=None, y=Inches(0.95)):
    return text(s, M, y, w or CW, Inches(1.0), head, size=size, color=INK, bold=True,
                line_spacing=1.12)


def footer(s, n):
    text(s, M, H - Inches(0.50), Inches(8), Inches(0.25),
         "BloomShield  ·  Senior Project  ·  Effat University", size=9.5, color=FAINT, font=MONO)
    text(s, W - M - Inches(1), H - Inches(0.50), Inches(1), Inches(0.25), f"{n:02d}", size=9.5,
         color=FAINT, font=MONO, align=PP_ALIGN.RIGHT)


def source(s, txt, y=None, w=None, x=None):
    text(s, x or M, y or H - Inches(0.92), w or CW, Inches(0.45), txt, size=10.5, color=MUTED,
         font=MONO, line_spacing=1.3)


def caption(s, x, y, w, txt):
    text(s, x, y, w, Inches(0.5), txt, size=10.5, color=FAINT, font=MONO, line_spacing=1.3)


def metric(s, x, y, w, value, label, note=None, color=CYAN, h=Inches(1.50), vsize=25):
    rect(s, x, y, w, h, fill=SURFACE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    text(s, x + Inches(0.24), y + Inches(0.18), w - Inches(0.48), Inches(0.5), value, size=vsize,
         color=color, font=MONO, bold=True)
    text(s, x + Inches(0.24), y + Inches(0.66), w - Inches(0.48), Inches(0.5), label, size=12,
         color=INK, line_spacing=1.22)
    if note:
        text(s, x + Inches(0.24), y + h - Inches(0.24), w - Inches(0.48), Inches(0.24), note,
             size=9.5, color=FAINT, font=MONO)


def panel(s, x, y, w, h, title, items, accent=CYAN, bsize=12, gap=6, title_size=10.5):
    rect(s, x, y, w, h, fill=SURFACE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    text(s, x + Inches(0.26), y + Inches(0.24), w - Inches(0.5), Inches(0.3), title.upper(),
         size=title_size, color=accent, font=MONO, bold=True, spacing=1.4)
    paras = [[(t, {})] for t in items]
    text(s, x + Inches(0.26), y + Inches(0.66), w - Inches(0.52), h - Inches(0.9), paras,
         size=bsize, color=MUTED, line_spacing=1.28, space_after=gap)


def grid(s, x, y, w, cols, header, rows, size=11, header_size=9.5, rowh=Inches(0.46),
         head_h=Inches(0.34)):
    """cols: fractional widths. rows: list of rows; each cell is a string."""
    xs, acc = [], 0.0
    for c in cols:
        xs.append(x + Emu(int(w * acc)))
        acc += c
    ws = [Emu(int(w * c)) for c in cols]
    for i, hcell in enumerate(header):
        text(s, xs[i] + Inches(0.10), y, ws[i] - Inches(0.16), head_h, hcell.upper(),
             size=header_size, color=CYAN, font=MONO, bold=True, spacing=1.2, line_spacing=1.15)
    rect(s, x, y + head_h - Inches(0.05), w, Inches(0.008), fill=CYAN)
    yy = y + head_h + Inches(0.06)
    for r_i, row in enumerate(rows):
        for i, cell in enumerate(row):
            text(s, xs[i] + Inches(0.10), yy, ws[i] - Inches(0.18), rowh, cell, size=size,
                 color=INK if i == 0 else MUTED, line_spacing=1.22, bold=(i == 0))
        yy += rowh
        if r_i < len(rows) - 1:
            rect(s, x, yy - Inches(0.055), w, Inches(0.006), fill=LINE)
    return yy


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
caption(s, M, Inches(5.72), Inches(6.4),
        "one buoy  ·  two tiers  ·  the operator authorises everything")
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

# ================================================================ 02 · PROBLEM CONSIDERED
s = slide()
eyebrow(s, "1 · Problem considered")
headline(s, "A bloom can shut a desalination plant for weeks")
text(s, M, Inches(2.05), Inches(6.05), Inches(1.6),
     "In August 2021 a bloom in the Red Sea shut the Shuqaiq seawater reverse osmosis plant. "
     "Production was suspended, pumping to the Asir and Jazan regions was cut by 30%, and roughly "
     "28% of the plant's total daily output was lost.",
     size=15, color=MUTED, line_spacing=1.34)
text(s, M, Inches(3.55), Inches(6.05), Inches(1.3),
     [[("The cause was pretreatment clogging, not membrane damage. ", {"color": INK, "bold": True}),
       ("Media filters and coagulant dosing could not keep up with the algal load arriving at the "
        "intake — which is why the failure was sudden and total rather than gradual.",
        {"color": MUTED})]],
     size=15, line_spacing=1.34)
rect(s, M, Inches(4.95), Inches(6.05), Inches(0.012), fill=LINE)
text(s, M, Inches(5.15), Inches(6.05), Inches(1.1),
     [[("And operators learn late. ", {"color": INK, "bold": True}),
       ("Satellite bulletins arrive days late and are blind under cloud; manual sampling is sparse. "
        "There is no non-chemical option at the intake, and no way to act before the plant is already "
        "in trouble.", {"color": MUTED})]],
     size=14.5, line_spacing=1.32)
metric(s, W - M - Inches(5.45), Inches(2.05), Inches(2.58), "28%",
       "of total daily production lost", "SHUQAIQ, AUG 2021", color=RED)
metric(s, W - M - Inches(2.65), Inches(2.05), Inches(2.65), "30%",
       "cut in pumping to Asir and Jazan", "REGIONAL SUPPLY", color=AMBER)
text(s, W - M - Inches(5.45), Inches(3.80), Inches(5.45), Inches(1.2),
     [[("Regionally it is not a one-off. ", {"color": INK, "bold": True}),
       ("The 2008–09 Gulf of Oman and Arabian Gulf bloom shut plants for weeks to months and was "
        "accompanied by more than 650 tonnes of fish deaths.", {"color": MUTED})]],
     size=14, line_spacing=1.32)
source(s, "Desal. Water Treat. 252 (2022) — evidence ledger E28.   "
          "Gulf event: Richlen et al. (2010), Harmful Algae — E5.", y=Inches(6.50))
footer(s, 2)

# ================================================================ 03 · MARKET STUDY
s = slide()
eyebrow(s, "2 · Market study")
headline(s, "The customer is defined; the market size is not yet measured")
c1, c2 = Inches(3.55), Inches(4.05)
panel(s, M, Inches(2.00), c1, Inches(2.70), "Who we serve", [
    "Primary user: plant operations manager, in a control room",
    "Economic buyer: the plant operator or asset owner; also IWP developers",
    "Ideal: prior HAB exposure, satellite-or-manual monitoring only",
    "And no non-chemical treatment at the intake today"], accent=CYAN, bsize=11.5, gap=8)
panel(s, M + c1 + Inches(0.20), Inches(2.00), c2, Inches(2.70), "How we size it", [
    "TAM: all SWRO intakes worldwide exposed to HAB risk",
    "SAM: GCC and Red Sea open-coast intakes with documented exposure",
    "SOM: intakes reachable in 3–5 years through pilot partners",
    "The size still has to be measured: the approach is fixed, the number is not"],
    accent=AMBER, bsize=11.5, gap=8)
panel(s, M + c1 + c2 + Inches(0.40), Inches(2.00), c1, Inches(2.70), "Who we compete with", [
    "LG Sonic MPC-Buoy: solar buoy, non-lytic ultrasound, TRL 9 — lakes and reservoirs",
    "Conventional DAF and coagulation: chemical opex, acts after the bloom arrives",
    "Satellite-only monitoring: no ground truth, no treatment, blind under cloud"],
    accent=RED, bsize=11.5, gap=8)
rect(s, M, Inches(4.95), CW, Inches(1.05), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.36), Inches(5.16), CW - Inches(0.72), Inches(0.8),
     [[("No direct competitor for a marine intake. ", {"color": INK, "bold": True}),
       ("The main competitive threat is an incumbent adapting its reservoir product to the coast — "
        "which is why the entry route is a pilot at one intake, and why the first product sold is "
        "the warning rather than the hardware.", {"color": MUTED})]],
     size=14, line_spacing=1.32)
source(s, "Feasibility Study §4.1–§4.4; competitor data reflects publicly described "
          "capabilities and should be re-checked before external use.", y=Inches(6.30))
footer(s, 3)

# ================================================================ 04 · BUSINESS MODEL CANVAS
s = slide()
eyebrow(s, "2 · Business Model Canvas")
headline(s, "Nine blocks, one revenue engine")
bw = Inches(2.234)
gap = Inches(0.115)
r1y, r1h = Inches(1.95), Inches(2.18)
r2y, r2h = Inches(4.25), Inches(2.02)
r3y, r3h = Inches(6.40), Inches(0.46)
top = [
    ("Key partners", ["SWCC and GCC SWRO operators: pilot site, access",
                      "MEDRC: desal R&D, intake engineering",
                      "Copernicus Marine / Sentinel-3: free data",
                      "Suppliers; Saudi regulators"]),
    ("Key activities", ["Build the fusion risk model and dashboard",
                        "Validate non-lytic ultrasound at intake flow",
                        "Integrate sensors, transducer and solar on one buoy",
                        "Secure a pilot partner; build the model"]),
    ("Value propositions", ["Predict blooms at the intake, treat them without chemicals",
                            "Warning fused with on-buoy DO, pH, T, turbidity",
                            "Ultrasound: cells sink intact, no toxin release",
                            "Solar: no shore power, remote intakes reachable"]),
    ("Customer relationships", ["Operator-in-the-loop: the dashboard recommends, a human approves",
                                "Subscription: dashboard, alerts, model updates",
                                "Service: support, recalibration, antifouling"]),
    ("Customer segments", ["Primary: mid-to-large GCC and Red Sea SWRO operators",
                           "Also: independent water producers and IWP developers",
                           "Ideal: prior HAB exposure, no in-situ layer today"]),
]
for i, (title, items) in enumerate(top):
    panel(s, M + i * (bw + gap), r1y, bw, r1h, title, items, accent=CYAN, bsize=9.5, gap=5,
          title_size=9.5)
bot = [
    (2, "Key resources", ["Data: Sentinel-3 / CMEMS chlorophyll-a, free and public",
                       "Hardware: sensors, transducer, solar, controller, telemetry",
                       "Lab: bench rig, test tank, algae cultures",
                       "IP: fusion model, dashboard, bench-to-field dataset"]),
    (2, "Cost structure", ["Buoy capex per unit, final after bench power-draw data",
                        "Current R&D: rig, tank, cultures, probes",
                        "Opex: antifouling, recalibration, telemetry, boat time",
                        "Compliance: marine and acoustic permits"]),
    (1, "Revenue streams", ["Buoy sale or lease per intake",
                         "Monitoring subscription and maintenance contracts",
                         "Value anchor: avoided production loss, not chemicals"]),
]
bx = M
for span, title, items in bot:
    width = bw * span + gap * (span - 1)
    panel(s, bx, r2y, width, r2h, title, items, accent=AMBER, bsize=9.5, gap=5, title_size=9.5)
    bx += width + gap
rect(s, M, r3y, CW, r3h, fill=SURFACE, line=LINE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, M + Inches(0.26), r3y + Inches(0.14), Inches(1.0), Inches(0.26), "CHANNELS", size=9.5,
     color=TEAL, font=MONO, bold=True, spacing=1.4)
text(s, M + Inches(1.40), r3y + Inches(0.13), Inches(10.0), Inches(0.3),
     "Mentor and Miyahthon network  ·  direct B2B sales to operators and IWP developers  ·  pilot "
     "demonstrations at a live intake  ·  the web dashboard as the service", size=10, color=MUTED)
caption(s, M, Inches(6.95), CW, "Source: the project Business Model Canvas, condensed for the slide.")

# ================================================================ 05 · LITERATURE REVIEW
s = slide()
eyebrow(s, "3 · Literature review")
headline(s, "Six studies decided the design")
rows = [
    ["Berman et al. — full-scale Mediterranean SWRO",
     "pretreatment removal of chlorophyll and SDI against TEP",
     "~90% chlorophyll, only ~30% of TEP",
     "the dissolved fraction is what pretreatment cannot remove"],
    ["Desalination Guide ch. 9 (Voutchkov)",
     "algal removal achievable in seawater DAF in practice",
     "40–50%, against 90–99% in fresh water",
     "chemical pretreatment is incomplete exactly where it matters"],
    ["Missimer et al. 2013 (KAUST)",
     "subsurface intakes as intake and pretreatment together",
     "SDI −75–90%, nearly all algae removed, opex −5–30%",
     "a design alternative, not a warning — so we forecast"],
    ["Richlen et al. 2010 (Gulf of Oman)",
     "regional bloom impact on Gulf plants",
     "weeks-to-months of shutdowns, >650 t fish deaths",
     "the exposure is regional and recurring, not local"],
    ["Shuqaiq 2021 — Desal. Water Treat. 252",
     "a Saudi production-loss event at an SWRO plant",
     "28% of daily output lost, pumping −30%",
     "our anchor: the loss is production, not membranes"],
    ["Our own measurement (ledger E66)",
     "lag-1 autocorrelation of the daily series",
     "in-situ 0.830 against satellite 0.311, 21.2% valid pixels",
     "in-situ data is load-bearing — so the buoy exists"],
]
grid(s, M, Inches(1.95), CW, [0.24, 0.27, 0.24, 0.25],
     ["Study", "What it measured", "Outcome", "Consequence for our design"], rows,
     size=11, rowh=Inches(0.62), head_h=Inches(0.32))
rect(s, M, Inches(5.95), CW, Inches(0.85), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.36), Inches(6.15), CW - Inches(0.72), Inches(0.6),
     [[("Three things the literature agrees on: ", {"color": INK, "bold": True}),
       ("the loss is production rather than membranes; chemical pretreatment is incomplete in "
        "seawater; and daily satellite chlorophyll cannot support a seven-day warning.",
        {"color": MUTED})]],
     size=13.5, line_spacing=1.30)
source(s, "Berman et al.; Guide ch. 9; Missimer et al. 2013; Richlen et al. 2010; Desal. Water "
          "Treat. 252 (2022); ledger E66.", y=Inches(6.78))
footer(s, 5)

# ================================================================ 06 · GAP, SDGs, VISION 2030
s = slide()
eyebrow(s, "4 · The gap, and where it sits")
headline(s, "Nobody couples a validated forecast to a chemical-free marine treatment")
text(s, M, Inches(1.95), Inches(5.55), Inches(0.32), "THE GAP, DERIVED FROM 2 AND 3", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
gap_items = [
    "Monitoring without ground truth: satellite products are delayed, patchy and blind under cloud.",
    "Treatment without validation: non-lytic ultrasound is proven for lakes, not for open-coast, "
    "high-flow intakes.",
    "Intake design without warning: subsurface intakes work, but they are a capital project, not a "
    "timing tool.",
    "And no decision layer: an operator faces a cost-loss decision with no calibrated, timely, "
    "auditable evidence behind it.",
]
yy = Inches(2.38)
for g in gap_items:
    rect(s, M, yy + Inches(0.09), Inches(0.10), Inches(0.10), fill=CYAN)
    text(s, M + Inches(0.30), yy, Inches(5.20), Inches(0.7), g, size=13, color=MUTED,
         line_spacing=1.30)
    yy += Inches(0.72)
rect(s, M, Inches(5.45), Inches(5.55), Inches(1.05), fill=SURFACE, line=CYAN,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.30), Inches(5.66), Inches(4.95), Inches(0.7),
     [[("So the gap is a software gap. ", {"color": INK, "bold": True}),
       ("A treatment layer needs a decision layer that is right, timely and auditable.",
        {"color": MUTED})]],
     size=13, line_spacing=1.30)
text(s, M + Inches(6.05), Inches(1.95), Inches(6.43), Inches(0.32), "POLICY ALIGNMENT", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(6.05), Inches(2.34), Inches(6.43), Inches(1.3),
     [[("Saudi Vision 2030. ", {"color": INK, "bold": True}),
       ("The National Water Programme treats water security as a national priority, and the National "
        "Water Strategy 2030 sets the goal of a sustainable water sector by 2030 that safeguards "
        "water, the environment and the supply of high-quality services. The Environment Vision "
        "carries the same commitment on the resource side.", {"color": MUTED})]],
     size=12.5, line_spacing=1.30)
sdgs = [("SDG 6", "clean water and sanitation — secure the source, not just the plant", CYAN),
        ("SDG 9", "resilient desalination infrastructure and innovation", BLUE),
        ("SDG 12", "less chemical opex in the pretreatment stage", TEAL),
        ("SDG 13", "warming seas mean more frequent blooms", AMBER),
        ("SDG 14", "no toxin release into the sea, and no fish kill", RED)]
yy = Inches(3.78)
for k, v, c in sdgs:
    rect(s, M + Inches(6.05), yy + Inches(0.055), Inches(0.66), Inches(0.28), fill=c,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
    text(s, M + Inches(6.05), yy + Inches(0.085), Inches(0.66), Inches(0.24), k, size=10, color=BG,
         font=MONO, bold=True, align=PP_ALIGN.CENTER)
    text(s, M + Inches(6.88), yy + Inches(0.06), Inches(5.60), Inches(0.3), v, size=12.5, color=MUTED)
    yy += Inches(0.50)
source(s, "Saudi Vision 2030 National Water Programme and Environment Vision; National Water "
          "Strategy 2030 (Deputy Ministry of Water); UN Sustainable Development Goals 6, 9, 12, 13, 14.",
       y=Inches(6.62))
footer(s, 6)

# ================================================================ 07 · PROBLEM DEFINITION AND OBJECTIVES
s = slide()
eyebrow(s, "5 · Problem definition and objectives")
headline(s, "The problem, framed — and what the software must therefore do")
rect(s, M, Inches(1.95), Inches(5.35), Inches(4.35), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, M + Inches(0.30), Inches(2.20), Inches(4.75), Inches(0.3), "THE PROBLEM, FRAMED", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(0.30), Inches(2.62), Inches(4.75), Inches(3.4),
     [[("A Gulf or Red Sea SWRO plant cannot act on a bloom it learns about late.",
        {"color": INK, "bold": True})],
      [("Satellite products are delayed and blind under cloud. Pretreatment removes chlorophyll but "
        "only about a third of the dissolved fraction that makes the fouling. No chemical-free "
        "treatment has been validated at a marine intake. So the operator faces a cost-loss decision "
        "with no calibrated, timely, auditable evidence behind it, and no chemical-free option to "
        "act on.", {"color": MUTED})],
      [("The software is the enabling layer. ", {"color": INK, "bold": True}),
       ("If the decision layer is right, the treatment layer becomes worth buying; if the treatment "
        "never validates, the decision layer still stands alone as a product.", {"color": MUTED})]],
     size=13.5, line_spacing=1.32, space_after=10)
text(s, M + Inches(5.90), Inches(1.95), Inches(6.58), Inches(0.32),
     "WHAT THE SOFTWARE MUST CONTAIN", size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
objs = [
    ("O1", "Ingest and quality-control satellite and in-situ data with full provenance, and never "
     "write a value it did not measure", "FR-DAT-01…05"),
    ("O2", "Estimate bloom risk at the intake as a calibrated probability, with its uncertainty and "
     "the baseline it must beat", "FR-MOD-01…04"),
    ("O3", "Convert risk into a recommendation using the site's own cost and loss, not a fixed "
     "threshold", "FR-MOD-05…06"),
    ("O4", "Keep the operator in the loop: no actuation path, a recorded authorisation, and an "
     "emergency stop that does not need the model", "FR-DEC-02…04"),
    ("O5", "Make every number auditable and every claim falsifiable, including the null "
     "comparison", "SA-ACC-01…05"),
]
yy = Inches(2.38)
for k, v, reqs in objs:
    text(s, M + Inches(5.90), yy, Inches(0.5), Inches(0.3), k, size=13, color=CYAN, font=MONO,
         bold=True)
    text(s, M + Inches(6.42), yy, Inches(4.55), Inches(0.7), v, size=12.5, color=MUTED,
         line_spacing=1.26)
    text(s, M + Inches(11.10), yy, Inches(1.38), Inches(0.3), reqs, size=10, color=FAINT, font=MONO,
         align=PP_ALIGN.RIGHT)
    yy += Inches(0.78)
source(s, "Framed from the gap (slide 4) against the literature (slide 3) and the market (slide 2). "
          "Requirement identifiers refer to the Software Requirements Specification.",
       y=Inches(6.62))
footer(s, 7)

# ================================================================ 08 · GANTT
s = slide()
eyebrow(s, "6 · Plan")
headline(s, "Three modules in parallel, and one critical path")
s.shapes.add_picture(str(FIG / "deck_gantt.png"), M, Inches(1.95), width=Inches(7.15))
caption(s, M, Inches(6.62), Inches(7.55),
        "Tasks and module ownership: project Gantt document.  Durations: Feasibility Study §9.")
panel(s, M + Inches(7.80), Inches(1.95), Inches(4.68), Inches(2.30), "The critical path", [
    "Procurement and rig set-up",
    "First bench trials",
    "Parameter refinement",
    "The cost and power model",
    "A delay early in the chain compresses every later phase"], accent=AMBER, bsize=12, gap=7)
panel(s, M + Inches(7.80), Inches(4.42), Inches(4.68), Inches(2.15), "What the window allows", [
    "A 13–14 week build window, plus the report and rehearsal tail",
    "Bench validation, and only bench validation",
    "No sea prototype, no signed pilot, no regulatory approval",
    "An honest partial or negative bench result is a valid outcome"], accent=CYAN, bsize=12, gap=7)
footer(s, 8)

# ================================================================ 09 · REQUIREMENTS ANALYSIS
s = slide()
eyebrow(s, "6 · Requirements analysis")
headline(s, "90 requirements, and how each one is verified")
for i, (v, l) in enumerate([("8", "external interfaces"), ("35", "functional"), ("13", "performance"),
                             ("12", "design constraints"), ("22", "system attributes")]):
    x = M + i * Inches(2.34)
    text(s, x, Inches(1.95), Inches(2.2), Inches(0.45), v, size=27, color=CYAN, font=MONO, bold=True)
    text(s, x, Inches(2.46), Inches(2.2), Inches(0.4), l, size=12, color=MUTED)
    if i:
        rect(s, x - Inches(0.22), Inches(2.00), Inches(0.008), Inches(0.80), fill=LINE)
text(s, M, Inches(3.15), Inches(5.6), Inches(0.32), "FOUR WAYS A REQUIREMENT IS VERIFIED", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
vm = [("Test", "the behaviour occurs, including the cases where it must fail"),
      ("Analysis", "the property holds by construction — no actuation path, no look-ahead, no "
       "credential in an artefact"),
      ("Demonstration", "against a recorded dataset, with no live hardware present"),
      ("Measurement", "on a holdout window or a bench rig, with the protocol reported")]
yy = Inches(3.58)
for k, v in vm:
    text(s, M, yy, Inches(1.6), Inches(0.4), k, size=13, color=INK, bold=True)
    text(s, M + Inches(1.70), yy, Inches(4.05), Inches(0.6), v, size=12, color=MUTED, line_spacing=1.26)
    yy += Inches(0.62)
panel(s, M + Inches(6.15), Inches(3.10), Inches(5.48), Inches(3.25), "Four analysis conclusions", [
    "Separation of duties: the software decides, the operator disposes (DC-01, FR-DEC-02)",
    "Every threshold is learned from training data only — no look-ahead (DC-04, FR-FEAT-02)",
    "Validation is temporal, never a shuffled split (DC-05, FR-MOD-02)",
    "Every artefact carries its provenance: version, window, features, metrics (DC-06, FR-FEAT-05)",
    "Every claim is reported against its null, and a result the inner validation contradicts is "
    "rejected (SA-ACC-02, SA-ACC-03)"], accent=TEAL, bsize=12, gap=8)
source(s, "Full specification and the complete traceability matrix: Software Requirements "
          "Specification v1.0, docs/SeniorProject/.", y=Inches(6.60))
footer(s, 9)

# ================================================================ 10 · USE CASES
s = slide()
eyebrow(s, "6 · Use cases")
headline(s, "Six use cases carry the system")
uc = [
    ["UC-01", "Read the station log and quality-check it",
     "Scheduler and on-board controller", "daily, on the data close", "FR-DAT-01…05"],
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
grid(s, M, Inches(1.95), CW, [0.09, 0.30, 0.21, 0.24, 0.16],
     ["ID", "Use case", "Actor", "Trigger and outcome", "Requirements"], uc,
     size=11.5, rowh=Inches(0.60), head_h=Inches(0.32))
rect(s, M, Inches(5.90), CW, Inches(0.90), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.36), Inches(6.10), CW - Inches(0.72), Inches(0.6),
     [[("UC-03 is the pivot of the system. ", {"color": INK, "bold": True}),
       ("Every other use case exists to produce the evidence an operator needs in order to make the "
        "one decision the software is not allowed to make for them.", {"color": MUTED})]],
     size=13.5, line_spacing=1.30)
source(s, "Use cases derived from the SRS; the requirement identifiers are the SRS identifiers.",
       y=Inches(6.78))
footer(s, 10)

# ================================================================ 11 · TRACEABILITY MATRIX
s = slide()
eyebrow(s, "6 · Traceability")
headline(s, "Every requirement traces to a source, a use case and a test")
tr = [
    ["FR-MOD-01", "a probability with its uncertainty",
     "E66, E20 — the measured onset model", "UC-02", "M"],
    ["FR-MOD-03", "the persistence baseline is computed and reported",
     "E4 — Saudi Gulf, 0.545 against 0.614", "UC-02", "M"],
    ["PR-05", "AUC at least 0.85 on a holdout",
     "E20 — measured 0.899 on 572 days", "UC-02", "M"],
    ["FR-DEC-02", "no automatic actuation path",
     "Feasibility §3.2 — operator in control", "UC-03, UC-04", "A, T"],
    ["FR-CTL-02", "the non-lysis stop rule",
     "H2 and risk R2 — toxin release", "UC-04", "T, M"],
    ["FR-OPS-02", "biofouling detected and alerted",
     "risk R5 — high likelihood", "UC-05", "T, D"],
    ["FR-DEC-04", "the append-only decision log",
     "Feasibility §6.2 — audit trail", "UC-06", "T, A"],
]
grid(s, M, Inches(1.95), CW, [0.13, 0.31, 0.30, 0.15, 0.11],
     ["Requirement", "What it demands", "Source: study, hypothesis or risk", "Use case", "Verified by"],
     tr, size=11.5, rowh=Inches(0.52), head_h=Inches(0.32))
rect(s, M, Inches(5.90), CW, Inches(0.90), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(0.36), Inches(6.10), CW - Inches(0.72), Inches(0.6),
     [[("This is a sample of seven rows. ", {"color": INK, "bold": True}),
       ("The full matrix covers all 90 requirements — each with its source, use case and "
        "verification method — in Section 4.1 of the SRS, which also records the nine groups that "
        "cannot close inside this window.", {"color": MUTED})]],
     size=13, line_spacing=1.30)
source(s, "Verification codes: T test, A analysis, D demonstration, M measurement.", y=Inches(6.78))
footer(s, 11)

# ================================================================ 12 · WHAT IS MEASURED
s = slide()
eyebrow(s, "Evidence")
headline(s, "The forecasting core reaches AUC 0.899 on a terminal holdout")
mw = Inches(2.20)
for i, (v, l, n, c) in enumerate([
        ("0.899", "AUC on the holdout", "MEASURED", CYAN),
        ("0.703", "PR-AUC", "MEASURED", CYAN),
        ("73.9%", "precision at 61.5% recall", "AT THE 9% THRESHOLD", TEAL),
        ("10 days", "median lead (range 2–30)", "MEASURED", TEAL)]):
    metric(s, M + i * (mw + Inches(0.16)), Inches(1.95), mw, v, l, n, color=c, h=Inches(1.50),
           vsize=25)
text(s, M, Inches(3.70), Inches(5.30), Inches(2.2),
     [[("10 of 10 major events, 2 of 2 medium events, 12 of 12 periods", {"color": INK, "bold": True}),
       (" captured on a 572-day holdout never inspected during development, with 78 positive days "
        "(13.6% of the window).", {"color": MUTED})],
      [("The strongest signals are not physical. ", {"color": INK, "bold": True}),
       ("Permutation importance on the frozen holdout puts the plant's own memory statistics first, "
        "while every external physical feature contributes approximately zero.", {"color": MUTED})],
      [("And the null is reported. ", {"color": INK, "bold": True}),
       ("On satellite-only data the same pipeline scored 0.545 against a 0.614 persistence baseline.",
        {"color": MUTED})]],
     size=13.5, line_spacing=1.30, space_after=9)
s.shapes.add_picture(str(FIG / "deck_feature_importance.png"), M + Inches(5.70), Inches(3.55),
                     width=Inches(5.93))
caption(s, M + Inches(5.70), Inches(6.48), Inches(5.93),
        "Permutation importance, Tampa frozen holdout — the plant's own record leads.")
source(s, "Measured on public data at one site — not a Gulf intake.", y=Inches(6.48), x=M,
       w=Inches(5.30))
footer(s, 12)

# ================================================================ 13 · WHAT COULD KILL IT
s = slide()
eyebrow(s, "Limits")
headline(s, "The treatment tier is unproven; the forecast is not yet local")
risks = [("R1", "Ultrasound is ineffective at marine flow or for local species", "Medium / High",
          "Early bench trials with simulated flow; retune per species; fall back to early warning",
          RED),
         ("R2", "Cell lysis or toxin release in some species", "Low / High",
          "Leakage checks in every trial, with a stop rule fixed in advance", AMBER),
         ("R3", "The fusion model does not beat satellite-only", "Medium / Medium",
          "Early back-testing against a simple, transparent baseline", AMBER)]
yy = Inches(1.95)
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
text(s, M + Inches(7.85), Inches(1.95), Inches(4.58), Inches(0.32),
     "AND TWO THINGS WE CANNOT YET FIX", size=10.5, color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(7.85), Inches(2.40), Inches(4.58), Inches(2.7),
     [[("The forecast is measured on public data at one site, ", {"color": INK, "bold": True}),
       ("on a different coastline, with different species and seasonality. It sets a floor for the "
        "target site; it does not forecast what the target site will do.", {"color": MUTED})],
      [("Permitting and underwater noise limits are unresolved, ", {"color": INK, "bold": True}),
       ("and no deployment is possible until a marine permit route and a noise assessment exist. "
        "Both are scoped before any pilot conversation.", {"color": MUTED})]],
     size=13, line_spacing=1.30, space_after=12)
rect(s, M + Inches(7.85), Inches(5.15), Inches(4.58), Inches(1.05), fill=SURFACE, line=LINE,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
text(s, M + Inches(8.15), Inches(5.37), Inches(3.98), Inches(0.7),
     "Readiness level is stated openly in every material: the system as a marine-intake product is "
     "at TRL 3–4.", size=13, color=INK, bold=True, line_spacing=1.30)
source(s, "Risk register R1–R10 and readiness assessment: Feasibility Study §10, §11.3.",
       y=Inches(6.45))
footer(s, 13)

# ================================================================ 14 · TEAM AND NEXT STEPS
s = slide()
eyebrow(s, "Team and next steps")
headline(s, "Three modules, one decision per step")
mods = [("Module 1", "Data and bloom-risk model", "Ahmad Balubaid",
         "Sentinel-3 and CMEMS ingestion, the fusion model, validation and back-testing", CYAN),
        ("Module 2", "Buoy hardware and ultrasound", "Mohammed Fouad",
         "Sensors, power budget, hull and solar, the transducer rig and duty cycling", AMBER),
        ("Module 3", "Dashboard, business case and market", "Faisal Alkhalili",
         "Operator interface, alert rules, database schema, cost model and pilot proposal", TEAL)]
for i, (k, t, who, what, c) in enumerate(mods):
    x = M + i * Inches(3.92)
    rect(s, x, Inches(1.95), Inches(3.72), Inches(1.95), fill=SURFACE, line=LINE,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    text(s, x + Inches(0.28), Inches(2.15), Inches(3.2), Inches(0.3), k.upper(), size=10, color=c,
         font=MONO, bold=True, spacing=1.5)
    text(s, x + Inches(0.28), Inches(2.49), Inches(3.2), Inches(0.4), t, size=14, color=INK,
         bold=True, line_spacing=1.14)
    text(s, x + Inches(0.28), Inches(2.97), Inches(3.2), Inches(0.3), who, size=12.5, color=c)
    text(s, x + Inches(0.28), Inches(3.33), Inches(3.2), Inches(0.5), what, size=11.5, color=MUTED,
         line_spacing=1.26)
text(s, M, Inches(4.25), Inches(6.4), Inches(0.32), "THE NEXT FOUR STEPS", size=10.5, color=CYAN,
     font=MONO, bold=True, spacing=1.5)
steps = ["Signed access to 12–24 months of intake logs, then re-run the same protocol on them.",
         "Measure the transducer's power draw, and close the energy balance on it.",
         "Retune the ultrasound for marine cultures, and fix the non-lysis limit in advance.",
         "Make the operator interface a deployable service, with no treatment tier attached."]
yy = Inches(4.65)
for i, st in enumerate(steps):
    text(s, M, yy, Inches(0.4), Inches(0.3), f"{i+1}", size=12, color=CYAN, font=MONO, bold=True)
    text(s, M + Inches(0.45), yy, Inches(6.0), Inches(0.55), st, size=12.5, color=MUTED,
         line_spacing=1.28)
    yy += Inches(0.58)
rect(s, M + Inches(7.05), Inches(4.25), Inches(4.58), Inches(1.85), fill=SURFACE, line=CYAN,
     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
text(s, M + Inches(7.35), Inches(4.55), Inches(3.9), Inches(0.3), "WHAT TO REMEMBER", size=10.5,
     color=CYAN, font=MONO, bold=True, spacing=1.5)
text(s, M + Inches(7.35), Inches(4.95), Inches(3.9), Inches(1.0),
     "The forecast exists. The decision is the product — and no machine makes it alone.",
     size=17, color=INK, bold=True, line_spacing=1.24)
footer(s, 14)

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print("wrote", OUT, "| slides:", len(prs.slides._sldIdLst))
