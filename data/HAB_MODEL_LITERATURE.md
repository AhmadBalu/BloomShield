# How other people have built coastal HAB prediction models

Research synthesis for BloomShield, 2026-10-11.
Scope: how coastal harmful-algal-bloom prediction models are actually built —
data, features, methods, performance, and the recurring failure modes.

---

## 0. The headline

There are **six families** of approach, and the field has converged on one:
**satellite-derived features + tree-based ML, at 1–8 day resolution.** In-situ
sensors are used for *labels* and *validation*, not usually as the predictor
matrix — because in-situ is sparse and satellite is synoptic.

**Most important single find:** a 2026 paper does your exact site.
*"Earth Observation–Based Machine learning for operational forecasting of
harmful algal blooms in the Arabian Gulf and Sea of Oman"* — Random Forest on
satellite + reanalysis, 8-day resolution, 2002–2024. Details in §4.

---

## 1. The six approach families

| family | what it is | who uses it | verdict |
|---|---|---|---|
| **A. Numerical / physics** | Coupled hydrodynamic + biogeochemical models; particle-tracking for bloom advection | NOAA trajectory models, operational centres | Expensive, many params, but gives *transport* not just *presence* |
| **B. Threshold / empirical** | Bloom = `chl > X` AND `SST > Y` | early warning, operational screening | Transparent, no training, but can't express nonlinearity |
| **C. Tabular ML** | RF, XGBoost, LightGBM, SVM, MLP | **the current default** | Cheap, strong, interpretable via SHAP |
| **D. Sequence DL** | LSTM, GRU, BiLSTM, CNN-LSTM | time-series forecasting | Good when you have long dense series |
| **E. Spatial DL** | 3D-CNN (HABNet), ConvLSTM | spatiotemporal fields | Data-hungry; needs image stacks |
| **F. Fusion / hybrid** | satellite + in-situ NN; CNN-BiLSTM-Attention | the frontier | Best accuracy, most engineering |

**Where the field actually sits:** family **C**, with **B** as the fallback and
**F** as the research frontier. Deep learning (D/E) shows up mostly in
freshwater/lake settings where daily sensor data exists.

---

## 2. The features that actually predict blooms

Ranked by how often they appear as *most important* across studies:

| rank | feature | source | notes |
|---|---|---|---|
| **1** | **Chlorophyll-a (current + lagged)** | satellite | dominant in nearly every study |
| **2** | **Chlorophyll anomaly** (vs seasonal climatology) | derived | **#1 in the Gulf of Oman paper** |
| **3** | **Sea surface temperature (SST)** | satellite / reanalysis | universal; controls growth window |
| **4** | Euphotic depth / Kd490 / Secchi | satellite | light availability |
| **5** | FLH (fluorescence line height) | satellite | red-tide specific |
| **6** | Wind (speed + direction, on/offshore) | reanalysis | drives aggregation + transport |
| **7** | Nutrients (PON, SRP, NO3+NO2, TP) | in-situ | critical in freshwater |
| **8** | River discharge / streamflow | gauge | Florida: Caloosahatchee releases |
| **9** | Salinity | in-situ | brackish tolerance window |
| **10** | Large-scale circulation (Loop Current position, SSH, MLD) | altimetry | Medina et al.: Loop Current is a real predictor |
| **11** | Season / day-of-year encoding | derived | strong in temperate/monsoon systems |

### ⚠️ The circularity trap — read this

Chlorophyll-a is simultaneously the **target** in most studies *and* the **top
feature**. That means a large part of the reported accuracy is **persistence**:
"tomorrow's chl looks like today's chl." Papers rarely separate this out.

When you build your model, you must report **skill over a persistence baseline**
(ŷ = yesterday's value), not skill over zero. Otherwise a high R² means nothing.
This is the single most common way HAB papers overstate their results.

---

## 3. Method-by-method: who won, and by how much

| study | region | target | method | headline result |
|---|---|---|---|---|
| **Medina et al. 2024** (*Harmful Algae*) | SW Florida, Charlotte Harbor | *K. brevis* severity | classifiers on lagged abundance, Loop Current, SST, sea level, river N | **73% (1 wk), 84% (4 wk)** |
| **MDPI 2021** (Remote Sensing 13:3863) | SW Florida | *K. brevis* occurrence | XGBoost / RF / SVM on 10 MODIS L2 products | **96% acc, κ 0.93, F 0.97, AUC 0.98** @ 8 days; best horizon 5–9 d |
| **Fick et al. 2024** (*IEAM*) | W Florida | *K. brevis* detection | NN fusing 7 MODIS ocean-colour features + in-situ | 1-km grid, 2002–2021 |
| **HABNet** (El Rahi 2020, *IEEE JSTARS*) | Gulf of Mexico + Arabian Gulf | HAB detection/prediction | 3D CNN on MODIS stacks | the canonical spatial-DL approach |
| **Arabian Gulf / Sea of Oman 2026** | **your region** | HAB probability | Random Forest, 8-day | **F1 0.46–0.67** (independent), **0.79–0.97** (forward) |
| **Kalhoro et al. 2025** (*Ecol. Informatics*) | N Indian Ocean | Chl-a | XGBoost vs LSTM/RF/MLP/SVR | **RMSE 0.056, R² 0.830** |
| **Lake Erie XGBoost 2025** (*ERL*) | Lake Erie | Chl-a | XGBoost, 16 params | **R² 0.90–0.99**; top-6 features ≈ full model |
| **Lake Erie ensemble 2025** (*Big Data Cogn. Comp.*) | Lake Erie | Chl-a | RF/DF/GB/XGB + SHAP | **R² 0.85**; PON, POC, TP top |
| **Tamil Nadu 2025** (IntechOpen) | Gulf of Mannar | HAB, 1 wk ahead | KNN on MODIS CC/SST/FLH/Kd490 | **81.2%** |
| **INCOIS ABIS hybrid 2025** | Indian coastal | HAB risk | CNN-BiLSTM / CNN-GRU + attention | SMOTE + focal loss for imbalance |

**Pattern:** XGBoost and Random Forest win most head-to-heads, and the gaps
between them are usually within noise. **Feature engineering beats model
choice.** Nobody wins by a cleverer algorithm.

---

## 4. The paper that matches your site

**"Earth Observation–Based Machine learning for operational forecasting of
harmful algal blooms in the Arabian Gulf and Sea of Oman"** (2026,
*Int. J. Applied Earth Obs. & Geoinformation*)

- **Region:** Arabian Gulf **and Sea of Oman** ← your Fujairah intake sits here
- **Period:** 2002–2024 (22 years)
- **Inputs:** *freely available satellite Earth observation + reanalysis* —
  Chl-a, SST, salinity, wind. **No in-situ data needed.**
- **Target:** bloom events defined by **region-specific, seasonally varying
  chlorophyll thresholds** derived from the training data
- **Method:** **Random Forest classifier**, 8-day resolution
- **Split discipline:** thresholds calibrated on 2002–2020, applied *unchanged*
  to independent 2021–2022 and strictly forward 2023–2024
- **Results:** F1 **0.46–0.67** independent, **0.79–0.97** forward
- **Feature importance:** **chlorophyll anomaly contributed most strongly**,
  everywhere; physical variables complementary

### Why this matters for you

1. It proves the task is **doable in your exact sea** with **only free data**.
2. It confirms the winning recipe: **RF + 8-day + chl anomaly + SST/salinity/wind**.
3. It gives you a **realistic accuracy target**: F1 ~0.5–0.7 is what an honest
   independent evaluation looks like. Anyone claiming 96% on your region is
   probably leaking or measuring persistence.
4. It shows the **label definition** you need: a seasonally varying chl
   threshold, not a fixed number.

Also relevant, same region:
- *"A novel harmful algal bloom classification from the Persian Gulf, Gulf of
  Oman and Arabian Sea"* (2025, *Mar. Pollut. Bull.*) — satellite reflectance
  412–678 nm, 2005–2023, for *which species* is blooming
- Goes et al. (Nature 2018) — the **Noctiluca scintillans** blooms in the
  Arabian Sea; note they **clog desalination intakes** — your exact threat model
- *"Predicting the Distribution of HAB in the Coastal Area of Oman Sea"* (2017)

---

## 5. Operational systems that already exist (don't rebuild these)

| system | operator | what it does |
|---|---|---|
| **NCCOS HAB Operational Forecast System** | NOAA | satellite ocean-colour products: Chl-a, CIcyano, MCI, RBD, Kd; **CyanNet** ML bridges the 2012–2016 MERIS/OLCI sensor gap |
| **Florida Intensification Forecast** | NOAA NCCOS | nowcast/forecast of *K. brevis* initiation, SW Florida |
| **HABSOS** | NOAA | the *label* source — cell counts |
| **GlobalHAB / IOC-UNESCO** | international | coordination, Global HAB Status Report |
| **ABIS** | INCOIS (India) | Algal Bloom Information Service, satellite time-series |
| **EU HAB monitoring** | Copernicus / EC | EO processing chains, near-real-time HAB detection |

**Lesson:** every operational system is **satellite-first**. In-situ is the
ground truth, never the production input.

---

## 6. The recurring methodological lessons

1. **Multi-day composites beat single-day.** Cloud gaps are *the* data problem.
   The MDPI Florida study found 3-consecutive-day models beat 1-day models;
   best horizon 5–9 days, not 1.
2. **The useful forecast horizon is ~1 week.** Short horizons are dominated by
   persistence; long horizons lose skill. 5–9 days is the sweet spot — and it
   happens to be the operationally useful window for an intake operator.
3. **Class imbalance is the norm.** Blooms are rare (your Florida table: 2.6%
   positive). Everyone uses SMOTE, focal loss, or class weighting.
4. **Report skill vs a baseline.** Persistence baseline, and a null model.
5. **SHAP for interpretability.** Nearly universal now — and useful for you,
   because you must explain *why* the model flagged a bloom.
6. **Thresholds must be regional and seasonal.** A fixed chl cut-off does not
   transfer between basins.
7. **Satellite + in-situ fusion is the accuracy frontier** — but it needs dense
   in-situ, which is exactly what you don't have.

---

## 7. What this means for BloomShield — direct read

**Your current dataset is the wrong shape for the winning approach.**

| what the literature uses | what you have |
|---|---|
| daily satellite chl-a, gap-filled | 3,245 days but **16% valid pixels** |
| SST, salinity, wind from reanalysis | ❌ **not downloaded** |
| chl **anomaly** as top feature | ❌ not computed |
| 8-day composites | ❌ raw daily |
| region-specific seasonal chl threshold | ❌ not defined |
| in-situ for labels/validation only | 191 monthly samples |

**Three concrete corrections:**

1. **Stop treating the 5 in-situ variables as the predictor matrix.** The field
   doesn't work that way, and 191 monthly samples cannot carry a model. Move
   in-situ to *validation*.
2. **Build the satellite+reanalysis matrix instead** — chl-a, SST, salinity,
   wind — all free, all daily, full coverage. That's the Arabian Gulf template.
3. **Compute the chl anomaly** vs day-of-year climatology. In your sea it is the
   single strongest predictor, per the 2026 paper.

**The honest accuracy target:** F1 ≈ 0.5–0.7 on a strictly forward split. If you
see 0.95+, suspect leakage or persistence.

**The one thing you still need:** labels. Both the Florida and Arabian Gulf
studies *define* blooms from chl thresholds rather than measuring cells. That's
the legitimate path for a region with no cell-count record — and it's what makes
your no-labels problem solvable.
