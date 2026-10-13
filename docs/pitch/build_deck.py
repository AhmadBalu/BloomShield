#!/usr/bin/env python3
"""BloomShield pitch deck: designed HTML slides -> PNG -> .pptx

Why: python-pptx's default template renders plain white bullet walls.
Rendering designed HTML through headless chromium and placing full-bleed
images gives real typography, colour and layout control.

Doc-set revision: v4.8.1 (Oct 13, 2026) — 17 slides. Slide 15 names the fisher app prototype as the primary channel and adds the regional-database + broadcast step.
  the fisher angle on the detection layer: a fishing crew photographs discoloured water at sea
  and reports it to the plant — Telegram bot primary, WhatsApp Business, SMS/MMS fallback,
  offline capture queue uploaded on return, VHF relayed by a shore station. Position and time
  are coarse BY DESIGN (a privacy decision, stated as one). Reports are stamped UNVALIDATED and
  pass a corroboration gate: a lone uncorroborated photo can only bias a cheap reversible
  action — never a throttle or shutdown. Verification ladder: T0 raw photo → T1 second
  independent vessel → T2 matched satellite/buoy observation → T3 plant-sample confirmation.
  The honest split: fishers are validated at where and when, not at what (Puerto Rico
  ciguatera-LEK study, 35-fold more toxin-producing dinoflagellate cells in named hotspots;
  Blake et al., Marine Policy 2022; Chile 2016) — but no study validates taxon ID from a
  fisher's field photograph, and citizen-science programmes report duckweed routinely mistaken
  for cyanobacteria. The channel is not novel: EPA bloomWatch, UKCEH Bloomin' Algae,
  CyanoTRACKER, Mote Marine's CSIC app, PICES-MAFF FishGIS (Indonesia) — all
  freshwater-cyanobacteria or red-tide public-health reporting with human expert verification,
  none feeds a desalination intake's pretreatment decision. Integration is a domain transfer,
  grade D. Status: design proposal, NOT built; no fishers enrolled; no app published; no
  accuracy figure of ours; a photo call is not a laboratory confirmation and does not replace
  the plant's toxin monitoring.

v4.7 (Oct 13, 2026) — 16 slides. Adds the photo-based bloom identification
  slide (14), the detection layer: a phone photo plus an image classifier returns a taxon call
  (bloom vs none; among blooms a buoyant dinoflagellate, diatom or cyanobacteria) that feeds the
  species-aware response selection and supplies labelled events to the risk layer. Status:
  design proposal, NOT built; we hold no accuracy figure of our own; our integration reasoning
  is grade D. Prior art graded in ../research/IMAGE_DETECTION_PRIOR_ART.md.
Doc-set revision: v4.5 (de-foreignisation) — the opening shock is now Saudi Arabia's own event
  (Shuqaiq, Red Sea, Aug 2021) supported by the 2008-09 Arabian Gulf; the full-scale TEP study is
  cited generically. Doc-set revision: v4.4 (Oct 12 2026) — that build was the v4.3 15-slide build; v4.4 changed documentation alignment only (v4.7 now supersedes it at 16 slides).

v4.3 (Oct 12 2026) — 15 slides (superseded by v4.7, which is 16 slides). Adds the two new strongest arguments:
  * THE DAF-BYPASS DECISION (slide 9) — SWCC's Ras Al Khair (Enflo-DAF +
    dual media) and Al-Zawrah (DAF on a bypass line, out of service during
    normal operation) already own the hardware; a human decides when to
    engage it, by judgement, today. That decision is the product. The slide
    states the falsifier.
  * MARKET REALITY (slide 8) — SWA's 2025 AI report, KAUST pilots, the
    2026 EO/ML paper that occupies the regional forecast layer, and the
    35 NCEC buoys (environmental monitoring, not plant operations).
The measured-window slide (2) is retained: it is the strongest measured fact.
No slide or sentence carries the withdrawn "Cost AND risk" fouling-control
claim, and every p* mention carries the R >= 9 condition.
"""
import subprocess, os, glob, sys
from pptx import Presentation
from pptx.util import Inches, Emu

CHROME = "/root/.cache/ms-playwright/chromium-1223/chrome-linux64/chrome"
W, H = 1920, 1080
OUT = "/root/.hermes/cache/scratch/deck_build"
DECK = "/root/bloomshield Latest/docs/pitch/BloomShield_Pitch.pptx"
TOTAL = 17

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
ul.small-ul{gap:18px}
ul.small-ul li{font-size:27px;line-height:1.34;padding-left:38px}
ul.small-ul li:before{top:12px;width:13px;height:13px}
ul.small-ul li.dim{font-size:24px}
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

/* month bars — the measured bloom window */
.months{display:flex;align-items:flex-end;gap:18px;margin-top:34px;height:320px}
.mcell{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end}
.mbar{width:100%%;border-radius:6px 6px 0 0;background:#5fd4ff;opacity:.72}
.mcell.mp .mbar{background:#fbbf24;opacity:1}
.mcell.mz .mbar{background:#33454f;opacity:1}
.mlab{font-size:19px;color:#8fb0c6;margin-top:12px}
.mval{font-size:22px;color:#eaf6ff;font-weight:700;margin-top:4px}
.mcell.mp .mlab,.mcell.mp .mval{color:#fbbf24}
.mcell.mz .mval{color:#5b7f96}

/* decision rule strip */
.rulebox{margin-top:34px;border:1px solid rgba(95,212,255,.35);border-radius:20px;
  padding:34px 38px;background:rgba(95,212,255,.07)}
.rulebox .eq{font-family:'DejaVu Sans Mono',monospace;font-size:34px;color:#5fd4ff}
.rulebox .cond{margin-top:20px;font-size:25px;color:#fbbf24;line-height:1.45}
.rulebox .ex{margin-top:16px;font-size:22px;color:#a9c8dc;line-height:1.45}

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

def page(body, num=None, total=TOTAL, footer_left="BloomShield", footer_right="MiyahThon 2026"):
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

# ---------- measured data (the team's own record) ----------
# Copernicus CMEMS L3 multi-4km daily, Fujairah box (56.8-57.6E, 24.8-25.6N),
# 1998-01-01 -> 2026-10-03, 6,714 valid days. Reproduce:
#   python3 data/scripts/bloom_event_stats.py
BLOOM_MONTHS = [("Jan", 17), ("Feb", 95), ("Mar", 56), ("Apr", 9),
                ("May", 0), ("Jun", 0), ("Jul", 0), ("Aug", 0),
                ("Sep", 0), ("Oct", 0), ("Nov", 10), ("Dec", 4)]
MAX_MONTH = max(v for _, v in BLOOM_MONTHS)

def months_html():
    cells = []
    for name, v in BLOOM_MONTHS:
        h = max(8, int(v / MAX_MONTH * 210)) if v else 8
        cls = "mz" if v == 0 else ("mp" if v >= 50 else "mo")
        cells.append(
            f'<div class="mcell {cls}"><div class="mbar" style="height:{h}px"></div>'
            f'<div class="mlab">{name}</div><div class="mval">{v}</div></div>'
        )
    return "".join(cells)

slides = []

# 1 TITLE
slides.append(page("""<div class="title-wrap">
  <div class="wordmark">BloomShield</div>
  <div class="bar"></div>
  <div class="tag">A forecast-aware adaptive pretreatment controller.<br>
  You already know the bloom is coming. <b>We decide what to do about it — and when.</b></div>
  <div class="small">MIYAHTHON 2026 &nbsp;·&nbsp; EFFAT UNIVERSITY, JEDDAH</div>
</div>""", None))

# 2 MEASURED WINDOW — the strongest fact in the project
slides.append(page(f"""<div class="wrap">
  <div class="kicker">Measured, not assumed</div>
  <h1 class="sm">This site's bloom window is known</h1>
  <div class="rule"></div>
  <div class="months">{months_html()}</div>
  <ul class="b" style="margin-top:34px">
    <li class="hi">Above 5 µg/L, every bloom day in 28.8 years falls in Nov–Apr. May–October records zero <b>at that threshold</b>.</li>
    <li>Bloom days above 5 µg/L are <b>2.84%</b> of the record — about <b>3.1 events a year</b>.</li>
    <li>Events are short: median <b>1 day</b>, longest 13. The decision window is days.</li>
    <li class="warn">Stated as threshold-dependent, not absolute: a weak Jun–Oct signal appears at ≤1 µg/L, and published work on this sea reports a second, summer bloom. We do not claim the summer bloom is absent.</li>
  </ul>
  <div class="src">Our analysis of Copernicus CMEMS L3 multi-4 km daily chlorophyll-a, Fujairah box, 1998–2026 (6,714 valid days). Bloom days per month at CHL &gt; 5 µg/L. Reproduction script in the repo.</div>
</div>""", 2))

# 3 THE SHOCK
slides.append(w("A bloom shut Shuqaiq's RO system down", "August 2021 — Saudi Red Sea coast", [
    ("A bloom hit the <b>Shuqaiq</b> intake: fish kills, discoloured, odorous water", ""),
    ("The <b>entire Shuqaiq RO production system</b> was suspended", "hi"),
    ("<b>~28%</b> of total daily production lost; pumping to <b>Asir and Jazan</b> cut <b>30%</b>", "hi"),
    ("Recorded cause: <b>pretreatment clogging</b> and unacceptable feedwater quality (high SDI)", ""),
], 3, "Source: Desalination &amp; Water Treatment 252 (2022) — peer-reviewed"))

# 4 WHAT IT COST — and the correction we made to our own story
slides.append(page(f"""<div class="wrap">
  <div class="kicker">What it actually cost — and a correction</div>
  <h1 class="sm">It was not the membranes</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n bad">−28%</div><div class="l">of total daily production lost at
      Shuqaiq — the RO system was suspended</div></div>
    <div class="stat"><div class="n warn">−30%</div><div class="l">of water pumped to the Asir and
      Jazan regions</div></div>
    <div class="stat"><div class="n">0</div><div class="l">documented cases of failed membranes
      as the recorded cause</div></div>
  </div>
  <ul class="b" style="margin-top:40px">
    <li class="hi">The recorded cause was pretreatment clogging and feedwater quality — not destroyed membranes</li>
    <li class="warn">We corrected our own earlier version of this story — which had
      pitched membrane destruction as the flagship cost</li>
  </ul>
  <div class="src">Sources: Desal. Water Treat. 252 (2022); 2008–09 Arabian Gulf (Richlen et al. 2010)</div>
</div>""", 4))

# 5 REGIONAL
slides.append(page(f"""<div class="wrap">
  <div class="kicker">This is a Gulf problem, not an imported one</div>
  <h1 class="sm">The Gulf has lived this before</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n">2008–09</div><div class="l">Cochlodinium polykrikoides — desalination
      plants shut for weeks to months</div></div>
    <div class="stat"><div class="n bad">&gt;650 t</div><div class="l">of fish killed across the
      Arabian Gulf</div></div>
    <div class="stat"><div class="n">TEP</div><div class="l">and pretreatment clogging — the attributed
      cause, not membrane death</div></div>
  </div>
  <ul class="b" style="margin-top:40px">
    <li class="hi">The region responded by adopting DAF and ultrafiltration — a bloom is a design condition here</li>
    <li>The authors call for monitoring <b>and technology to prevent desalination plant closures</b></li>
  </ul>
  <div class="src">Sources: Richlen et al. 2010, Harmful Algae; Li et al. 2016, Desalination 383 (KAUST); Desalination 2022 HAB-fouling review</div>
</div>""", 5))

# 6 MECHANISM
slides.append(page(f"""<div class="wrap">
  <div class="kicker">Why it happens</div>
  <h1 class="sm">It is not the cells — it is what they leak</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n">~90%</div><div class="l">of chlorophyll and SDI removed by
      conventional pretreatment at a full-scale 300,000 m³/d plant</div></div>
    <div class="stat"><div class="n bad">~30%</div><div class="l">of TEP removed — the
      polysaccharide that actually fouls RO</div></div>
  </div>
  <ul class="b" style="margin-top:40px">
    <li class="hi">TEP — transparent exopolymer particles — is a primary RO biofoulant</li>
    <li class="bad">Lysing cells RELEASES more of it — so "kill the bloom" can make things worse</li>
  </ul>
  <div class="src">Sources: Meng et al. 2020 (Water Research 181:115930); full-scale 300,000 m³/d SWRO study (peer-reviewed)</div>
</div>""", 6))

# 7 THE TOXIN STRENGTH — new; this was the hole the review found
slides.append(page(f"""<div class="wrap">
  <div class="kicker">And it protects the toxin barrier</div>
  <h1 class="sm">No-lysis is a health argument too</h1>
  <div class="rule"></div>
  <ul class="b">
    <li>Chlorine lyses cells and releases AOM <b>and intracellular toxins</b></li>
    <li class="hi">"Retaining toxins inside the algal cells will improve their removal in
      SWRO pretreatment processes"</li>
    <li>"This allows <b>intracellular toxin removal upstream of the RO step</b> and thus less
      dependence on this process as a sole toxin removal mechanism"</li>
  </ul>
  <ul class="b" style="margin-top:36px">
    <li class="warn">The limit, stated with equal force: oxidants DO degrade some toxins.
      No-lysis is the better default — <b>not</b> a toxin-control strategy, and never a
      substitute for the plant's toxin barrier.</li>
  </ul>
  <div class="src">Source: IOC/UNESCO–IDA Guide No. 78 (2017) — Ch. 6 §6.2 p.200, §6.6 p.199; Ch. 8 §8.3 p.228</div>
</div>""", 7))

# 8 MARKET REALITY — what already exists here, conceded plainly
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The market is real — and crowded</div>
  <h1 class="sm">Prediction and AI are already arriving here</h1>
  <div class="rule"></div>
  <ul class="b small-ul">
    <li><b>SWA</b> published a 2025 report, "AI Applications in The Desalination Industry" —
      the operator is already looking at AI</li>
    <li><b>KAUST is piloting AI in desalination.</b> Najat Amin: most implementations
      "sit somewhere between well-validated laboratory models and site-specific pilot
      projects, rather than routine deployment"</li>
    <li class="dim">Ghaffour names the obstacles: retrofit cost and complexity, legacy
      equipment that will not connect, data quality, specialist shortage</li>
    <li>The regional <b>forecast layer is academically occupied</b> — the 2026 EO/ML paper
      forecasts HABs in the Arabian Gulf and Sea of Oman</li>
    <li class="warn">The <b>35 smart buoys</b> (~3,500 km, completed July 2026) belong to the
      National Center for Environmental Compliance — <b>environmental</b> monitoring, not
      plant operations. Whether that data reaches intake teams is not established</li>
  </ul>
  <ul class="b" style="margin-top:26px">
    <li class="hi">So we pitch neither the day-level event forecast, nor plant-wide AI, nor fouling control — <b>we predict this site's own bloom risk</b>, then decide
      we sit in the one decision between the forecast and the intake</li>
  </ul>
  <div class="src">Sources: Arab News (14 Sep 2026); KAUST (2026); 2026 EO/ML HAB-forecasting paper; NCEC (2026)</div>
</div>""", 8))

# 9 THE DAF-BYPASS DECISION — the strongest new argument
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The decision already being made — by hand</div>
  <h1 class="sm">The DAF is installed. Someone decides when to switch it on.</h1>
  <div class="rule"></div>
  <div class="mrow">
    <div class="mcard ok"><div class="t">Ras Al Khair — SWCC flagship</div>
      <div class="d">The world's largest SWRO. Runs Enflo-DAF plus dual media filtration —
      installed and available.</div></div>
    <div class="mcard ok"><div class="t">Al-Zawrah — FEWA, UAE</div>
      <div class="d">The DAF "is equipped with a bypass line and will be out of service
      during normal operation" — engaged only in red-tide periods.</div></div>
  </div>
  <ul class="b small-ul" style="margin-top:30px">
    <li class="hi">Engage or bypass is a human judgement call, made today, with no decision support</li>
    <li>That call <b>is the product</b> — no capex on the treatment side. The same installed asset, timed better.</li>
    <li class="dim">Desalination 2022 review: DAF/UF adoption rose after the 2008–09 Gulf HABs;
      it names the future direction as "intelligent monitoring and prediction of HABs"</li>
  </ul>
  <div class="rulebox" style="margin-top:24px">
    <div class="cond"><b>What would falsify it:</b> if a plant's logs show its operators
      already engage the DAF at the right moment — catching every costly bloom with few
      wasted engagements — the decision is already made well, and we add nothing.</div>
  </div>
  <div class="src">Sources: IWA Water Practice &amp; Technology 7(4) (Ras Al Khair); IDA (Al-Zawrah); Desalination 2022 HAB-fouling review</div>
</div>""", 9))

# 10 WHAT WE DO NOT CLAIM — the deliberate fence, before the Q&A
slides.append(page(f"""<div class="wrap">
  <div class="kicker">Read this before you tear it apart</div>
  <h1 class="sm">What we do not claim</h1>
  <div class="rule"></div>
  <ul class="b small-ul">
    <li>We do not claim day-level event forecasting. Saudi already does it — we consume that forecast, and our own prediction is the measured seasonal risk at this intake</li>
    <li>We do not control, reduce or optimise your fouling load — we cannot measure it online,
      and we will not pretend otherwise</li>
    <li>There is no TEP sensor. We use surrogates and say so</li>
    <li class="warn">We hold no day-level event-forecast-accuracy figure — for any marine HAB, anywhere. Our seasonal risk model is measured and reproducible</li>
    <li class="warn">We have no plant data, no pilot, no customer, and no endorsement from any
      Saudi entity</li>
  </ul>
  <ul class="b" style="margin-top:30px">
    <li class="hi">What we do sell is narrower, and real: <b>which response, and when</b></li>
  </ul>
</div>""", 10))

# 11 THE DECISION — the rule, WITH its limit on the slide
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The decision the forecast leaves out</div>
  <h1 class="xs">Act now, or wait? Decide by expected value</h1>
  <div class="rule"></div>
  <div class="stats">
    <div class="stat"><div class="n">C_fa</div><div class="l">cost of acting and being wrong —
      25,000 SAR <i>(modelled)</i></div></div>
    <div class="stat"><div class="n">C_hit − C_mit</div><div class="l">cost of being caught
      unprepared — 250,000 SAR <i>(modelled)</i></div></div>
    <div class="stat"><div class="n warn">R = 10</div><div class="l">so the threshold sits at
      p* ≈ 9%</div></div>
  </div>
  <div class="rulebox">
    <div class="eq">ACT when p &gt; p* = C_fa / (C_fa + (C_hit − C_mit)) = 1/(1+R)</div>
    <div class="cond">This is a RATIO of two modelled costs. The "act at ~10%" headline holds
      ONLY while R ≥ 9. At R = 2.5 the same rule says <b>wait</b> on a 10% signal — p* = 28.6%.</div>
    <div class="ex">Every figure here is ESTIMATED, not measured. Calibrating R from one plant's
      false-alarm and hit records is the first thing the money buys.</div>
  </div>
</div>""", 11))

# 12 THE FIVE RESPONSES — the industry's own menu
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The menu is the industry's, not ours</div>
  <h1 class="sm">Five responses — read off the practitioners' guide</h1>
  <div class="rule"></div>
  <div class="mrow">
    <div class="mcard ok"><div class="t">1 · Avoid</div>
      <div class="d">Subsurface / beach-well intake. Engineered pretreatment — nearly all algae
      removed, SDI −75–90%</div></div>
    <div class="mcard ok"><div class="t">2 · Separate gently</div>
      <div class="d">Coagulation + DAF. Best for heavy cell blooms. Seawater removal only 40–50%</div></div>
    <div class="mcard ok"><div class="t">3 · Separate</div>
      <div class="d">Coagulation + granular media. The most widely installed SWRO pretreatment today</div></div>
  </div>
  <div class="mrow">
    <div class="mcard ok"><div class="t">4 · Polish</div>
      <div class="d">Coagulation + UF/MF. &gt;99% cell removal at 0.5–1.5 mg Fe/L</div></div>
    <div class="mcard mid"><div class="t">5 · Contain</div>
      <div class="d">Throttle or stop; suspend chlorination; non-oxidizing biocide; CIP after.<br><i>Paired with the plant's toxin barrier + monitoring &mdash; never a substitute (ledger #11 / G-n).</i></div></div>
    <div class="mcard no"><div class="t">— not a response</div>
      <div class="d">Oxidant lysis. It converts cells into the foulant we are trying to keep out</div></div>
  </div>
  <div class="src">Source: IOC/UNESCO–IDA Guide No. 78 (2017), Ch. 9 — page-cited in the repo (grade B: consensus manual)</div>
</div>""", 12))

# 13 THE METHOD SET / no hardware
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The method set</div>
  <h1 class="xs">Your own levers — nothing added to the treatment path</h1>
  <div class="rule"></div>
  <ul class="b">
    <li class="hi">Every method the controller selects among <b>already exists in the plant</b></li>
    <li class="dim">Subsurface/depth draw · coagulation + DAF · granular media · UF in-line · controlled throttle</li>
    <li>Nothing is added to the treatment path — no treatment device, nothing to build there</li>
    <li class="warn">Software is the core. <b>P3:</b> where a plant has <b>no monitoring network</b>, we supply the sensing — sensors for <b>your own buoy</b>, or <b>the buoy itself</b></li>
  </ul>
  <div class="mrow" style="margin-top:36px">
    <div class="mcard ok"><div class="t">depth draw</div><div class="d">no chemical, no lysis</div></div>
    <div class="mcard ok"><div class="t">coag + DAF</div><div class="d">buoyant cells, particulate TEP</div></div>
    <div class="mcard ok"><div class="t">coag + media</div><div class="d">the installed baseline</div></div>
    <div class="mcard ok"><div class="t">UF in-line</div><div class="d">the dissolved residual</div></div>
    <div class="mcard no"><div class="t">oxidant</div><div class="d">flagged against — lysis adds foulant</div></div>
  </div>
</div>""", 13))

# 14 THE DETECTION LAYER — photo-based species identification (design proposal, not built)
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The species is what the instruments leave out</div>
  <h1 class="sm">A photo names the species</h1>
  <div class="rule"></div>
  <ul class="b small-ul">
    <li class="hi">A satellite gives bloom <b>concentration</b>, a buoy gives <b>point chemistry</b> — neither gives the <b>species</b>, and the species decides which of the five responses is right</li>
    <li>A phone photo plus an image classifier returns a taxon call: <b>bloom vs none</b>; among blooms, a buoyant dinoflagellate (<i>Cochlodinium</i>, <i>Noctiluca</i>), diatom, or cyanobacteria</li>
    <li class="dim">The call feeds species-aware selection and supplies <b>labelled events</b> to the risk layer — cheap, area-wide, taxon-level</li>
    <li class="warn">Status: <b>design proposal, NOT built.</b> We hold <b>no accuracy figure of our own</b>; the integration reasoning is grade <b>D</b>. Not a laboratory confirmation — it does <b>not</b> replace the plant's toxin monitoring</li>
  </ul>
  <div class="src">Prior art graded in ../research/IMAGE_DETECTION_PRIOR_ART.md — published classifiers are cited at their own grade; we claim no accuracy of our own.</div>
</div>""", 14))

# 15 THE FISHER-INTAKE CHANNEL — the fisher angle on the detection layer (design proposal, not built)
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The fisher channel — reporting from the water</div>
  <h1 class="xs">Fishers see it first — validated at where and when, not at what</h1>
  <div class="rule"></div>
  <ul class="b small-ul">
    <li class="hi">A crew photographs discoloured water at sea and reports it — <b>our fisher app primary</b>
      (prototype in <b>app/</b>), with Telegram, WhatsApp, SMS, an offline queue and VHF as fallbacks for
      crews who will not install anything</li>
    <li>Screened reports land in a <b>regional bloom database</b> and are <b>pushed to every desalination
      plant in the area</b> — one report serves every intake; the shared map is what the crew gets back</li>
    <li class="dim">Position and time coarse <b>by design</b> — a privacy decision. Reports stamped
      <b>UNVALIDATED</b>: a lone photo can only bias a <b>cheap reversible action</b> — never a throttle or shutdown</li>
    <li>Ladder: <b>T0</b> raw photo → <b>T1</b> second independent vessel → <b>T2</b> satellite/buoy match
      → <b>T3</b> plant-sample confirmation</li>
    <li class="hi"><b>Validated at WHERE and WHEN, not at WHAT:</b> Puerto Rico ciguatera-LEK study —
      <b>35-fold more toxin-producing dinoflagellate cells</b> in the hotspots fishers named (21 fishers,
      cell counts + fish toxicity testing); red-tide history from fishers' knowledge (Blake et al.,
      <i>Marine Policy</i> 2022); Chile 2016: fishers saw it first</li>
    <li class="warn"><b>No study validates taxon ID from a field photo</b> — duckweed is routinely mistaken
      for cyanobacteria; the classifier makes the provisional call, the plant confirms</li>
    <li class="dim">Occupied space: EPA bloomWatch · UKCEH Bloomin' Algae · CyanoTRACKER · Mote's CSIC app ·
      PICES-MAFF FishGIS (Indonesia) — none feeds a desalination intake; integration = domain transfer, grade <b>D</b></li>
    <li class="warn"><b>Design proposal, NOT built</b> — no fishers enrolled, no app published, no accuracy
      figure of ours; not a laboratory confirmation</li>
  </ul>
  <div class="src">Sources: Puerto Rico ciguatera LEK study (peer-reviewed); Blake et al., Marine Policy 2022; citizen-reporting apps graded in ../research/IMAGE_DETECTION_PRIOR_ART.md</div>
</div>""", 15))

# 16 PROVE OR KILL
slides.append(w("How we prove it — or kill it", "Validation", [
    ("Pre-registered tests on one plant's own records", "hi"),
    ("We beat the naive baseline, or we report the null", ""),
    ("Kill criteria are written down <b>before</b> we see any data", ""),
    ("K2: if the records show no bloom cost, we report the null and stop selling avoided cost", "dim"),
    ("What is NOT proven: that our selector improves outcomes", "warn"),
], 16))

# 17 BUSINESS + THE ASK
slides.append(page(f"""<div class="wrap">
  <div class="kicker">The ask</div>
  <h1 class="xs">One plant. One dataset. Then we know.</h1>
  <div class="rule"></div>
  <div class="mrow">
    <div class="mcard ok"><div class="t">P0 · Retrospective</div>
      <div class="d">SAR 60–120k <i>(est.)</i><br>What did your last bloom actually cost?
      On your own records, under NDA, free first.</div></div>
    <div class="mcard ok"><div class="t">P1 · Copilot</div>
      <div class="d">SAR 15–35k / plant / month <i>(est.)</i><br>The recurring decision layer</div></div>
    <div class="mcard mid"><div class="t">Ceiling, honestly</div>
      <div class="d">10–20 Gulf plants ≈ a single-digit-$M ARR business. Small, real, fundable.</div></div>
  </div>
  <ul class="b" style="margin-top:34px">
    <li class="hi">Ask now: one plant's 12–24 months of production, dosing, CIP and turbidity records — under NDA</li>
    <li class="warn">Money asked at this stage: prize/grant funding for ~$150–600 of compute. Not a product sale.</li>
  </ul>
</div>""", 17))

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
