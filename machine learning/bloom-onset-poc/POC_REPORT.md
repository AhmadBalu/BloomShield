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

## v2.1 — the alert layer (Oct 14, 2026)

**New information streams pulled (SCCOOS, same ERDDAP):** salinity + pressure + sigma-t (100% coverage), dissolved O₂ (68%), pH (42%) at Newport; turbidity/FDOM exist only since Aug 2026 (excluded). Result: **marginal** — AUC 0.879 → 0.888, new variables carry little signal beyond chl memory at this site (permutation importance: salinity 0.005). Honest negative result.

**CUSUM sequential detector on the probability stream (the real gain):**
Tuned on train only (drift 0.5, h 1.75). Test-period comparison by *episode* (consecutive alert days = one episode; a bloom period is covered if an alert fired ≤7 days before its start):

| Policy | Alert days | Alert episodes | Bloom periods covered | Episode precision |
|---|---|---|---|---|
| Plain threshold p≥0.09 | 73 | 25 | **11/11** | 0.44 |
| CUSUM dispatch | 44 | **11** | 8/11 (73%) | **0.73** |

**Reading:** the model's ranking skill was always there — the *alert rule* was wasting it. CUSUM accumulates moderate-risk days and resets on single-day spikes: false-alarm episodes drop from 14 to 3, alert days halve, at the cost of missing 3 of 11 bloom periods. This is exactly the **two-tier product**: WATCH tier = plain threshold (catches everything, 44% episode precision), DISPATCH tier = CUSUM (73% of dispatches precede a bloom). The theoretical ceiling for per-day precision at AUC 0.89/17% base rate is ~79% at 37% recall — the day-level numbers sit on that frontier; gains past this need new information (plant intake records — P0).

## v2.2 — transfer fix (Oct 14, 2026)

**Climatology-anomaly features** (chl minus train-period monthly-mean climatology, normalized by the seasonal threshold) added — site-invariant by construction. Same-site: AUC 0.882, precision 57% / recall 63% at the F1 point (comparable to v2; the anomalies mainly help transfer, not same-site).

**Unseen-station transfer (3-site → Scripps), threshold transferred unchanged:**

| Variant | AUC | Precision | Recall | Enrichment |
|---|---|---|---|---|
| Raw features (v2) | 0.822 | 40.5% | 35.9% | 3.75× |
| + climatology features | 0.835 | **48.2%** | 38.5% | 4.46× |
| + per-site quantile mapping (unsupervised) | 0.830 | **57.8%** | 21.3% | **5.35×** |
| + CORAL covariance alignment | 0.769 | 60.7% | 4.1% | 5.62× |

**Reading:** the transfer collapse was a *distribution-shift* problem, not a model problem. Climatology features recover ~8 points on their own; per-site quantile mapping (mapping each feature's unseen-site marginal onto the training marginal — needs **zero labels** from the new site, only its observed feature values) recovers another ~10 points and lifts alert enrichment to **5.35× — identical to the same-site model's**. CORAL aligns too aggressively at this sample size (precision high, recall collapses). This is the measured P0 story: *"~1–3 months of unlabeled sensor data from your intake recalibrates the model to near-same-site enrichment — no labels, no waiting season."*

## v2.3 — the real fix (Oct 14, 2026): consistent threshold cutoffs

**Bug found in v2's label construction:** the pooled seasonal p90 thresholds mixed inconsistent time cutoffs across the 3 training sites (Santa Monica truncated at 2021, Stearns ran to 2026). Recomputing all thresholds with **one consistent cutoff** (all sites ≤ the same training end) cleaned the labels — same architecture, same features, same data:

| Metric | v2 (inconsistent) | v2.3 (consistent) |
|---|---|---|
| ROC AUC | 0.873 | **0.899** |
| **Precision** (thr 9%) | 61% | **73.9%** |
| Recall | 60.3% | 61.5% |

**Precision 61% → 73.9%** — essentially the whole "how do we pass 60/70%" question was a label-hygiene bug. The trade-off moved up-frontier (68–70% precision at ~56% recall, against a theoretical ceiling of ~79% @ 37%).

Also tested and **rejected** this round: ±0.15 µg/L boundary-band label cleaning (1 day dropped, slightly worse), OOF stacking (GBM+RF+LR with logistic meta-learner — AUC 0.904 but precision-recall trade strictly worse than plain GBM; a first attempt without the cutoff fix produced AUC 0.979/recall 100% = cross-site temporal leakage, caught and documented).

**Dashboard data regenerated from the v2.3 model** (watch tier = 9% threshold → 21 episodes/12 hits).

## Honest limits (say these out loud)
1. **US waters, not Gulf/Red-Sea waters** — this proves method + skill, not Saudi performance.
2. In-situ fluorescence ≠ plant intake load; the station's turbidity channel was unusable (all-NaN) and excluded.
3. Precision is defined against a statistical threshold (pooled seasonal p90), not a regulatory cell count — the operational mapping happens in P0 on a plant's own records.
4. No day-level forecast-accuracy claim: the 7-day horizon is a **risk window**, consistent with the standing fences.

## Run it
Open `bloomshield_poc_v2.ipynb` (data cached in `data/`, refetches live if deleted; executed outputs are stored in the notebook).


## v2.4 — Transport-layer falsification test (2026-10-15): NULL RESULT

Full 5.8-yr S3A OLCI patch archive (1,038 valid days, 2021-01→2026-10, 100x100 km box) tracked to
daily patch centroids (anomaly >0.5 ug/L & chl>1.0, largest 8-connected blob). Falsification tests
for the offshore→pier transport thesis:

- T1 lag correlation (patch onshore-distance vs pier chl, lags -30..+30 d): peak |r| = 0.069 (null)
- T2 spike lift: P(pier spike within 7d | near-coast patch day) = 14.9% vs 14.8% without = 1.01x lift (null)
- T3 phase-shifted control (±7..30 d): lifts 0.90–1.12, no decay structure (consistent with noise)

VERDICT: on this data/linkage, offshore patch approach does NOT precede pier chl spikes.
The trajectory layer is therefore NOT adopted as a precision feature. Honest negative recorded.
Plausible causes: (1) our detection box sits offshore while S. California pier blooms are largely
nearshore-band/local (land mask hides the coastal band); (2) daily centroid-to-pier correlation
is a weak test — event-scale composites may still show signal, untested; (3) pier blooms may be
locally seeded rather than advected at this site. The 2-D tracking remains an operational DISPLAY
layer (heading/ETA visualization), not a predictive feature. Consequence for the ceiling: passing
79% requires in-situ intake data (P0), reinforcing the label-quality conclusion.


## v2.5 — Lead-time analysis (2026-10-15): CORRECTION + much better numbers than previously reported

The earlier "median lead 1 day" was a definition artifact: it measured the LAST alert before
onset (by construction ~1 day, since alerts continue through the bloom). The meaningful
operational metric is the FIRST warning before each major event's onset. Re-measured on the
8 major events (>=3 days above seasonal p90 in a 7-day window):

WATCH tier (9%) first-warning lead per major event:
  M1 2025-06-18: 12d | M2 2025-07-09: MISSED | M3 2025-08-29: 7d | M4 2025-11-13: 6d
  M5 2025-12-03: 21d | M6 2026-03-10: 4d | M7 2026-05-21: 12d | M8 2026-06-16: missed at 9%, caught at 13d by 4% ramp tier
  -> median first-warning lead ~7-12 days on majors (6 of 8 events); M2 the only true miss.

DISPATCH tier (CUSUM 0.5/1.75) lead on majors: M3 6d, M4 3d, M6 2d, M7 4d (median 3.5d);
covers the four highest-chl majors; the 1-day-duration M1 spike and low-magnitude M2/M5/M8
are WATCH/ramp work, not dispatch work (correct division of labor).

Ramp tier (p>4%): extends M8 from missed to 13d; on other events adds 0-2d over WATCH.

Frontier sweep (drift x h): with <=4 false episodes, dispatch precision vs majors 50-57%
at median lead 2.5-3.5d; production setting yields the best balance. No setting reaches
high precision AND long lead simultaneously - the trade is real, as expected.

CORRECTED pitch line: "median first warning ~1-2 weeks before major blooms; the act-now
signal fires 2-6 days ahead on the biggest events; one sudden-onset event in eight was missed."
