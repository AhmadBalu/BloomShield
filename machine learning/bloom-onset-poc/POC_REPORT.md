# POC — Bloom Onset Early-Warning Model on 100% Free Public Data (v2)

**Doc-set v4.10 (Oct 14, 2026)** · **Purpose: proof of skill, not a transferable accuracy claim** — run on US data (Carlsbad, CA area); cross-domain transfer to Gulf/Red-Sea waters remains an open risk (our own prior art says domain transfer is the industry's unsolved problem, grade D).

## What this is
A working, executed ML prototype (sklearn Pipeline, `bloomshield_poc_v2.ipynb`, outputs stored inline) of the BloomShield early-warning layer, trained and validated entirely on free, keyless public data, for the area of the **Carlsbad Desalination Plant, California** (largest US SWRO plant, ~190,000 m³/day).

- **In-situ data:** SCCOOS **Newport Beach Pier** automated shore station (open ERDDAP, hourly chlorophyll fluorescence + temperature) — **13.8 years**, 3,887 station-days
- **Training pool:** Newport + Santa Monica Pier (5,582 days, 2005→) + Stearns Wharf (1,911 days, 2020→)
- **Transfer test:** **Scripps Pier** (3,959 days) — never seen by the model
- **Model:** sklearn `Pipeline(SimpleImputer → HistGradientBoosting)` on strictly time-safe features (lags 1–60d, rolling mean/max 7/30/90, 7/14-day slopes, chl/30d-mean ratio, temp + temp-drop, seasonal encoding); F1-optimal threshold chosen on TRAIN only
- **Datasets:** cached locally in `data/` (gitignored), refreshable from the ERDDAP URLs inside the notebook

## Task (designed to defeat the persistence shortcut)
**Onset warning:** "today is NOT a bloom day, and a bloom day (daily median chl-a > the TRAIN-period **pooled** seasonal 90th percentile) occurs within the next 7 days." On onset days the previous day is clean by construction — naive persistence carries zero signal.

## Results (executed 2026-10-14; notebook outputs inline)

**1. Same-site time holdout (last 572 days):**

| Metric | Value |
|---|---|
| ROC AUC | **0.873** |
| PR AUC | 0.540 (base onset rate 16.6%) |
| **Alert-day precision** | **0.61** |
| **Recall** | **0.603** — F1 = 0.61 |
| Brier | 0.094 |

**2. Unseen-station transfer (3-site pooled training → Scripps Pier, thresholds transferred unchanged):**

| Metric | Value |
|---|---|
| ROC AUC | **0.822** |
| Alert precision | 0.405 · recall 0.359 |
| **Alert enrichment** | **3.75×** (alert days are 3.75× more likely than random days to precede an onset) |

**Headline:** >60% alert precision AND >60% recall on a held-out time period, with skill surviving full transfer to an unseen station — for $0 of data spend.

## What was tried and honestly reported
- **Wind/upwelling features (ERA5 marine winds + Bakun 33N upwelling index, both fetched keyless):** tested and **degraded skill** — the regional upwelling index adds no signal beyond the station's own memory at this site. Excluded from the final model; the negative result is documented, not hidden.
- **Isotonic calibration:** shifted the operating point without improving it at this sample size; dropped in favor of the train-only F1 threshold.
- **Satellite:** VIIRS gap-filled offshore box wired into the pipeline (`sat_chl` feature auto-activates when `data/sat_chl_daily.csv` exists); the NOAA ERDDAP nodes had upstream outages during the run, so reported numbers are **in-situ only** — i.e., the model works with **zero satellite spend**; satellites are upside. Coastal 4-km pixels are land-masked — satellite serves the *regional offshore field*, the shore station serves the *intake* (this mirrors the product architecture: satellite → regional, in-situ → intake, decision layer → the priced call).

## Honest limits (say these out loud)
1. **US waters, not Gulf/Red-Sea waters** — this proves method + skill, not Saudi performance.
2. In-situ fluorescence ≠ plant intake load; the station's turbidity channel was unusable (all-NaN) and excluded.
3. Precision is defined against a statistical threshold (pooled seasonal p90), not a regulatory cell count — the operational mapping happens in P0 on a plant's own records.
4. No day-level forecast-accuracy claim: the 7-day horizon is a **risk window**, consistent with the standing fences.

## Run it
Open `bloomshield_poc_v2.ipynb` (data cached in `data/`, refetches live if deleted; executed outputs are stored in the notebook).
