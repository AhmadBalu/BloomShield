#!/usr/bin/env python3
"""BloomShield pitch deck: designed HTML slides -> PNG -> .pptx

Why: python-pptx's default template renders plain white bullet walls.
Rendering designed HTML through headless chromium and placing full-bleed
images gives real typography, colour and layout control.
"""
import subprocess, os, glob, sys
from pptx import Presentation
from pptx.util import Inches, Emu

CHROME = "/root/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome"
W, H = 1920, 1080
OUT = "/root/.hermes/cache/scratch/deck_build"
DECK = "/root/bloomshield Latest/docs/pitch/BloomShield_Pitch.pptx"

# ---------- design system ----------
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(W)spx;height:%(H)spx;overflow:hidden}
.slide{width:%(W)spx;height:%(H)spx;position:relative;overflow:hidden;
  font-family:'DejaVu Sans',sans-serif;color:#eaf6ff;
  background:radial-gradient(1200px 800px at 78%% 8%%, #103a55 0%%, #071a2b 45%%, #040f1a 100%%)}
.glow{position:absolute;width:900px;height:900px;border-radius:50%%;filter:blur(90px);opacity:.5}
.g1{background:#0e5f86;top:-420px;right:-260px}
.g2{background:#0a3d5c;bottom:-500px;left:-300px;opacity:.45}
.wrap{position:absolute;inset:0;padding:96px 120px;display:flex;flex-direction:column;z-index:2}

.kicker{font-size:24px;letter-spacing:5px;text-transform:uppercase;color:#5fd4ff;
  font-weight:700;margin-bottom:22px}
h1{font-size:88px;line-height:1.04;font-weight:700;letter-spacing:-2.5px;margin:0}
h1.sm{font-size:64px}
h1.xs{font-size:52px}
.rule{width:132px;height:7px;background:linear-gradient(90deg,#5fd4ff,#1b7fb0);
  border-radius:4px;margin:34px 0 40px}
.lead{font-size:32px;color:#9fc4dc;line-height:1.5;max-width:1400px}

ul.b{list-style:none;display:flex;flex-direction:column;gap:26px;margin-top:8px}
ul.b li{font-size:33px;line-height:1.36;padding-left:44px;position:relative;color:#dcecf8}
ul.b li:before{content:"";position:absolute;left:0;top:16px;width:16px;height:16px;
  border-radius:50%%;background:#5fd4ff}
ul.b li.hi{color:#5fd4ff;font-weight:700}
ul.b li.hi:before{background:#5fd4ff;box-shadow:0 0 20px #5fd4ff}
ul.b li.warn{color:#fbbf24}
ul.b li.warn:before{background:#fbbf24}
ul.b li.bad{color:#ff8080;font-weight:700}
ul.b li.bad:before{background:#ff8080}
ul.b li.dim{color:#8fb0c6;font-size:28px}
ul.b li.dim:before{width:12px;height:12px;top:18px;background:#5b7f96}
.src{position:absolute;bottom:118px;left:120px;font-size:20px;color:#6f92a8;font-style:italic}

/* stat cards */
.stats{display:flex;gap:34px;margin-top:26px}
.stat{flex:1;background:rgba(95,212,255,.07);border:1px solid rgba(95,212,255,.28);
  border-radius:22px;padding:40px 36px}
.stat .n{font-size:82px;font-weight:700;color:#5fd4ff;line-height:1;letter-spacing:-2px}
.stat .n.warn{color:#fbbf24}
.stat .n.bad{color:#ff8080}
.stat .l{font-size:24px;color:#a9c8dc;margin-top:18px;line-height:1.35}

/* method rows */
.mrow{display:flex;gap:22px;margin-top:20px}
.mcard{flex:1;border-radius:18px;padding:28px 26px;border:1px solid rgba(255,255,255,.14);
  background:rgba(255,255,255,.045)}
.mcard .t{font-size:25px;font-weight:700;color:#5fd4ff;margin-bottom:12px}
.mcard .d{font-size:21px;color:#a9c8dc;line-height:1.4}
.mcard.ok{border-color:rgba(95,212,255,.45);background:rgba(95,212,255,.09)}
.mcard.no{border-color:rgba(255,128,128,.4);background:rgba(255,128,128,.08)}
.mcard.no .t{color:#ff8080}
.mcard.mid{border-color:rgba(251,191,36,.4);background:rgba(251,191,36,.07)}
.mcard.mid .t{color:#fbbf24}

/* two column */
.two{display:flex;gap:56px;margin-top:14px;flex:1}
.col{flex:1}
.col h3{font-size:30px;color:#5fd4ff;margin-bottom:24px;font-weight:700}
.col.good h3{color:#7ee0a0}
.col.bad h3{color:#ff8080}

.footer{position:absolute;bottom:42px;left:120px;right:120px;display:flex;
  justify-content:space-between;font-size:20px;color:#5b7f96;letter-spacing:1px}
.pg{display:none}

/* title slide */
.title-wrap{position:absolute;inset:0;display:flex;flex-direction:column;
  justify-content:center;padding:0 140px;z-index:2}
.wordmark{font-size:132px;font-weight:700;letter-spacing:-4px;line-height:1;
  background:linear-gradient(92deg,#ffffff 30%%,#5fd4ff 100%%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent}
.tag{font-size:38px;color:#9fc4dc;margin-top:34px;line-height:1.45;max-width:1250px}
.tag b{color:#5fd4ff;font-weight:700}
.bar{width:220px;height:8px;border-radius:4px;margin:44px 0;
  background:linear-gradient(90deg,#5fd4ff,#1b7fb0)}
.small{font-size:23px;color:#6f92a8;letter-spacing:2px;margin-top:52px}
"""

def page(body, num=None, total=13, footer_left="BloomShield", footer_right="MiyahThon 2026"):
    f = ""
    if num:
        f = (f'<div class="footer"><span>{footer_left} · {footer_right}</span>'
             f'<span>{num} / {total}</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{CSS % {'W': W, 'H': H}}
</style></head><body><div class="slide">
<div class="glow g1"></div><div class="glow g2"></div>
{body}{f}
</div></body></html>"""

def w(title, kicker, bullets, num, src=None):
    """standard content slide"""
    bl = "".join(f'<li class="{c}">{t}</li>' for t, c in bullets)
    s = f'<div class="src">{src}</div>' if src else ""
    return page(f"""<div class="wrap">
      <div class="kicker">{kicker}</div>
      <h1 class="{'xs' if len(title) > 34 else 'sm'}">{title}</h1>
      <div class="rule"></div>
      <ul class="b">{bl}</ul>
      {s}
    </div>""", num)

slides = []

# 1 TITLE
slides.append(page("""<div class="title-wrap">
  <div class="wordmark">BloomShield</div>
  <div class="bar"></div>
  <div class="tag">The bloom-cost control layer for SWRO intakes.<br>
  Forecasts say a bloom is coming. <b>We say which response, for this species.</b></div>
  <div class="small">MIYAHTHON 2026 &nbsp;·&nbsp; EFFAT UNIVERSITY, JEDDAH</div>
</div>""", None, 13))

# 2 THE SHOCK
slides.append(w("Five of six plants went down", "September 2026", [
    ("A microalgae carpet <b>100 km × 7 km</b> reached the Israeli coast", ""),
    ("Five of six coastal desalination plants were taken offline", "hi"),
    ("Those six plants supply <b>more than 60%</b> of the country's drinking water", ""),
    ("Weeks later, three were still at reduced capacity", ""),
], 2, "Source: CNN / BBC, September 2026"))

# 3 WHAT IT COST
slides.append(page(f"""<div class="wrap">
  <div class="kicker">What it actually cost</div>
  <h1 class="sm">It was not the membranes</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n">$15M</div><div class="l">spent on replacement
      membranes as insurance</div></div>
    <div class="stat"><div class="n warn">0</div><div class="l">deterioration observed —
      the stockpile was never needed</div></div>
    <div class="stat"><div class="n bad">?</div><div class="l">efficacy of the emergency
      copper algicide spray — never published</div></div>
  </div>
  <ul class="b" style="margin-top:46px">
    <li class="hi">The real loss was uptime, chemicals and pretreatment overload</li>
  </ul>
  <div class="src">Source: Calcalist, October 2026</div>
</div>""", 3))

# 4 REGIONAL
slides.append(page(f"""<div class="wrap">
  <div class="kicker">It happens here too</div>
  <h1 class="sm">The Gulf has lived this before</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n">2008–09</div><div class="l">Cochlodinium polykrikoides —
      weeks to months of shutdowns, &gt;650 t fish deaths</div></div>
    <div class="stat"><div class="n bad">−28%</div><div class="l">of daily production lost at
      Shuqaiq, Red Sea, Aug 2021 — RO suspended</div></div>
    <div class="stat"><div class="n">−30%</div><div class="l">pumping to the Asir and Jazan
      regions</div></div>
  </div>
  <ul class="b" style="margin-top:44px">
    <li class="hi">Cause: pretreatment clogging and unacceptable feedwater quality — not dead membranes</li>
  </ul>
  <div class="src">Sources: Richlen et al. 2010; Desal. Water Treat. 252 (2022)</div>
</div>""", 4))

# 5 MECHANISM
slides.append(page(f"""<div class="wrap">
  <div class="kicker">Why it happens</div>
  <h1 class="sm">It is not the cells — it is what they leak</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n">~90%</div><div class="l">of chlorophyll and SDI removed by
      conventional pretreatment at Adom</div></div>
    <div class="stat"><div class="n bad">~30%</div><div class="l">of TEP removed — the
      polysaccharide that actually fouls RO</div></div>
  </div>
  <ul class="b" style="margin-top:44px">
    <li class="hi">TEP — transparent exopolymer particles — is a primary RO biofoulant</li>
    <li class="bad">Lysing cells RELEASES more TEP — so "kill the bloom" can make it worse</li>
  </ul>
  <div class="src">Sources: Meng et al. 2020; Adom full-scale study (300,000 m³/d)</div>
</div>""", 5))

# 6 WHAT SAUDI HAS (credibility)
slides.append(page(f"""<div class="wrap">
  <div class="kicker">What Saudi Arabia already has</div>
  <h1 class="sm">Prediction is already solved here</h1>
  <div class="rule"></div>
  <ul class="b">
    <li class="hi"><b>35 smart monitoring buoys</b> across ~3,400 km of Red Sea and Arabian Gulf coast</li>
    <li>A full stack: satellite detection → drone verification → smart buoys → mobile labs</li>
    <li class="hi"><b>SWCC, ACWA Power and TAQA</b> already run AI intake models forecasting blooms 24–72 h ahead</li>
    <li>And the hardware: DAF designed for red tides; UF in-line coagulation proven as bloom mode</li>
  </ul>
  <ul class="b" style="margin-top:40px">
    <li class="warn">So we do not pitch prediction. And we do not pitch treatment hardware.</li>
  </ul>
  <div class="src">Sources: Arab News / NCEC (2026); industry analysis (2026)</div>
</div>""", 6))

# 7 THE REAL GAP
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The real gap</div>
  <h1 class="sm">Nobody picks the method by species</h1>
  <div class="rule"></div>
  <ul class="b">
    <li>Every incumbent either <b>forecasts</b>, or runs <b>one fixed treatment train</b></li>
    <li class="dim">But the methods are not interchangeable:</li>
  </ul>
  <div class="mrow">
    <div class="mcard mid"><div class="t">DAF</div><div class="d">Captures buoyant cells and
      particulate TEP — misses the dissolved fraction</div></div>
    <div class="mcard mid"><div class="t">Depth draw</div><div class="d">Void in well-mixed
      water — no clean layer to select</div></div>
    <div class="mcard mid"><div class="t">UF in-line</div><div class="d">Catches the dissolved
      TEP residual — needs in-line coagulation</div></div>
  </div>
  <ul class="b" style="margin-top:38px">
    <li class="hi">A Cochlodinium bloom and a diatom bloom are NOT the same problem at the same chlorophyll reading</li>
  </ul>
</div>""", 7))

# 8 THE PRODUCT
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The product</div>
  <h1 class="sm">Species-aware method selection</h1>
  <div class="rule"></div>
  <ul class="b">
    <li><b>1.</b> Identify what is blooming — from the signal you already have</li>
    <li><b>2.</b> Select the method for that species and price every option</li>
    <li><b>3.</b> Return an <b>FCI</b> — a Fouling-Cost Impact number in riyals, with an error band</li>
    <li><b>4.</b> Log an auditable record: what happened, what it cost, what was recommended</li>
  </ul>
  <div class="mrow" style="margin-top:38px">
    <div class="mcard ok"><div class="t">depth draw</div></div>
    <div class="mcard ok"><div class="t">coag + DAF</div></div>
    <div class="mcard ok"><div class="t">UF in-line</div></div>
    <div class="mcard no"><div class="t">oxidant — flagged against</div></div>
  </div>
</div>""", 8))

# 9 COST AND RISK
slides.append(page(f"""<div class="wrap">
  <div class="kicker">Two things improve at once</div>
  <h1 class="sm">Cost AND risk</h1>
  <div class="rule"></div>
  <div class="two">
    <div class="col good">
      <h3>COST — stop paying for the wrong lever</h3>
      <ul class="b">
        <li>A diatom bloom and a buoyant dinoflagellate bloom do not take the same sequence</li>
        <li>Matching method to taxon stops the waste</li>
      </ul>
    </div>
    <div class="col bad">
      <h3>RISK — don't pop the algae</h3>
      <ul class="b">
        <li>Lysis releases the organic matter that fouls your membrane</li>
        <li class="bad">Oxidants rupture cells — highest lysis risk</li>
      </ul>
    </div>
  </div>
  <ul class="b" style="margin-top:30px">
    <li class="hi">Depth-selective intake never touches the cell at all</li>
    <li class="hi">Gentle coagulation + DAF is low-shear — cells come out intact</li>
  </ul>
</div>""", 9))

# 10 THE METHOD SET
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The method set</div>
  <h1 class="xs">Your own levers — we add no hardware</h1>
  <div class="rule"></div>
  <ul class="b">
    <li class="hi">Every <b>operational</b> method the selector chooses among <b>already exists in the plant</b></li>
    <li class="dim">Depth-selective intake · coagulation + DAF · UF in-line · controlled throttle</li>
    <li>We do not propose physical treatment devices — acoustophoresis is a documented dead end</li>
    <li class="warn">That is why this is software, not a hardware sale</li>
  </ul>
  <div class="mrow" style="margin-top:40px">
    <div class="mcard ok"><div class="t">depth draw</div><div class="d">no chemical, no lysis</div></div>
    <div class="mcard ok"><div class="t">coag + DAF</div><div class="d">buoyant cells, particulate TEP</div></div>
    <div class="mcard ok"><div class="t">UF in-line</div><div class="d">dissolved TEP residual</div></div>
    <div class="mcard mid"><div class="t">throttle</div><div class="d">last resort — direct production loss</div></div>
    <div class="mcard no"><div class="t">oxidant</div><div class="d">flagged against — lysis adds foulant</div></div>
  </div>
  <div class="mrow" style="margin-top:22px">
    <div class="mcard ok" style="flex:1"><div class="t">+ structural horizon: subsurface intake (wells / seabed galleries)</div><div class="d">Missimer et al. 2013 (KAUST): SDI −75–90%, nearly all algae, biopolymers &amp; polysaccharides that foul membranes virtually eliminated, opex −5–30% — filtered, not lysed. A capital project, so we price it as a retrofit case, not a lever.</div></div>
  </div>
</div>""", 10))

# 11 PROVE OR KILL
slides.append(w("How we prove it — or kill it", "Validation", [
    ("Pre-registered tests on one plant's own records", "hi"),
    ("We beat the naive baseline, or we report the null", ""),
    ("Kill criteria are written down <b>before</b> we see any data", ""),
    ("K2: if the records show no bloom cost, we report the null and stop selling avoided cost", "dim"),
    ("What is NOT proven: that our selector improves outcomes", "warn"),
], 11))

# 12 BUSINESS
slides.append(page(f"""<div class="wrap">
  <div class="kicker">Business</div>
  <h1 class="sm">A small, honest, fundable niche</h1>
  <div class="rule"></div>
  <div class="mrow">
    <div class="mcard ok"><div class="t">P0 · Retrospective</div>
      <div class="d">SAR 60–120k per plant<br>What did your last bloom actually cost?
      Under NDA, free first.</div></div>
    <div class="mcard ok"><div class="t">P1 · Copilot</div>
      <div class="d">SAR 15–35k per plant / month<br>Live method selection and FCI</div></div>
    <div class="mcard mid"><div class="t">P2 · Control integration</div>
      <div class="d">Share-of-savings alternative</div></div>
  </div>
  <ul class="b" style="margin-top:40px">
    <li class="warn">Ceiling, stated honestly: a handful of Gulf plants — a single-digit-$M ARR business</li>
  </ul>
</div>""", 12))

# 13 THE ASK
slides.append(page("""<div class="title-wrap">
  <div class="kicker">The ask</div>
  <div class="wordmark" style="font-size:104px">One plant.<br>One dataset.</div>
  <div class="bar"></div>
  <div class="tag">12–24 months of production, dosing, CIP and turbidity records — under NDA.<br>
  We return a retrospective on what your last bloom actually cost — <b>free</b>.</div>
  <div class="small">MONEY ASKED AT THIS STAGE: PRIZE / GRANT FUNDING FOR ~$150–600 OF COMPUTE. NOT A PRODUCT SALE.</div>
</div>""", 13, 13))

# ---------- render ----------
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(f"{OUT}/*.png"):
    os.remove(f)
for i, html in enumerate(slides, 1):
    hp = f"{OUT}/slide{i:02d}.html"
    open(hp, "w").write(html)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-sandbox",
                    "--hide-scrollbars", f"--screenshot={OUT}/slide{i:02d}.png",
                    f"--window-size={W},{H}", f"file://{hp}"],
                   capture_output=True, timeout=120)
print(f"rendered {len(glob.glob(f'{OUT}/*.png'))} slides")

# ---------- build pptx ----------
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]
pngs = sorted(glob.glob(f"{OUT}/*.png"))
for p in pngs:
    s = prs.slides.add_slide(blank)
    s.shapes.add_picture(p, 0, 0, width=prs.slide_width, height=prs.slide_height)
prs.save(DECK)
print(f"saved {DECK} with {len(pngs)} slides")
