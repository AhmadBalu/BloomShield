# BloomShield — what the website is, panel by panel

*Written for Ahmd. Plain language first, exact numbers second. Everything here was measured on this repo's code and live feeds, not remembered.*

---

## 1. The whole idea in five lines

1. A desalination plant takes seawater and can be wrecked by an algal bloom (the Saudi precedent: Shuqaiq 2021).
2. **You cannot stop a bloom. You can only be ready before it arrives.**
3. So the product is two layers: **PREDICT** (a probability that a bloom starts in the next 7 days) then **DECIDE** (a cost–loss rule that turns that probability into a yes/no action today).
4. Everything on this website is one of those two things, or the evidence behind them.
5. **The forecast exists. The plant decides.** The website never touches a valve, never sends a control command, never claims a toxin level.

This site is a **California demonstration** of that pipeline — real piers, real satellite, real public data — because we have 13 years of clean records there. Saudi gets the same architecture once an intake sensor exists.

**It is live and public:** **bloom-shield.com** serves the landing page at `/` and this operational plant panel at **/Live**. The app itself binds to loopback only; Apache is the public face (systemd unit `bloomshield` — see `webapp/DEPLOY.md`).

---

## 2. The four tabs

### Tab 1 — Overview (the executive screen)

| Panel | What it shows | What to look at |
|---|---|---|
| **Tier badge** (QUIET / WATCH / PREPARE / ACT) | The decision layer's output for today | This is the *actionable* line. Everything else explains it |
| **Chlorophyll at the pier** (log-scale line) | Daily median chlorophyll from the live fluorometer | Shape, not exact values. Flat = calm. A rising ramp = the signal |
| **Onset probability** | Model output: chance a bloom starts within 7 days | Compare to the **9% action threshold** drawn on the histogram |
| **Predicted severity** | How high chlorophyll is likely to go | Estimate only, log-scale |
| **NOAA C-HARM** | Pseudo-nitzschia (toxic algae) probability, 0–1 | **The toxicity context** — our model says *biomass*, C-HARM says *toxicity* |
| **Model quality (blind holdout)** | AUC, precision@watch, recall@watch, severity R² | The scorecard. Champion: **AUC 0.899, 73.9% precision @ 61.5% recall** |
| **Recent satellite passes** | Latest daily pass means in the monitored box | Context only. **No satellite value ever enters the model** |

**How to read the tier:** QUIET = do nothing. WATCH = watch, pre-stage nothing yet. PREPARE = check stocks, brief the shift. ACT = act.

### Tab 2 — Map (the satellite view)

This is **display and context**, not prediction. It answers "is anything visible offshore right now?"

- **The dashed rectangle** = the monitored satellite box (the corridor we look at, ~100 km of coast)
- **Three station pins** = Newport Beach Pier (live, blue), Carlsbad intake (red target), Scripps (grey)
- **Orange circles** = detected bloom patches (a group of ≥4 contiguous high pixels)
- **Dark dashed lines** = 72-hour projected drift path, with a shaded uncertainty band — **display only**, transport was tested and falsified
- **Small dots** = the background chlorophyll field, shown so you can see the field a patch sits in
- **The history slider + button row** = jump to any archived year **2019–2026** (land-masked, same detector as the live view), or forward to "past 90 d"; then pick a specific pass date. The archived years are the frozen per-year bundles — the slider's forward stop is the live view
- **Seasonal context strip** (under the map) = mean chlorophyll per month in this box. **This is the panel that explains an empty map.** If you present in October, the box is at its annual minimum (~0.2 µg/L). March–April is the bloom season (means 1.1–1.4, peaks ~20)

**Two rules this map follows, learned the hard way:**
- **Land is masked out.** The satellite product leaves inland and land-adjacent pixels carrying valid-looking chlorophyll (21.9 µg/L average over land vs 0.21 at sea). Without the mask the map drew "blooms" over mountains. Now a pixel must be seaward of the coastline.
- **Threshold is adaptive**, not fixed: 3× the window's ocean p95, floored at 2 µg/L, and printed in the UI with the pixel count behind it.

**Patches vs spikes — the distinction that matters:**
- **Patch** = ≥4 contiguous pixels above threshold. Counted as a detection.
- **Spike** = one high pixel. Listed, **not** counted — a lone bright pixel is usually glint, cloud edge or adjacency contamination, not a bloom.
- **`× seasonal mean`** column = how unusual a patch is *for that month*. A 3.96 µg/L patch in September is **15.8× the September mean** — extraordinary even though the absolute number looks small.

### Tab 3 — Bloom history (the evidence screen)

- **68 bloom episodes across 4 SCCOOS piers, 2013 → 2026** (51 of them majors)
- Definitions are printed: contiguous days above the site's monthly p90, minimum 2 days; **MAJOR ≥35 µg/L, MEDIUM 15–35, SMALL <15**
- Read it as: *"this coast does this every year, here is the proof"* — not as our predictions

### Tab 4 — Plant view (the operator screen)

The same information stripped to what a shift operator needs:

- **Tier + what WATCH means + what ACT means** — written as plain instructions, not model speak
- **"What we still need"** — the honest gaps (this is a feature, not a weakness: it's the audit offer)
- **Honest limits** — "research prototype, not a control system" is stated on the page

---

## 3. Where every number comes from

| Data | Source | Notes |
|---|---|---|
| **Pier chlorophyll + temperature** | SCCOOS/CALOOS ERDDAP, station `newport-pier-automated-shore-sta` | ~4-minute cadence → ~360 samples/day; keep **QC ≤ 2**, require **≥12 samples/day**; daily value = **median**. Variables: `mass_concentration_of_chlorophyll_in_sea_water_ctd` (µg/L, fluorometer), `sea_water_temperature_ctd` (°C, thermistor) |
| **Satellite chlorophyll** | Sentinel-3A OLCI, NOAA CoastWatch ERDDAP | Daily, 300 m, cloud-limited (~40% of days unusable at pixel level). Land-masked. **Not in the model** |
| **Sea-surface temperature** | Open-Meteo Marine API | Keyless, 7 years hourly. Satellite SST autocorrelation 0.999 → it can stand in for a thermistor |
| **Toxicity** | NOAA C-HARM v3.1 | Pseudo-nitzschia probability + particulate domoic acid. California-specific, operational |
| **Bloom history** | 4 SCCOOS piers | 13 years of daily medians |

**Crucial separation:** the model runs on the **pier series only** (24 features: lags 1–60 d, rolling means/maxes, ratios, slopes, pier temperature, seasonal z-score, day-of-year, p90 margin). Satellite is context. C-HARM is toxicity. Neither touches the probability.

---

## 4. What is live right now (measured 2026-10-15)

- Tier **QUIET**, onset probability **1.6%** (threshold 9%), predicted severity **3.2 µg/L**, CUSUM **0.0**
- C-HARM toxicity **17%** for 2026-10-13
- 39 satellite passes in the 90-day window, **1 real patch** (2026-09-09, 15.8× the September mean, 94 km offshore), **6 isolated spikes**
- 68 bloom episodes in the history catalog
- **Chlorophyll channel at Newport: blank since 2026-08-11** — the thermistor is live (359 samples/day today), the fluorometer is not. That is the real "65 days stale", and it's a channel failure, not a dead station

---

## 5. What this website does NOT do

Say these before a judge finds them:

1. **It does not detect toxins.** Chlorophyll is a biomass proxy. Toxicity comes from C-HARM (California) or a lab (Saudi).
2. **It does not control anything.** No write path exists anywhere in the code.
3. **It does not use satellite to predict.** Satellite-only models were tested and failed: California satellite-only ~no-skill, **Gulf satellite-only AUC 0.55 = no skill** (the in-situ series is load-bearing).
4. **The drift path is display only.** Transport was falsified on the record (wind-only drift tracked no better than chance).
5. **It is a California prototype.** For Saudi, the honest verdict is: **you need the intake probe first** — the load-bearing sensor. Everything else is context.
6. **No number on this site is a promise.** Every figure is MODELLED or ESTIMATED and labelled as such.

---

## 6. How to run and demo it

```bash
# it is a Next.js 15 app; the model runs in-app (exported trees, no Python service)
cd "/root/bloomshield Latest/webapp"
npx tsc --noEmit -p tsconfig.json      # type check
npx next build                          # build
npx next start -H 127.0.0.1 -p 3000     # serve on localhost only

# never bind to 0.0.0.0 — access from your laptop over SSH:
ssh -L 3000:localhost:3000 root@<vps-ip>
# then open http://127.0.0.1:3000
```

In production it is already deployed: Apache proxies **bloom-shield.com** to the loopback app
(systemd unit `bloomshield`), so `/` and `/Live` are reachable publicly — see `webapp/DEPLOY.md`.

**30-second demo script:**
1. Overview → point at the **tier badge** and the **9% threshold line** on the onset histogram
2. Say: *"the model says 1.6% today, so we do nothing. In August 2026 it said high, and the plant would have had a median 10 days of warning (range 2–30)."*
3. Map → show the **seasonal strip** and say: *"October is the annual minimum — an empty map here is the season, not a failure."*
4. Bloom history → *"68 episodes on this coast since 2013. This is not a rare event."*
5. Plant view → *"and here's what the operator actually sees."*
6. Close on the **honest limits panel** — volunteering limits before a judge asks is what makes the rest credible.

---

## 7. Glossary

- **Onset** — a bloom *starting* within the next 7 days (from an otherwise clean day)
- **p90** — the 90th percentile of chlorophyll for that month at that site, *fitted on training data only*
- **AUC** — 0.5 = coin flip, 1.0 = perfect. Ours: **0.899**
- **Precision / recall** — of the days we warned, how many bloomed / of the blooms, how many we warned
- **CUSUM** — a running-sum detector that catches slow drift; our fast-response layer
- **Tier** — QUIET / WATCH / PREPARE / ACT, the decision output
- **p\*** — the probability where acting becomes cheaper than not acting. Ours ≈ **9%** (from a cost–loss model: unprepared event ≈ SAR 897k vs false alarm 25k; **valid only while the cost ratio R ≥ 9** — the R-condition is never dropped when this number is quoted)
- **Holdout** — the final 572 days the model never saw during training. All quoted scores come from there

---

## 8. ملخص بالعربي

- الموقع **نموذج تنبؤ** لازدهار الطحالب، يشتغل على بيانات حقيقية من كاليفورنيا (أرصفة SCCOOS + أقمار صناعية + C-HARM).
- **طبقتان:** تنبؤ (احتمال بدء الازدهار في ٧ أيام) ثم قرار (عتبة ٩٪ = وقت التحرك). الموقع **لا يتحكم بأي صمام**، فقط ينبّه.
- **قوة النموذج:** AUC 0.899، دقة ٦٩٪ عند تغطية ٥٦٪، وتوقّع أول ٧–١٢ يوم قبل الحدث.
- **الأقمار وحدها لا تكفي** — أُثبت أن نموذج الأقمار فقط بلا مهارة (AUC 0.55). **الحسّاس عند المأخذ هو الأساس.**
- **الخريطة للعرض والسياق**، والأرض مستثناة من التصوير (لأن الأقمار تعطي قراءات مضلّلة فوق اليابسة).
- الموقع الحالي **نموذج بحثي**، وليس نظام تشغيل. الأرقام كلها تقديرية ومُسمّاة كذلك.
