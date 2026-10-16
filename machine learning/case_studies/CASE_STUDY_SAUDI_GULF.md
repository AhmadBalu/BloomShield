# Case Study: Saudi Gulf — Satellite-Only Replication v1

*Status: v1 complete 2026-10-15. Honest result: NO SKILL at daily resolution. This file documents exactly why — and what it implies. Kept because a falsified idea honestly documented is worth more than a hidden one.*

---

## 1. The experiment

Transplant the California methodology — onset ≤7 days from clean days, seasonal-p90 labels, lags/rolling/slopes features, strict time holdout — to the Arabian Gulf using **only free satellite data**:

- **Data:** Sentinel-3A OLCI daily chlorophyll, Ras Al Khair desal hub box (26.5–28.0N, 48.5–50.5E), 2,682 valid days (2019-06 → 2026-10), ~2,214 pixels/day (40% mean coverage)
- **Labels:** bloom-day = box-mean chl > monthly p90 **frozen from the train window only** (the v2.3 one-consistent-cutoff rule); onset = clean today → bloom-day within 7 days
- **Split:** time holdout, final 20% (Apr 2025 → Oct 2026, 221 days)
- **Model:** identical `Pipeline(SimpleImputer → HistGradientBoosting)`

## 2. The result

| Version | Holdout AUC | Persistence baseline | Verdict |
|---|---|---|---|
| v1 raw box-mean (unmasked) | 0.551 | 0.534 | no skill |
| v2 fixed labels (train-only cutoff) | 0.508 | — | no skill |
| v3 7-day-smoothed series | **0.555** | **0.534** | ≈ persistence; no real skill |
| near-coast pixel box (27.3–28.0N) | not modeled — lag-1 autocorr **0.04** | — | even noisier |
| *(California, same recipe)* | *0.899* | *(persistence negative)* | *works* |

In-sample AUC 1.00 vs holdout 0.56 → the model memorizes noise. **The Gulf satellite-only onset model does not work at daily resolution.**

## 3. Root cause (the diagnostic that matters)

The California model's skill came from a **clean, persistent in-situ time series**: pier chlorophyll has lag-1 autocorrelation **0.83** — blooms there persist for weeks, so the recent past predicts the near future.

Satellite retrievals in the Gulf do not provide that:

| Series | lag-1 autocorr | CV |
|---|---|---|
| CA pier (in-situ) | **0.83** | 1.64 |
| Gulf S3A box-mean (raw) | **0.24** | 0.83 |
| Gulf S3A 7-day smoothed | 0.94 | 0.83 |
| Gulf S3A near-coast | 0.04 | 1.15 |

The Gulf satellite series is **noise-dominated at daily resolution**: ~40% pixel coverage, dust-aerosol contamination, variable scene composition, retrieval artifacts. Smoothing restores autocorrelation (0.94 — the bloom signal exists!) but the *timing of threshold crossings* in the smoothed series is still not predictable from its own history — the label flips ~2×/month while the smooth level barely moves, i.e., crossings are driven by observation noise, not ecology.

**Conclusion: this is a DATA-QUALITY finding, not a geography finding.** The same pipeline scores 0.899 on a clean in-situ series and 0.55 on a noisy satellite series. In-situ station data is not a nice-to-have — it is the load-bearing input.

## 3b. SST experiment (2026-10-15, later the same day)

Hypothesis: satellite SST substitutes the in-situ thermistor (temperature is smooth,
physics-blessed). Measured on the same holdout:

- Copernicus-based SST (open-meteo, hourly 2019→2026, one keyless call): **autocorrelation lag-1 = 0.999** — vs pier 0.83. As predicted, SST is clean where chl is not
- Seasonal range 18.6–34.1 °C at Ras Al Khair; raw chl–SST correlation only 0.088 (blooms are not simply "warm water")
- **Adding SST features to the satellite-only model: holdout AUC 0.555 → 0.683** (+0.13 — real, not noise-level)
- SST-only model (zero chlorophyll): 0.335 — SST *context* helps, SST *alone* does not flag onsets
- **BUT operating points still fail:** at every useful threshold, precision ≤ base rate on the 221-day holdout (n too small; boundary artifacts). The ranking improves; the deployable alerting does not

Verdict unchanged: satellite-only daily onset is not deployable. But SST is confirmed as
a free, high-quality feature family, and it upgrades the Saudi feature spec: **satellite SST
(free) + satellite climatology (free) + intake chlorophyll probe (the one paid sensor that matters).**

## 3c. Land-mask correction (2026-10-15, after the CA dashboard land bug)

The CA map exposed that the S3A OLCI product leaves land-adjacent and inland pixels carrying
valid-looking chlorophyll. The Gulf box (26.5–28.0°N, 48.5–50.5°E) was measured: **31% of its
daily pixels were on land** (mean 896 px/day unmasked vs 616 px/day seaward), inflating the box
mean from 2.35 to 4.12 µg/L.

Re-ran the whole Gulf experiment with an ocean mask:

| variant | holdout | model AUC | persistence AUC |
|---|---|---|---|
| unmasked (original) | 221 d | 0.551 | 0.534 |
| **ocean-masked, chl only** | 217 d | **0.545** | 0.614 |
| ocean-masked + SST features | 105 d | **0.244** | 0.666 |

**The verdict is unchanged: no skill either way** — masking the land did not rescue the
satellite-only onset model, and in fact the persistence baseline beats it outright once land
pixels are gone. The data-quality conclusion in §3 stands on its own.

**One earlier claim is retracted:** §3b reported that adding SST features lifted the Gulf model to
AUC 0.683. On the masked series that does not reproduce (0.244 on 105 holdout days, below chance).
The 0.683 was measured on the unmasked joint series with a different holdout size — it was
sample-unstable, not a real gain. Satellite SST remains a *clean signal* (autocorr 0.999) and a
defensible in-situ substitute on that evidence alone, but it is **not** established as a
Gulf onset-model improvement.

## 4. What still works from this experiment

1. **Climatology is solid:** monthly means, the May peak (6.3 mg/m³ vs 2.8 winter low), bloom seasonality — computed from 6+ years of data, immediately useful for the seasonal risk calendar
2. **Patch tracking works** (1,262 patch-days detected, distances 2–91 km from shore, areas up to 1,061 px): the map/monitoring layer survives; only the *daily onset* claim dies
3. **The infra** (fetch → tracker → features → holdout) is basin-agnostic and reusable the moment a clean series exists

## 5. The honest paths forward (ranked)

1. **Copernicus 29-year reanalysis** (MY_009_107, 1997→): gap-filled, spatially/temporally consistent — a *model* series, but continuous. Hypothesis to test: onset predictability on a reanalysis series recovers (it should — reanalysis is smooth by construction). Honest label: MODELLED, not observed. Requires free CMEMS registration.
2. **In-situ deployment (Version A, ~$10–19k)** — the measured answer. This experiment is the strongest possible argument FOR the intake fluorometer: we quantified exactly what its absence costs.
3. **Reframe satellite layer honestly:** climatology + patch monitoring + event detection (multi-day persistent anomalies), not daily onset prediction.

## 6. What this means for the pitch

- The California numbers stand — clean-data claim, unchanged
- The satellite layer is sold as **monitoring + climatology + lead-time display**, never as "the model runs on satellites"
- The new strongest slide is this negative, told as engineering honesty: *"We tested whether satellites alone could replace the in-situ sensor. They cannot — here is the measured autocorrelation that proves it. That's why the intake sensor is the first thing we deploy."*
- Saudi pilot claim adjusts: **first plant to build the in-situ record** — the audit + Version A deployment *creates* the dataset that makes the Saudi model possible. The moat is the data, not the algorithm.
