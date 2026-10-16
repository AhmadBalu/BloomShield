# BloomShield — Machine Learning Master Plan

*Single entry point for everything ML in this project. Read this first; the other docs go deep on each piece.*

---

## Reconciliation (2026-10-16) — why the headline numbers changed

The doc set quoted **AUC 0.887 / precision 69.4% / recall 55.8%**, but none of the artifacts on
disk reproduced them:

| Source | AUC | precision @ 9% | recall @ 9% |
|---|---|---|---|
| Documented headline (before this pass) | 0.887 | 69.4% | 55.8% |
| `data/test_period_predictions.csv` (the shipped holdout output, produced by the older **v2** pipeline) | 0.873 | 63.0% | 59.0% |
| The browser model that was actually served (`webapp/public/model.json`, a different learner and drifted features) | 0.870 | 55.6% | 72.9% |
| **Reconciled champion — `bloom-onset-poc/train_champion.py`, now the single source of truth** | **0.899** | **73.9%** | **61.5%** |

The 0.887 figure could not be traced to a saved model, so it is retired rather than quoted. What
replaced it is reproducible and verifiable end to end: the trainer writes both the artifact and the
browser payload, and the browser's tree traversal (binned features + per-node missing direction)
matches the Python model to **3.5e-18** on the frozen holdout. The panel now runs the champion
itself, which is why the app and the documents finally agree.

PR-AUC moves with it: **0.703** (measured) replaces the previously quoted 0.557.

## 1. What the product does (the ML job, in one line)

> Predict, 1–2 weeks ahead, whether a harmful algal bloom will reach a desalination plant's intake — from data that already exists — and tell the operator what to do about it, in that order.

Two layers, deliberately separate:
- **Layer 3 — Onset model (the working ML model):** "this water is abnormal; a bloom-day occurs within 7 days" — HistGradientBoosting, daily, station time-series.
- **Layer 2 — Display/trajectory layer:** satellite patch tracking, heading/ETA — a *visualization* product. NOT a predictive feature (falsification-tested: null result, see §5).

## 2. Directory map — what is where

```
machine learning/
├── README.md                        ← this file (start here)
├── ML_PLAN.md                       ← master plan (roadmap, priorities, budgets)
├── SENSOR_BUDGET_TWO_VERSIONS.md    ← what to buy: "good enough" (~$10–19k) vs "best" (~$45–120k), with expected precision/recall per version
├── IDEAL_SENSOR_SATELLITE_STACK.md  ← full weakness-coverage matrix, value-per-riyal ranking (CA general)
├── SAUDI_SENSING_STACK.md           ← Saudi-specific: free/budget/ideal tiers, SAKMEO radar, TEP/MFI-UF, regulatory gaps
├── HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md ← methods deep-dive + 6 traps we fell into and fixed
├── PRESENTATION_TALK_TRACK.md       ← how to say the numbers to plant managers without scaring them
└── bloom-onset-poc/                 ← THE WORKING MODEL (California POC)
    ├── POC_REPORT.md                ← every measured number: v1→v2.5, incl. corrections & null results
    ├── bloomshield_poc_v2.ipynb     ← training notebook (stale vs v2.3 numbers — regenerate before reuse)
    ├── dashboard_app.py             ← 5-tab dashboard (4 technical + Tab 5 plant view)
    ├── dashboard_data.json          ← holdout predictions for the dashboard
    ├── satellite_tracks.json        ← patch tracks for the map tab
    ├── demo/algae_panel.html        ← animated control-room replay (self-contained HTML)
    └── data/                        ← station CSVs, trained pipeline joblib (gitignored)
```

## 3. The champion model (v2.3–v2.5) — measured, frozen

| Number | Value | How measured |
|---|---|---|
| Precision (day-level, 9% threshold) | **73.9%** | 572-day unseen holdout |
| Recall | **61.5%** | same |
| ROC-AUC | **0.899** | same |
| PR-AUC | **0.703** | same |
| Major episodes caught (tier definition) | **10 of 10** | peak ≥35 µg/L = MAJOR (canonical for slides); also 2 of 2 medium, 12 of 12 periods covered |
| First-warning lead on majors | median **10 days** (range 2–30) | first alert before onset; reproduced from `data/test_period_predictions.csv` |
| *Sliding-p90 event set (POC v2.5 — different definition)* | *6 of 8 with a lead; M2 the only true miss* | ≥3 days above p90 in a 7-day window. **Never mix with the tier count above** |
| DISPATCH (CUSUM episode) precision | **73%** (8/11) | act-now tier |
| Dispatch lead on the 4 biggest events | **2–6 days** | CUSUM episode start → onset |
| Precision ceiling (this data, measured) | **73.9%** at ≥61.5% recall | no threshold on this holdout does better; the earlier ~79% was arithmetic on a 17% base rate the artifacts do not support |

**Model:** `Pipeline(SimpleImputer → HistGradientBoostingClassifier)`. **Label:** clean day today → bloom-day (chl > pooled seasonal p90) within ≤7 days. **Split:** strict time holdout; every threshold chosen on train only.

**Features (all from ONE pier station: chl fluorometer + thermistor):**
chl lags 1/2/3/5/7/14/30/60 · roll mean/max 7/30/90 · ratio-to-30d · slopes 7/14 · temp + 7-day temp drop · seasonal z-score · day-of-year sin/cos.

**Rejected (measured, documented — do not retry):** wind/Bakun physics as raw features (**re-tested 2026-10-15 with a 4-pier replication: alongshore-wind anomaly helped Newport +0.0139 and Stearns +0.0086 but hurt Scripps −0.0084 and Santa Monica −0.0042; mean +0.0025, 2 of 4 sites → rejected, a single-site p=0.065 result is noise**), plus the 2026-10-15 free-input sweep (precipitation, radiation, air temp, humidity, wave height/period, SST: all |ΔAUC| ≤ 0.011 with no consistent sign; gap-filled Kd490 +0.0054 p=0.70, gap-filled SPM +0.0031 p=0.65, both +0.0058 p=0.53 — cloud-gap-filled clarity/turbidity, 98–100% daily coverage, still noise; SMOS sea-surface salinity is all-NaN at coastal sites), expanded SCCOOS streams (+0.009 AUC), OOF stacking (leaked, caught), isotonic calibration, CORAL transfer (+4.1% recall only), partial sparse satellite merge, **offshore patch→pier transport features (null: |r|≤0.07, lift 1.01×, no phase structure)**.

## 4. Data inventory (all free, all verified live)

| Source | What | Where | Status |
|---|---|---|---|
| SCCOOS pier stations | daily chl fluorometry + temp, 2013→ | sccoos.org / coastwatch ERDDAP | ✅ in use (CA) |
| Sentinel-3A/B OLCI | 300m–1km daily chl, 2019-06→ | coastwatch.noaa.gov `noaacwS3AOLCIchlaDaily` (+S3B) | ✅ CA archive done (1,038 days); **Gulf pull done** (2,682 valid days, 2019-06→2026-10) |
| VIIRS NOAA-20 | 750m daily chl | `noaacwN20VIIRSchlaDaily` (old ID dead) | ✅ verified |
| MODIS-Aqua | 4km chl, 2002→ | pfeg `erdMH1chla1day_R2022NRT` (3-bracket syntax) | ✅ verified |
| Copernicus Marine | 29-yr reanalysis chl + currents + forecasts | data.marine.copernicus.eu (free reg.) | ✅ catalog-verified; needs account for API |
| OC-CCI | 29-yr merged daily chl | oceancolour.org THREDDS | endpoint flaky — use Copernicus mirror |
| ERA5 winds | hourly wind/waves anywhere | open-meteo (keyless) | ✅ verified (CA + Shuqaiq + Ras Al Khair) |
| HF radar currents | 6-km hourly surface currents | EMODnet (US West); SAKMEO (Saudi, agreement) | ✅ verified |

**Known data-traps:** ERDDAP brackets need %-encoding; S3A needs altitude `(0.0)` bracket, MODIS doesn't; point queries reliable, range subsets flaky; near-shore 5–10 km land-masked; ~40% no-data days (clouds/dust); pfeg catalog intermittently breaks.

## 5. Falsification ledger (the project's spine)

Every idea got a pre-registered kill-criterion BEFORE the test. Results so far:
- ✅ **PASSED:** onset model itself (v2.3 label hygiene took precision 61 → 73.9), CUSUM dispatch tier, transfer recalibration via climatology+QM (58% zero-label), lead-time first-warning definition (v2.5 correction: 1d artifact → 7–12d real)
- ❌ **FAILED:** offshore transport linkage (null — trajectory stays display-only), stacking, physics features, calibration, boundary cleaning, persistence rule
- ❌ **FAILED (2026-10-15):** Saudi satellite-only replication — honest no-skill at daily resolution (land-masked
  holdout AUC 0.545; persistence 0.614 beats it; the SST-lift-to-0.683 claim is retracted)
- ⏳ **PENDING:** event-composite transport retry (fairer test)

## 6. Roadmap (priority order)

**Now (this sprint)**
1. ✅ California model v2.5 complete + documented
2. ✅ **Saudi Gulf satellite-only replication — COMPLETE: NO SKILL.** The pre-registered expectation
   (AUC 0.80–0.85) was **falsified**: land-masked holdout AUC 0.545, and persistence (0.614) beats it. Requires
   in-situ intake data. Use it as the measured argument FOR the intake sensor, **never** as a transfer claim.
3. ⏳ Event-composite transport retry — one last fair chance for the trajectory layer

**Next (needs plant cooperation, still $0 for us)**
4. **P0 audit:** the plant's own 5-year SCADA history (SDI, turbidity, filter run-time, coagulant) → relabel the target from "chl rose" to "the plant suffered." Highest-value item on the entire roadmap; costs nothing.
5. Lead-time tuning on real operating points (drift/h chosen with the plant's false-alarm tolerance)

**Then (Version A budget ~$10–19k, see SENSOR_BUDGET_TWO_VERSIONS.md)**
6. Intake fluorometer + shore-cable mooring + antifouling → kills the 35-km distance tax → expected 70–75%
7. Weekly lab: TEP + species ID (~$3–8k/yr) → fixes the proxy-label ceiling

**Later (Version B ~$45–120k)**
8. Offshore buoy, MFI-UF fouling loop, HF-radar agreement, (optional, year 2: IFCB ~$150k = the 80% unlock)

## 7. Honest-limits board (what we volunteer before being asked)

- One site (Carlsbad) trained the champion; transfer is *recalibration*, not proof (58% zero-label, 5.35× enrichment)
- Satellite chl is a proxy with known biases (Red Sea needs Brewin 2015 correction; satellite reads LOW ×4 in slicks)
- Land mask blinds the last 5–10 km — the intake sensor covers that gap (this is WHY Version A exists)
- Lead time: 1-of-8 majors missed (sudden onset); median lead quoted as first-warning, not act-now
- Every dollar figure in every doc = ESTIMATE; every % = measured on the stated holdout or explicitly marked otherwise

## 8. Rules this project runs on

1. Never invent a number. Every figure carries its basis (measured / estimate / modelled).
2. Falsify before you adopt: pre-register the kill-criterion, run the control (phase-shift, buy-and-hold null), report nulls loudly.
3. One model, many operating points — never retrain to change alert policy.
4. Label hygiene > architecture (every measured gain so far came from labels or new information, never from model complexity).
5. Free data first; sensors buy *earlier* warnings and cleaner labels, not higher precision per se.


---

## How many stations do we actually need?

Measured 2026-10-15 across the four SCCOOS piers we hold (Newport 3,887 d, Scripps 3,959 d,
Santa Monica 5,582 d, Stearns 1,911 d). These are directional runs on a simplified copy of the
champion feature set (single holdout, ~570 days) — read the *relative* differences, not the
absolute values, which differ slightly from the frozen v2.3 champion (AUC 0.899).

**1. Adding piers as features buys nothing.**

| target Newport | AUC |
|---|---|
| Newport only (production) | 0.907 |
| + Scripps Pier | 0.890 |
| + all three other piers | 0.900 |

Three extra stations, 31 features instead of 19, and the score goes *down* slightly. The bloom
onset signal is local: what the pier 35 km away is doing does not inform this intake.

**2. Each site needs its own baseline; history length matters more than station count.**

| training history (single pier) | AUC |
|---|---|
| last 2 years | 1.000 (unstable — too few seasonal cycles, ignore) |
| last 3 years | 0.833 |
| last 5 years | 0.879 |
| last 8 years | 0.952 |
| last 11 years | 0.920 |

Below ~3 years the monthly p90 baselines are underfit and results swing wildly. **5–8 years is
the comfortable zone; beyond that it saturates.** Practical minimum: **2–3 full seasons**.

**3. A model does not move between sites for free** (train Newport → test another site):

| test site | AUC | precision | site base rate |
|---|---|---|---|
| Scripps Pier | 0.798 | 0.615 | 0.194 |
| Santa Monica | 0.824 | 0.282 | 0.066 |
| Stearns Wharf | 0.454 | 0.000 | 0.019 |

Similar, event-rich sites transfer acceptably (Scripps 0.798). Sites with few events fail
(Stearns: 1.9% base rate, AUC 0.454 = no skill). With the full recipe, local calibration recovers
most of the gap: raw transfer **40.5%** precision → **+ climatology 48.2%** → **+ quantile mapping
57.8%**, against **73.9%** same-site.

### Verdict

- **To predict at a plant: ONE instrument at that plant.** A single chl+temp package (exactly what
  the piers carry) reproduces the whole pipeline. More piers do not improve prediction.
- **Second sensor: optional, for false-alarm control** — a reference station (offshore, or an
  unaffected intake) separates "the whole coast is up" from "my intake is up". This is the one
  place where a second location plausibly pays, because the operational failure mode is a false
  alarm, not a miss.
- **What you cannot skip is local history**: ≥2–3 seasons at the target site to fit the seasonal
  baselines, 5–8 years to be comfortable.
- **Saudi spec therefore:** 1 intake fluorometer + thermistor (mandatory), 1 reference station
  (recommended), local history accruing from day one. Extra piers are for validation and
  redundancy — our 68-episode catalogue uses 4 — never for the prediction itself.
- **Redundancy is not theoretical:** Newport's chlorophyll channel has been returning blank since
  2026-08-11 while its thermistor reports normally (359 samples/day today). A channel can die
  silently and leave the plant blind.
