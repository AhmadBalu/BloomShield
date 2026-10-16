# Model Card — BloomShield Onset Model v2.3–v2.5

## Overview
- **Task:** binary onset classification — "today is clean, a bloom-day occurs within ≤7 days"
- **Model:** sklearn `Pipeline(SimpleImputer(median) → HistGradientBoostingClassifier)`
- **Training data:** daily pier time series (chl-a fluorescence + water temp), 2013→2024-08 (~3,300 station-days), California
- **Label source:** chlorophyll > pooled seasonal 90th percentile (PCTL 0.90, horizon 7 days); ambiguous ±1-day band excluded
- **Version:** v2.3 (single consistent label cutoff across all sites — this fix took precision 61→69.4%)

## Intended use
Early warning for coastal water-quality operations (desalination intakes, aquaculture, beaches). Output = daily probability + two alert tiers (WATCH = never-miss; DISPATCH = CUSUM act-now). Decision rule is cost-based: false alarm ≈ 25k SAR, missed major ≈ 250k+/day → p* ≈ 9%.

## Out-of-sample performance (572-day holdout, unseen)
- Precision 69.4% @ recall 55.8% (operating point 9%)
- ROC-AUC 0.887, PR-AUC 0.557
- Major bloom episodes flagged before onset — **10 of 10 majors (peak ≥35 µg/L), 2 of 2 medium**, and
  **12 of 12 bloom periods covered**; first-alert lead median 12 days (range 2–30), reproducible from
  `data/test_period_predictions.csv`
- DISPATCH episodes: 73% precision (8/11), lead 2–6 days on the four largest events
- **M2 (sudden onset) is the only true miss** — it is not flagged by any tier. M8 is missed at 9% but
  caught 13 days ahead by the 4% ramp tier. Theoretical ceiling on this data ≈ 79%

**TWO MAJOR DEFINITIONS — never mix them.** (This is the classic error in this file set; it has
produced "8/8", "6 of 8", "11/11" and "10/10" phrasings that look like moving numbers.)
- **Tier definition — canonical, use it on every slide and in every doc:** an *episode* peaking
  ≥35 µg/L is MAJOR, 15–35 is MEDIUM. Measured on the 572-day holdout: **10 of 10 majors flagged
  before onset, 2 of 2 medium, 12 of 12 bloom periods covered**; first-alert lead median 12 days
  (range 2–30). Reproduce from `bloom-onset-poc/data/test_period_predictions.csv`.
- **Sliding-p90 definition — used only by POC_REPORT's v2.5 event list:** ≥3 days above the seasonal
  p90 within a 7-day window → 8 events, of which **6 of 8** carried a first-warning lead and **M2 is
  the only true miss** (M8 is missed at 9% but caught 13 days ahead by the 4% ramp tier).

## Features
chl lags (1,2,3,5,7,14,30,60d) · rolling mean/max (7/30/90d) · ratio-to-30d-mean · 7/14-day slopes · water temp + 7-day temp drop · seasonal z-score vs calendar-month climatology · day-of-year sin/cos

## Data integrity controls
- Strict time-based holdout; no shuffle CV
- All thresholds (p90, operating point, CUSUM drift/h) chosen on train data only
- NaNs imputed, never zero-filled; sensor QC flags dropped; timezone alignment UTC
- Negative results documented: physics features, expanded streams, stacking (leakage caught), offshore-transport features (falsification null)

## Transfer
Same-site retraining assumed. Zero-label transfer to a new site: climatology + quantile-map recalibration → 57.8% precision, 5.35× base-rate enrichment (v2.2 labels; re-measure under v2.3 recommended). Unlabeled intake data for 1–3 months restores full skill.

## Limitations & ethics
- Trained on ONE site's proxy label (fluorescence ≠ biomass ≠ operational impact); species-blind (chl can't tell harmful from harmless blooms)
- Not a safety system: advisory only, never a write-path into plant control
- **Saudi waters: not validated.** The satellite-only replication is **complete and returned no skill** at daily
  resolution: land-masked holdout AUC **0.545**, while a plain persistence baseline scores **0.614** and beats it.
  Root cause is data quality, not geography — Gulf satellite daily chlorophyll is noise-dominated (lag-1
  autocorrelation 0.24 vs the in-situ pier's 0.83). In-situ station data is the load-bearing input; no satellite
  product is. Details and the retracted SST-lift claim: `case_studies/CASE_STUDY_SAUDI_GULF.md`.
- Red Sea chlorophyll algorithms require the Brewin 2015 regional correction

## Reproducibility
Notebook: `bloom-onset-poc/bloomshield_poc_v2.ipynb` (⚠️ stale vs v2.3 — re-execute before reuse). Trained artifact: `data/bloomshield_pipeline.joblib`. All measured numbers: `bloom-onset-poc/POC_REPORT.md` (v1→v2.5 with corrections and nulls).
