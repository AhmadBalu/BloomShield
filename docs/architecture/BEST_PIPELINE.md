# The best pipeline for predicting HABs

**Status:** canonical synthesis. Every number below is a result this project measured; none is
carried over from the literature as if it were ours. Literature is cited only where it supplies a
*mechanism* we did not test ourselves (transport, drift engines).

**First principle, and the thing most pipelines get wrong:** there is no single best pipeline,
because there are **two different questions** with different physics.

| question | what it is | what answers it |
|---|---|---|
| *Will a bloom start here?* | a time-series problem on one site's own record | Stage A — the validated product |
| *Where will an existing bloom go?* | advection-diffusion, not learning | Stage B — a separate product |

Every attempt to fuse them into one model has measured at or below zero (satellite raw +0.001,
satellite derived −0.012, physics −0.018, nutrients −0.049, meteorology −0.009). **Staged use, not
fusion, is the design.**

---

## Stage A — the onset-risk engine (the validated product)

### A1 · Label — what you predict
- **Species-level cell counts where obtainable.** This is the label type on which feature
  engineering paid off (Tampa: +0.040 AUC from temporal in-situ features; California's
  chlorophyll-percentile label gained nothing).
- Otherwise a **site-relative** seasonal percentile of the plant's own chlorophyll/turbidity.
- **Never a threshold pooled across sites.** The shipped California trainer pools Newport's,
  Santa Monica's and Stearns' chlorophyll into one threshold; because Santa Monica's p90 is **49.3**
  against Newport's **16.1**, that single choice moves Newport's holdout from 78 to 96 positives and
  its baseline AUC from 0.8987 to 0.8360. Labelling is a modelling decision, not a preprocessing
  detail.

### A2 · Features — in measured order of value
1. **The site's own record, expressed as memory statistics.** Multi-scale rolling z-scores, peak
   memory over 14–365 days, days-since-last-bloom, decline-from-peak, acceleration. This is the
   strongest family measured: permutation importance on the California frozen holdout gives
   `b_max90` **+0.0547**, `b_z30` **+0.0292**, `b_log_last` **+0.0129** — and every external feature
   ≈ 0.0000.
2. **Multi-site pooled training with scale-invariant features** — the single biggest measured gain.
   Train across piers, but express **every chlorophyll feature in units of that site-month's own
   p90**. Measured: **AUC 0.8987 → 0.9560**, ΔAUC **+0.0574 [+0.0291,+0.0879]**, PR-AUC
   **0.7031 → 0.8062**. Attributed: pooling alone (unnormalised) 0.9248; pooling + normalisation
   0.9560 — the normalisation is worth another +0.031.
3. **Continuous in-situ cadence, daily or better** (intake fluorometer / turbidity). Cadence is the
   **binding constraint**, not geography: cross-station pooling works (Europe 0.829 v persistence
   0.728, beating the null on 74 of 85 stations) while cross-continent transfer fails (0.683 v
   0.710), and the reason is that daily series exist only where a dedicated sensor exists — REPHY's
   median sampling gap is **14 days**. *A 7-day warning cannot be built from a 14-day series.*
4. **Alongshore wind stress → Bakun cross-shore Ekman transport → cumulative 3/7/14/30 days**, on the
   **shelf** box. Weak but real and correctly signed: **+0.0091 AUC** at daily resolution, and
   Spearman(onset, cumulative upwelling) peaks at **+0.089 at a 14-day lag** — the published
   mechanism. It is a supporting feature, never the workhorse, and it is invisible at weekly cadence
   (−0.019 there, which is a measurement of the data, not of the physics).
5. **Nothing else.** Satellite raw +0.001, satellite derived −0.012, physics −0.018, nutrients
   −0.049, meteorology −0.009 — every external source measured at or below zero when added to a
   site's own record.

### A3 · Model
**Gradient-boosted trees on tabular features** (HistGradientBoosting). Not deep learning: the entire
labelled corpus is 176 bloom days (Tampa) and 78 holdout positives (California). This project has
already produced the memorisation failure that predicts — in-sample AUC 1.00 against holdout 0.56.
Deep learning earns its place at Stage C, when labels exist at scale.

### A4 · Validation — two views must agree
Frozen time holdout **+ blocked time CV inside the train period + paired bootstrap CI**, and the AUC
noise floor stated up front (SE ≈ 0.057 on 78 positives, so a "+0.01 gain" is nothing).

**A gain that appears on the holdout and reverses on the inner CV is a contradiction, not an
improvement.** Measured example: the long-memory family scored **+0.0269 [+0.0099,+0.0455]** on the
holdout and **−0.0246 [−0.0381,−0.0112]** on the paired inner CV — same magnitude, opposite
directions, both CIs excluding zero. Rejected. Multi-site pooling earned its place by winning **both
views and both labellings** (inner CV 0.8343 → 0.9048; independent per-site labelling 0.8360 → 0.9190).

### A5 · Decision
- **Platt calibration on train-only out-of-fold predictions** (monotone — a calibration that moves
  AUC is broken).
- **Threshold from the cost ratio: p\* = 1/(1+R).** At R = 10 → 0.09. This makes the operating point
  decision-theoretic rather than a tuned knob.
- Measured at that point: champion **P .738 / R .615** (65 alerts) vs the pooled model
  **P .728 / R .756** (81 alerts) — **same precision, +14 points of recall**. For a plant with a 10:1
  cost ratio, that is the gain that matters.

### A6 · Output
**Probability + lead time → the plant's response ladder.** Measured: median lead **10 days** on
majors (range 2–30), 10 of 10 majors, 2 of 2 medium, 12 of 12 periods — **already saturated**, so
this is a ceiling to defend rather than a number to improve. Survival/time-to-event is the natural
upgrade: a hazard delivers the probability and the lead time together.

---

## Stage B — the movement layer (separate product, for a **visible** bloom)

1. **Initial condition — a satellite patch mask.** This is satellite's one legitimate role. Not
   detection: same-day satellite-only detection measured **0.651 AUC** (PR-AUC 0.197), decaying to
   **0.584 at 7 days**, with only **21%** of box pixels valid on an average day in Case-2 turbid
   water.
2. **Forcing — consumed, not built.** CMEMS currents (assimilated, free, credentials already held) +
   wind (Ekman / windage) + tides + bathymetry. A regional ROMS-class model is a research programme;
   and a **skill-assessed ROMS hindcast for the Arabian Gulf and Sea of Oman already exists** to
   consume instead.
3. **Engine — Lagrangian particle tracking.** OpenDrift or Parcels: release particles in the patch,
   advect with currents + wind + a diffusion term, report a probability cone over 1–5 days. This is
   the operational standard: **NOAA's Lake Erie HAB Tracker** (5-day, satellite-initialised) and the
   **CMEMS HAB-RISK** service both work exactly this way.
4. **Honest scope.** A 9 km global grid cannot resolve harbour-scale (~1 km) transport, so the cone
   is **regional** and valid only for a large surface expression. Ground truth is **drifters / ADCP**
   — the one dataset this project does not have and cannot fabricate.
5. **Why it stays separate.** Onset risk needs none of this: it is at **0.941 v 0.824 persistence**
   at Tampa without any hydrodynamic model. Keeping the products apart is what prevents promising a
   trajectory while only a probability is proven — a mistake this project has already documented and
   retracted.

---

## Stage C — what actually raises the ceiling

The ceiling is set by **label cadence and label type**, not by model architecture. In order:

1. **Ask the plant for what it already logs** — turbidity, SDI, CIP, dosing. **No new hardware**;
   the data ask needs no capital, and this is the cheapest real gain available.
2. **A fluorometer at the intake** → continuous chlorophyll → removes the cadence wall that makes
   wind invisible.
3. **An IFCB (Imaging FlowCytobot)** — or **eDNA as a confirmation channel** (≈$250/sample, lab
   turnaround, presence not viability unless PMA-treated). IFCB is the one instrument that fixes
   **cadence and label type together**: species-level counts at high frequency. NOAA is
   transitioning it into operations, so it is a credible ask rather than an exotic one.
4. **Only now does deep learning earn its place** — CNN species classification on IFCB images,
   ConvLSTM/segmentation on imagery. All of it data-hungry; none of it usable at 176 bloom days.

---

## Do not
- Fuse the layers into one model — measured at or below zero.
- Buy a bigger model for the same labels.
- Build a regional hydrodynamic model instead of consuming one.
- Ship satellite-only detection at plant scale (0.651, 0.584 at 7 days).
- Predict movement from weekly grab samples.
- Quote a holdout gain that the inner CV reverses.

## Falsifiable summary
**If you want better numbers, add a daily species-level sensor — do not add a bigger model.**
Cadence and label type set the ceiling; architecture does not. That claim is testable, and this
project's own measurements are what make it: every architectural upgrade measured at or near zero,
while the two data-side changes (pooling across sites, and a species-count label) each produced real,
multi-view-validated gains.
