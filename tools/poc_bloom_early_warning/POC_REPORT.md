# POC — Bloom-Early-Warning Model on 100% Free Public Data

**Doc-set v4.10 (Oct 14, 2026)** · **Purpose: proof of skill, not a transferable accuracy claim** — run on US data (Carlsbad, CA area); cross-domain transfer to Gulf/Red-Sea waters remains an open risk (our own prior art says domain transfer is the industry's unsolved problem, grade D).

## What this is
A working prototype of the BloomShield early-warning layer, trained and validated entirely on free, keyless public data, for the area of the **Carlsbad Desalination Plant, California** (largest US SWRO plant, ~190,000 m³/day).

- **In-situ "buoy" data:** SCCOOS **Newport Beach Pier** automated shore station (open ERDDAP, hourly chlorophyll fluorescence µg/L + temperature) — **13.8 years** (Jan 2013 → live, 2.1M hourly samples → 3,887 station-days)
- **Second independent site:** SCCOOS **Scripps Pier** (~20 km from Carlsbad) — 3,959 station-days, used ONLY as an unseen-transfer test
- **Satellite:** NOAA/NESDIS gap-filled daily VIIRS `chlor_a` at the plant's coast is wired into the pipeline (`satellite_feature_used` flag in the metrics); the CoastWatch ERDDAP nodes had an upstream outage on the day of the run, so reported results below are **in-situ-only** — a stronger claim, since it works without satellites
- **Model:** HistGradientBoosting (scikit-learn) on strictly time-safe features (lags 1–30d, rolling means/max, 7/14-day slopes, seasonal position, temperature, temp-drop), **no future leakage**

## Task (defined to defeat the persistence shortcut)
**Onset warning:** "the day is currently NOT a bloom day, and a bloom day (daily median chl-a > the TRAIN-period seasonal 90th percentile) occurs within the next 7 days."

## Results — 1. same-site time holdout (train ≤ mid-2024, test = last 572 days)

| Metric | Value |
|---|---|
| ROC AUC | **0.757** |
| PR AUC | **0.468** (base onset rate 11.7%) |
| Alert-day precision | **62.5%** (30 hits / 48 alert days) |
| Recall | 31.2% |
| **Alert enrichment** | **5.35×** (an alert day is 5.35× more likely than a random day to precede a bloom onset within 7 days) |
| Persistence baseline | **undefined/defeated by construction** — on onset days the previous day is clean, so "tomorrow like today" carries zero signal; this is the honest task the industry's persistence test silently skips |

## Results — 2. unseen-station transfer (train Newport → test Scripps, same thresholds)

| Metric | Value |
|---|---|
| ROC AUC | **0.697** |
| Alert-day precision | 43.5% · **alert enrichment 2.79×** |
| Threshold | reused unchanged from the training site |

**Interpretation:** the model captures bloom precursors that are not site-specific noise (seasonal position, multi-week chlorophyll trends, temperature dynamics) — skill degrades but survives full site transfer. Both results are simulation-graded (SIMULATED / POC) until run against a plant's own intake data.

## Honest limits (say these out loud)
1. **US waters, not Gulf/Red-Sea waters** — transfer across domains is exactly the documented industry gap; this POC proves method + skill, not Saudi performance.
2. In-situ fluorescence ≠ plant intake load; turbidity channel on the station was unusable (all-NaN) and is excluded.
3. Satellite feature wired but not in the reported numbers (ERDDAP upstream outage today, 2026-10-14); re-run when the node recovers — gap-filled VIIRS should lift AUC.
4. The 7-day horizon is a **risk window**, not a day-level forecast claim — consistent with the standing no-day-level-accuracy fence.

## Run it
```
python3 tools/poc_bloom_early_warning/bloomshield_poc.py            # same-site holdout + plot + model.pkl
python3 tools/poc_bloom_early_warning/bloomshield_poc_crosssite.py  # unseen-station transfer
```
Data refresh: both ERDDAP URLs are in the scripts; re-running refetches live data (the shore stations report up to the current hour).
