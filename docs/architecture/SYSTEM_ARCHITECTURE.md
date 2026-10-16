# BloomShield v4 — System Architecture
## Three tiers, one brain, and an explicit build/buy line

**Date:** Oct 10, 2026 · **Status:** v4.9 (Oct 13, 2026) · **Lineage:** v3 `architecture/MITIGATION_REDESIGN.md`

---

## 1. The system on one page

```
 ┌──────────── TIER 0 — INPUTS (buy/consume, free where possible) ─────────────┐
 │  FORECAST (consumed, NOT ours): HAB/intake-quality forecasts 24-72 h out   │
 │     - Gulf commodity: 35-buoy network + satellite->drone->buoy->lab (E25/E26);│
 │       SWCC / ACWA / TAQA already run AI intake models (E27). Consumed as a │
 │       signal: {lead time, P(bloom reaches intake), confidence}.            │
 │  Copernicus / CMEMS: chlorophyll-a, SST, currents, HAB products            │
 │  Plant records: production, dosing logs, CIP log, SDI/TMP, energy, tariff  │
 │  Optional in-situ: turbidity, fluorescence-EEM, UV254 (TEP surrogates)     │
 └──────────────────────────────────┬─────────────────────────────────────────┘
                                    ▼
 ┌──────────── TIER 1 — INTELLIGENCE (the brain: THIS is BloomShield) ────────┐
 │  0. Forecast ingest    : normalise -> {lead time, P, confidence}           │
 │  1. Exposure engine    : bloom load index L(d) per intake, with confidence │
 │  2. FCI model          : bloom -> money, per response (C_hit, C_mit, C_fa) │
 │  3. Decision layer     : ACT-vs-WAIT   p* = 1/(1+R),                       │
 │                          R = (C_hit - C_mit)/C_fa, applied per action      │
 │  4. Response planner   : which mode, when, at what dose (hysteresis)       │
 │  5. Evidence recorder  : what happened, what it cost, what was recommended │
 └──────────────────────────────────┬─────────────────────────────────────────┘
                                    ▼
 ┌──────────── TIER 2 — ACTUATION (mostly existing plant kit; we sequence it) ┐
 │  A. Depth-selective intake / adjustable draw        (avoid)                │
 │  B. Gentle coagulation + DAF, low shear, NO OXIDANT (capture)             │
 │  C. UF + in-line coagulation backup                 (polish)              │
 │  D. Throttle / pause                               (last resort)          │
 └───────────────────────────────────────────────────────────────────────────┘
```

**Our IP and our build is Tier 1.** Tier 0 is consumed (mostly free). Tier 2 already exists in
most plants as kit we sequence; where it does not exist, we recommend and integrate — we do not
manufacture.

**The build/buy boundary, stated plainly.** **Our measured layer is the onset model: a
HistGradientBoosting classifier on ONE pier's daily chlorophyll + temperature — 73.9% precision
at 61.5% recall, ROC-AUC 0.899, PR-AUC 0.703 on a 572-day unseen holdout; 10 of 10 majors (peak ≥35 µg/L)
caught with a median first warning of **10 days** (range 2–30), DISPATCH (CUSUM) precision 73%, one sudden-onset
major missed; no threshold beats 73.9% precision at ≥61.5% recall** — the earlier ~79% ceiling assumed a 17% base rate (source of truth: `machine learning/`). That is a
*risk/onset* prediction from the site's own measured record. The third-party **day-level event
forecast** is a separate thing — an *input we consume*. Bloom and intake-quality forecasting is
*already a Gulf commodity*: Saudi Arabia runs a 35-buoy monitoring network across ~3,500 km of
coast (E25) inside a satellite→drone→buoy→lab stack (E26), and SWCC, ACWA Power and TAQA already
run AI intake-quality models that predict blooms **24–72 h ahead** (E27). We do not compete with
that; we take its output — a probability, a lead time and a confidence — as one more Tier 0
feed alongside satellite chl-a and the plant historian. Nothing of ours is validated on Saudi
water yet.

**What BloomShield adds is the response decision.** A raw forecast does not tell a plant
manager what to *do*, when to *start*, at *what* cost, or whether acting is worth it. The
Tier 1 **decision layer** answers exactly that: given `p = P(bloom reaches the intake within
the lead time)`, the cost of acting and being wrong (`C_fa`) and the cost of being caught
(`C_hit` vs `C_mit`), it decides **ACT vs WAIT** per action and drives forecast-aware adaptive
pretreatment. That decision — and the FCI engine that prices both sides of it — is the
product. There is **no forecast-accuracy claim anywhere in this system** (see §3, rule 7).

**What the sensors are, measured (added v4.10).** The load-bearing input is the **intake
fluorometer + thermistor** — the same one-pier daily chlorophyll + temperature package the champion
onset model runs on (`machine learning/`); it is what makes the onset signal predictable (California
pier lag-1 autocorrelation 0.83). A **land mask is mandatory** on every satellite detector (unmasked
land pixels averaged 21.9 µg/L vs 0.21 at sea, and the Gulf box is 31% land). The **free-sensor
sweep is closed**: wind, precipitation, Kd490, SPM and SMOS salinity were each tested and rejected
(wind: 4-pier replication mean +0.0025 AUC, 2/4 sites; Kd490 p=0.702; SPM p=0.647; SMOS
all-NaN at the coast) — no architecture or test doc may add them as inputs (see
`machine learning/planning/ML_PLAN.md` §3). Sensors fail **channel-by-channel and silently**
(Newport's chlorophyll channel has been blank since 2026-08-11 while its thermistor reports
normally), so sensor **redundancy + channel monitoring** is a hard requirement, not a nice-to-have.
Label truth in California comes from **CalHABMAP** (`HABs-NewportBeachPier`, same ERDDAP, weekly
since ~2008): species-level cell counts + particulate domoic acid at our own pier — the real
binary label (`machine learning/data_sources/CALHABMAP_SPECIES_TRUTH.md`). No equivalent cell-count
series exists for Saudi water; the weekly microscopy protocol is what a pilot must create. (The
named "NOAA HABSOOS" does not exist; the real NOAA system is **HABSOS**, a Gulf-of-America
observing system, not a California per-site fluorescence label.)


---

## 2. Build / buy / integrate line (be explicit with a plant manager)

| Component | Build | Buy/free | Integrate |
|---|---|---|---|
| Satellite/CMEMS ingestion | pipeline + normalisation | data itself (open) | — |
| **Forecast ingestion + alert layer** | **us** (normalise, alert) | the forecast itself (E25/E27) | plant's existing forecast feed |
| Exposure engine (bloom load index) | **us** | — | plant observations as ground truth |
| FCI model (prices both sides: hit vs false alarm) | **us** | — | plant cost inputs |
| **Decision layer (ACT/WAIT, per action)** | **us** | — | plant cost + risk-tolerance inputs |
| Response planner + guardrails | **us** | — | plant SOPs and interlocks |
| Dashboard / retrospective report | **us** | charting libs (OSS) | plant historian/OPC-UA if read-only |
| Surrogate sensors (turbidity, fluorescence) | — | commercial hardware | plant plumbing, if wanted |
| DAF / UF / intake hardware | — | plant's existing train | plant engineering sign-off |

**Non-negotiable safety boundary:** in v4 the system produces **recommendations and setpoint
proposals**. Automatic write-back to plant control is a later phase requiring the plant's own
safety case, interlocks and commissioning. Do not demo otherwise.

---

## 3. Data flow in detail

```
 [FORECAST feed]  ─┐   {lead time, P(reach intake), confidence}
 [Satellite/CMEMS] ├─►  INGEST ─►  NORMALISE ─┬─► FORECAST INGEST ─► alert  e.g. "8 h, P=62%"
 [Plant obs/logs] ─┘                          └─► EXPOSURE ENGINE ─► L(d) + confidence
 [In-situ: intake chlorophyll-a + temperature — the load-bearing, measured inputs]
 [TEP surrogates: fluorescence-EEM, UV254, turbidity, chlorophyll-a -> NEVER a "TEP sensor"]
 [Satellite: LAND MASK MANDATORY before any box-mean or detector; chl = display/context, never a model input]
                                                     │
                                                     ▼
                                   FCI MODEL ──► C_hit, C_mit, C_fa per candidate response
                                                     │
                                                     ▼
                    DECISION LAYER ──► ACT or WAIT  (p vs p* = 1/(1+R), per action)
                                                     │   + hysteresis / anti-churn (`CONTROLLER_SPEC.md` §3d)
                                                     ▼
                    PLANNER ──► LEAD-TIME pre-positioning AND/OR chosen mode + dose + timing
                                                     │
                            ┌────────────────────────┴───────────────────────┐
                            ▼                                                ▼
                    OPERATOR DASHBOARD                            EVIDENCE LOG (immutable)
                    (advice + rationale + P/p*)                   → logged OUTCOME per decision
                            │                                     → retrospective calibration (P0)
                            ▼
                    PLANT CONTROL (human-in-the-loop in v4;
                    write-back only after the plant's safety case)
```

**Design rules**
1. **Advice is explainable:** every recommendation shows the FCI terms that produced it.
2. **No oxidant path:** the planner has no branch that increases oxidant dose to lyse cells;
   the only growth in oxidant allowed is an explicitly logged, human-approved deviation.
3. **Replayable:** any past date can be replayed to reproduce the recommendation, which is what
   makes the retrospective audit-proof.
4. **Degrades safely:** if inputs are stale or missing, the planner outputs `HOLD` and the
   baseline response continues; nothing is recommended on absent data.
5. **Data minimisation:** derived aggregates leave the plant; raw historian exports do not.
6. **Two probability sources, and we say which.** The alert's `p` may come from (a) **our own
   measured onset model** — HistGradientBoosting on one pier's daily chlorophyll + temperature,
   73.9% precision @ 61.5% recall, ROC-AUC 0.899 on a 572-day unseen holdout, 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium,
   first warning median **10 days** (range 2–30) (`machine learning/`) — or (b) a
   third-party **event forecast** we consume (lead time + probability + confidence). If a feed is
   absent, stale or ungraded, the alert layer degrades to the plant's own observations and says so;
   the decision layer still runs on whatever `p` the surrogates and historian support. The onset
   model is measured on **California** data only — **nothing is validated on Saudi water yet** —
   and it is deployed at the same `p* ≈ 9%` cost threshold used below.
7. **No third-party forecast-accuracy claim.** BloomShield publishes no *marine-HAB event-forecast*
   skill number for any consumed feed — we hold no verified figure. The ledger's forecast entries
   are graded **B/C** and marked "re-verify before quoting" (E13, E27). The skill we *do* claim is
   our own onset model's measured holdout result (73.9% / 0.899, above); the product's claim is the
   *response decision*, never a consumed forecast's hit rate.
8. **Outcome logging closes the loop.** Every ACT/WAIT decision stores the `p` used, the `p*`
   applied, the action taken and the observed outcome, so the decision rule can be
   **retrospectively re-calibrated against real plant records** — the only calibration that
   counts as evidence (`FCI_MODEL.md` §7).
9. **The threshold is conditional and modelled.** The decision layer applies `p > p* = 1/(1+R)`
   with `R = (C_hit − C_mit)/C_fa`; because `R` is a *ratio*, an equal error in both costs cancels,
   so the 'act at ~10%' headline holds **only while R ≥ 9** (at R = 2.5 the same rule says **WAIT**
   on a 10% signal, p* = 28.6%). `R = 10`, `p* ≈ 9%` are **MODELLED** (SIMULATED) defaults, never
   measured — no plant data exists to calibrate them. The layer is **advisory** (human-in-the-loop)
   and does not control the fouling load.

---

## 4. Technology stack (all buildable by a 4-person CS team)

| Layer | Choice | Why |
|---|---|---|
| Ingestion | Python (xarray/cfgrib for CMEMS, pandas for plant CSVs) | Standard, free |
| Onset model (measured) | HistGradientBoosting on ONE pier's daily chlorophyll + temperature — 73.9% precision @ 61.5% recall, ROC-AUC 0.899, PR-AUC 0.703 (572-day unseen holdout); 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, first warning median 10 d (range 2–30), DISPATCH 73%; no threshold beats 73.9% at ≥61.5% recall | The host training/demo layer (`machine learning/`); it has already beaten the rule, which stays only as the explainable fallback |
| Exposure engine (FCI load index) | Rule-based index from chl-a anomaly + turbidity, with a documented mapping | Explainable to an operator for relaxing `L(d)` into the FCI/response layer |
| FCI model | Python, closed-form terms + Monte-Carlo bands | Auditable arithmetic, not a black box |
| Planner | Deterministic state machine (`CONTROLLER_SPEC.md`) | Testable; no ML in the safety path |
| Replay/evidence | Append-only event log (SQLite/Parquet) | Retrospective reports must reproduce exactly |
| Dashboard/demo | Next.js web app (the existing BloomShield frontend lineage) | Already built and hireable-looking |
| Package/deploy | Docker on a small VPS; on-prem option for a plant pilot | Data-governance friendly |

**Deliberate non-choices:** no planet-scale ML training in v4 (compute and data are not there),
no SCADA write-back, no hardware.

---

## 5. Interfaces (what a plant actually has to give us)

| Interface | Direction | Format | Effort for the plant |
|---|---|---|---|
| Production & capacity | read | CSV/Excel export | minutes |
| Dosing & CIP logs | read | CSV/Excel export | minutes |
| Turbidity/SDI/chl-a | read | CSV export, daily | minutes |
| Energy (specific) | read | monthly report | easy |
| Historian feed (optional) | read-only | OPC-UA/REST | weeks — only for the paid pilot |
| Recommendation delivery | write | dashboard/email + daily PDF | none initially |

The pilot is deliberately designed to start with **exports, not integrations** — the cheapest
possible ask for the first plant and the fastest path to the retrospective.

---

## 6. Failure modes and responses

| Failure | System behaviour | Operator experience |
|---|---|---|
| In-situ chlorophyll channel fails silently | channel-level QC flags it; the alert downgrades to a degraded-confidence state; the live temperature channel keeps the model running | sees which channel died (e.g. Newport chlorophyll blank since 2026-08-11 while temp still reports) |
| Satellite product used without a land mask | detector refuses to run on unmasked land-adjacent pixels | never sees a "bloom" over a reservoir; the Gulf box is 31% land |
| Satellite data gap / cloud cover | confidence drops; planner holds last known state and says so | sees a stale-data banner |
| Plant records delayed | FCI marked PARTIAL; no savings claims | sees missing-terms list |
| Surrogate sensor drift | cross-check against lab/records; if inconsistent, disable that input | sees degraded-confidence badge |
| Model input out of range | clamp and log; never extrapolate silently | sees an out-of-range notice |
| Recommendation contradicts plant SOP | SOP wins; conflict logged and reported | learns where our logic and theirs differ — useful feedback |
