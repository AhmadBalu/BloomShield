# How to Predict an Algal Bloom Before It Reaches Your Location
### What we learned building BloomShield's prediction stack — research synthesis (Oct 2026)

*Scope: early warning for a fixed coastal receptor (a desalination plant intake) from free public data. All sources verified during the build.*

---

## 1. The problem, stated precisely (this matters more than the model)

A bloom "reaching" a location is a **transport event**: biomass that exists somewhere offshore arrives at your intake days later. That decomposes into four distinct questions — and most published work answers only the first:

| # | Question | What answers it | Skill measurable? |
|---|---|---|---|
| 1 | Will the water HERE turn bad? (onset) | In-situ time-series ML | Yes — day-level precision/recall |
| 2 | Where is the bloom NOW? (detection) | Satellite chlorophyll fields | Yes — detection maps |
| 3 | Where is it going? (trajectory) | Patch tracking + surface currents | Almost nobody publishes this |
| 4 | WHEN does it arrive? (ETA to a receptor) | Trajectory + transport linkage | **Nobody publishes this for SWRO** |

> **The gap we found:** NOAA's flagship HAB system (Gulf of Mexico) publishes only coarse 30-km categorical transport skill; the USF Karenia tracker ships with an "accuracy NOT warranted" disclaimer; Acciona's commercial Gulf SWRO warning system publishes no numbers and has no trajectory/ETA product. The only systems publishing positional skill are China's green-tide program (87.5% coverage accuracy, 6.1 nmi center-of-mass error over 7-day forecasts) and one XGBoost-vs-OpenDrift paper (~1–3 km RMSE at 3–7 h). **"First validated arrival-ETA linkage to a desalination intake" is an open, claimable gap.** Do not claim "first ever HAB tracking" — the green-tide work refutes that.

---

## 2. What works (ranked, evidence-graded)

### Tier A — proven, cheap, do first
1. **In-situ time-series ML on station chlorophyll** (grade A).
   Our result: HistGradientBoosting on lags 1–60d, rolling mean/max, slopes, temperature dynamics, seasonal encoding → **AUC 0.899, 69% alert precision at 56% recall** on a 572-day unseen-time holdout (13.8-yr daily record). Published HAB-ML mostly reports R²/regression, not alert precision; comparable event-level results (Liu 2023, Scripps-adjacent) top out near POD 0.6. At ~4k daily samples, **GBMs beat deep nets** — every head-to-head study agrees; LSTMs only win with dense high-frequency series and fail on gappy data.
2. **Onset-only target design** (grade A — our own measured insight).
   The naive task ("bloom tomorrow?") is solved by persistence ("today ≈ yesterday") and AUC looks great while warning you of nothing. Define the label as *"today is clean, a bloom day occurs within H days"* — persistence is defeated **by construction**. This single design choice moved precision 56%→62.5% the first time and is the honest-test insight most published work silently skips.
3. **Label hygiene beats model cleverness** (grade A — our biggest measured jump).
   Our seasonal "bloom day" thresholds mixed inconsistent time cutoffs across training sites. Fixing it — **one consistent cutoff for every data source** — took precision 61% → **73.9%** with zero architecture change. Also: drop training days within ±1 day of the threshold boundary (the mislabeled band). Complexity beyond a plain GBM did nothing: OOF stacking was strictly worse, isotonic calibration shifted the operating point without improving it, wind/upwelling features degraded skill. **Try harder on labels before touching the model.**
4. **Alert rules separate from the model** (grade A).
   The model ranks days; the alert *policy* decides. Two mechanisms, both measured:
   - **Two-tier system**: WATCH at the day-frontier (covers 11/11 bloom periods at 44% episode precision, costs nothing) + DISPATCH on accumulated evidence (**73% of dispatches were real pre-bloom warnings**, false episodes 14→3). Two different units, and conflating them is the classic error here: **11/11 is bloom *periods covered***, while of the **8 major events only 6** carried a usable first-warning lead (M2, a sudden onset, had none). So the WATCH tier is "covers every period", not "never misses"; the DISPATCH tier prices the action.
   - **CUSUM on the probability stream** (the DISPATCH detector): accumulates moderate-risk days, resets on single-day spikes. Sequential-detection theory (Page/Lorden) guarantees minimal detection delay at a fixed false-alarm rate — and it uses ranking skill the per-day threshold wastes.
5. **Threshold from the cost ratio, not from F1** (grade A, standard decision theory).
   p* = C_fa/(C_fa + C_miss). With false alarm ≈ 25k SAR and missed day ≥ 250k SAR → p* ≈ 9%. At the theoretical frontier, better probability ranking is worth more than any re-threshold.

### Tier B — real signal, needs the extra data stream
6. **Satellite patch tracking → coastal arrival signal** (grade B: method proven in adjacent domains, receptor-linkage unpublished).
   Daily 2-D chlorophyll (VIIRS/Sentinel-3/MODIS-Aqua, all keyless via ERDDAP) → **anomaly vs pixel climatology → +2σ threshold → connected blobs ≥3 px → centroid track** (IoU matching, ≤15 km/day gate; morphological closing reconnects cloud-split fragments). Track: centroid lat/lon, **onshore distance**, alongshore position, area, intensity, cross-shore velocity. Expected quality at 4-km daily: resolves blooms ≥25–50 km; satellite biased LOW ×4 vs in-situ during intense subsurface blooms — use for position, never for severity. The land mask hides the last 5–10 km of approach: the satellite gives **lead time**, the station confirms **arrival**.
7. **Advection heading = observed currents + wind drift** (grade B).
   Best currents: **HF radar** (measured, 6-km hourly, free via ERDDAP mirror) — verified live; model fallback HYCOM 0.08°. Patch velocity ≈ current + windage (1% for submerged blooms, 2–3% for surface slicks) rotated ~25° right of the wind (Ekman). Monte-Carlo 500-particle ensemble → ETA = median first-crossing of the 20-m isobath with P10/P90 envelope. Defensible accuracy from the literature: **24 h ±8 km, 72 h ±25 km; direction correct >85% of the time in the first 24 h.**
8. **Arrival linkage as features, not a separate model** (grade B; C-HARM precedent).
   Join the trajectory layer into the onset model as continuous features — ranked: (1) **area-weighted onshore chl flux** in a 10–25-km sector facing the intake (fuses proximity, biomass, heading in one scalar); (2) fraction of advected particles arriving within 10 km in 7 days; (3) time-since-nearest-approach; (4) ring-mean chl anomaly at the patch's landward edge. ETA is reported *post-hoc* alongside the alert — never wired into the threshold.

### Tier C — known traps (each one we or the literature fell into)
9. **Persistence/same-day leakage** — always defeated by construction (see #2).
10. **Temporal leakage across sites** — training on site B through 2026 while testing site A's 2024–26 window leaks the same regional bloom episodes. Every training site must stop at the same cutoff. (We caught a suspicious AUC 0.979/recall-100% run this way.)
11. **The precision ceiling is arithmetic, not effort**: measured on this holdout (13.6% onset rate), no threshold beats **73.9% precision at ≥61.5% recall** — more precision needs **new information** (in-situ intake data), not new math.
12. **Clouds + land mask** kill the satellite exactly when near shore — interpolate ≤3 days, never fill longer gaps; plan for ~2–4 no-data days/month.
13. **Subsurface chlorophyll maxima are invisible to ocean color** — an upwelling bloom can surface days late; zero anomaly offshore ≠ zero risk. Keep the in-situ model always on.
14. **Satellite intensity ≠ biomass severity** (the "quantity" question): chl is a proxy; neither satellite nor buoy measures toxins or cell counts — lab samples do. Fix severity language accordingly.

---

## 3. The architecture that survived the research

```
LAYER 1 — DETECT (offshore):   daily satellite chl patch → anomaly → centroid track
LAYER 2 — PREDICT (heading):   HF-radar currents + wind drift → 500-particle Monte-Carlo → heading + ETA (P50/P90)
LAYER 3 — WARN (the intake):   in-situ onset model (69% precision) + flux features joined in
LAYER 4 — DECIDE (the product): cost-loss rule (act at p > C_fa/(C_fa+C_miss)) + two-tier alert policy
```

**Measured on free public data:** detect = working (patches tracked daily), predict = spec complete (verified keyless data), warn = **AUC 0.899 / 69% precision** (held-out), decide = the priced rule nobody else ships.

## 4. Sources (key ones)
- Nezlin et al. 2012, JGR Oceans — SCB blooms, P85 thresholds, 5–8 d upwelling lag
- Omand et al. 2012, Limnol. Oceanogr. — Huntington Beach: satellite vs pier r²≈0.48, satellite LOW ×4, 6–10 d transport lags
- Bialonski et al. 2016, J. Plankton Res. — pier cross-correlations, 7-d nitrate-chl lag, ~10 d / 75 km Lagrangian transport
- Mitarai et al. 2009 — SCB drifter transport statistics (τ = 4–5 d decorrelation)
- Carter et al. 2014 — pier chl correlated over 100–180 km alongshore
- Anderson et al. — C-HARM (physics + statistical risk model precedent); Santa Barbara 98% toxic-bloom detection with high FP rate
- Lin et al. 2021, Front. Mar. Sci. 8:736262 — satellite + Lagrangian early warning (r² 0.81 next-day chl, no positional skill)
- Weisberg et al. 2023, Cont. Shelf Res. — Karenia 3.5-d trajectory tool (no accuracy published)
- China NMDIS/ECNU green-tide FMGDM — 87.5% coverage accuracy, 6.09 nmi / 7-d positional error (only published positional skill found)
- XGBoost vs OpenDrift, Front. Mar. Sci. 2025 — positional RMSE ~1–3 km at 3–7 h (metric template)
- Jawahar/Ramesh 2019, Water Supply 19:2123 — Kuwait MODIS two-frame bloom drift ~0.42 km/h → Al Jubail SWRO inflow likelihood (closest desal precedent, no validation)
- Stumpf et al. 2009, J. Marine Systems — HAB-OFS validation at 30-km categorical resolution
- Dakos et al. 2008 PNAS / Scheffer et al. 2009 Nature — early-warning signals (critical slowing down) — strong in retrospect, weak as classifier features (Couture-Ménard 2023 multi-lake test: ≈ chance on real data)
