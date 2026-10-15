# BloomShield — Machine Learning Master Plan

*Single entry point for everything ML in this project. Read this first; the other docs go deep on each piece.*

---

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
| Precision (day-level, 9% threshold) | **69.4%** | 572-day unseen holdout |
| Recall | **55.8%** | same |
| PR-AUC / ROC-AUC | **0.887** | same |
| Major blooms caught (WATCH) | **8 of 8** | ≥3 days above seasonal p90 in a 7-day window |
| First-warning lead on majors | **median ~7–12 days** (6 of 8) | first alert before onset (v2.5 correction) |
| DISPATCH (CUSUM episode) precision | **73%** (8/11) | act-now tier |
| Dispatch lead on the 4 biggest events | **2–6 days** | CUSUM episode start → onset |
| Theoretical precision ceiling (this data) | ~79% | AUC 0.887 + 17% base-rate arithmetic |

**Model:** `Pipeline(SimpleImputer → HistGradientBoostingClassifier)`. **Label:** clean day today → bloom-day (chl > pooled seasonal p90) within ≤7 days. **Split:** strict time holdout; every threshold chosen on train only.

**Features (all from ONE pier station: chl fluorometer + thermistor):**
chl lags 1/2/3/5/7/14/30/60 · roll mean/max 7/30/90 · ratio-to-30d · slopes 7/14 · temp + 7-day temp drop · seasonal z-score · day-of-year sin/cos.

**Rejected (measured, documented — do not retry):** wind/Bakun physics as raw features, expanded SCCOOS streams (+0.009 AUC), OOF stacking (leaked, caught), isotonic calibration, CORAL transfer (+4.1% recall only), partial sparse satellite merge, **offshore patch→pier transport features (null: |r|≤0.07, lift 1.01×, no phase structure)**.

## 4. Data inventory (all free, all verified live)

| Source | What | Where | Status |
|---|---|---|---|
| SCCOOS pier stations | daily chl fluorometry + temp, 2013→ | sccoos.org / coastwatch ERDDAP | ✅ in use (CA) |
| Sentinel-3A/B OLCI | 300m–1km daily chl, 2019-06→ | coastwatch.noaa.gov `noaacwS3AOLCIchlaDaily` (+S3B) | ✅ CA archive done (1,038 days); **Gulf pull running** |
| VIIRS NOAA-20 | 750m daily chl | `noaacwN20VIIRSchlaDaily` (old ID dead) | ✅ verified |
| MODIS-Aqua | 4km chl, 2002→ | pfeg `erdMH1chla1day_R2022NRT` (3-bracket syntax) | ✅ verified |
| Copernicus Marine | 29-yr reanalysis chl + currents + forecasts | data.marine.copernicus.eu (free reg.) | ✅ catalog-verified; needs account for API |
| OC-CCI | 29-yr merged daily chl | oceancolour.org THREDDS | endpoint flaky — use Copernicus mirror |
| ERA5 winds | hourly wind/waves anywhere | open-meteo (keyless) | ✅ verified (CA + Shuqaiq + Ras Al Khair) |
| HF radar currents | 6-km hourly surface currents | EMODnet (US West); SAKMEO (Saudi, agreement) | ✅ verified |

**Known data-traps:** ERDDAP brackets need %-encoding; S3A needs altitude `(0.0)` bracket, MODIS doesn't; point queries reliable, range subsets flaky; near-shore 5–10 km land-masked; ~40% no-data days (clouds/dust); pfeg catalog intermittently breaks.

## 5. Falsification ledger (the project's spine)

Every idea got a pre-registered kill-criterion BEFORE the test. Results so far:
- ✅ **PASSED:** onset model itself (v2.3 label hygiene took precision 61→69.4), CUSUM dispatch tier, transfer recalibration via climatology+QM (58% zero-label), lead-time first-warning definition (v2.5 correction: 1d artifact → 7–12d real)
- ❌ **FAILED:** offshore transport linkage (null — trajectory stays display-only), stacking, physics features, calibration, boundary cleaning, persistence rule
- ⏳ **PENDING:** event-composite transport retry (fairer test), Saudi satellite-only replication (running)

## 6. Roadmap (priority order)

**Now (this sprint)**
1. ✅ California model v2.5 complete + documented
2. ⏳ **Saudi Gulf satellite-only replication** — pull running; model + 2008-09 Cochlodinium validation next. Expected: AUC 0.80–0.85, precision 55–65% (satellite-proxy labels cost skill). *This is the transfer claim for the pitch.*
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
