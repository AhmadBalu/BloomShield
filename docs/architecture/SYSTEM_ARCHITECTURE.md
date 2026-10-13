# BloomShield v4 — System Architecture
## Three tiers, one brain, and an explicit build/buy line

**Date:** Oct 10, 2026 · **Status:** v4.7 (Oct 13, 2026) · **Lineage:** v3 `architecture/MITIGATION_REDESIGN.md`

> **v4.7 note (photo-based bloom identification).** A **detection layer** is added as a Tier 0
> input and a Tier 1 consumer: community/fisher photo reports → image classifier → taxon call
> `{bloom / no-bloom; buoyant dinoflagellate, diatom, cyanobacteria}`, tagged **UNVALIDATED**.
> It supplies the species axis the concentration signals lack. It is a **design proposal — NOT
> built** (grade **D**, ledger E53); see `architecture/DETECTION_LAYER.md`. It adds nothing to
> the treatment path and is not a TEP sensor or a cell count.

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
 │  Photo reports (design proposal — NOT built, grade D): phone photo ->      │
 │     image classifier -> taxon call {bloom / no-bloom; buoyant dino,        │
 │     diatom, cyanobacteria} tagged UNVALIDATED (E53); species input.        │
 └──────────────────────────────────┬─────────────────────────────────────────┘
                                    ▼
 ┌──────────── TIER 1 — INTELLIGENCE (the brain: THIS is BloomShield) ────────┐
 │  0. Forecast ingest    : normalise -> {lead time, P, confidence}           │
 │  1. Exposure engine    : bloom load index L(d) per intake, with confidence │
 │  2. FCI model          : bloom -> money, per response (C_hit, C_mit, C_fa) │
 │  3. Decision layer     : ACT-vs-WAIT   p* = 1/(1+R),                       │
 │                          R = (C_hit - C_mit)/C_fa, applied per action      │
 │  4. Response planner   : which mode, when, at what dose (hysteresis)       │
 │     .. species input from photo reports: taxon call UNVALIDATED (E53, D)   │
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

**The build/buy boundary, stated plainly.** **Day-level event prediction is an input we consume; the RISK prediction is ours, measured — not a
capability we sell.** Bloom and intake-quality forecasting is *already a Gulf commodity*:
Saudi Arabia runs a 35-buoy monitoring network across ~3,500 km of coast (E25) inside a
satellite→drone→buoy→lab stack (E26), and SWCC, ACWA Power and TAQA already run AI
intake-quality models that predict blooms **24–72 h ahead** (E27). We do not compete with
that; we take its output — a probability, a lead time and a confidence — as one more Tier 0
feed alongside satellite chl-a and the plant historian.

**What BloomShield adds is the response decision.** A raw forecast does not tell a plant
manager what to *do*, when to *start*, at *what* cost, or whether acting is worth it. The
Tier 1 **decision layer** answers exactly that: given `p = P(bloom reaches the intake within
the lead time)`, the cost of acting and being wrong (`C_fa`) and the cost of being caught
(`C_hit` vs `C_mit`), it decides **ACT vs WAIT** per action and drives forecast-aware adaptive
pretreatment. That decision — and the FCI engine that prices both sides of it — is the
product. There is **no forecast-accuracy claim anywhere in this system** (see §3, rule 7).

**The detection layer — photo-based bloom identification (community / fisher reporting + image
classification). Design proposal, NOT built.** A Tier 0 input feeds a Tier 1 consumer: a phone
photo (with coarse location and timestamp) from a fisher, boat crew, intake operator or coastal
resident goes to an image classifier that returns a **taxon call** —
`bloom / no-bloom`, and among blooms `buoyant dinoflagellate` / `diatom` / `cyanobacteria` —
with a confidence and a `provenance = UNVALIDATED` tag. It exists because the concentration
signals (satellite chl-a, buoyancy chemistry) return a *number*, not a **species**, and the
species is what decides which of the five responses is right; the photo covers area no fixed
buoy reaches and needs no capital equipment. The call biases **which** lever the response
planner proposes and supplies labelled bloom events back to the risk layer. Full design,
output schema, corroboration gate, human-in-the-loop rule, failure modes and validation plan:
**`architecture/DETECTION_LAYER.md`**. It is **grade D**, of our own design; it adds nothing to
the treatment path, it is not a TEP sensor or a cell count, and it is never a substitute for the
plant's lab confirmation or its toxin monitoring. No accuracy figure of ours is quoted.

---

## 2. Build / buy / integrate line (be explicit with a plant manager)

| Component | Build | Buy/free | Integrate |
|---|---|---|---|
| Satellite/CMEMS ingestion | pipeline + normalisation | data itself (open) | — |
| **Forecast ingestion + alert layer** | **us** (normalise, alert) | the forecast itself (E25/E27) | plant's existing forecast feed |
| Exposure engine (bloom load index) | **us** | — | plant observations as ground truth |
| **Detection layer (photo → taxon call)** — *design proposal, NOT built* (E53) | **us** (classifier + ingest) | open image-classification frameworks | community reporters' photos; plant lab sample for corroboration |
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
 [In-situ surrogates: fluorescence-EEM, UV254, turbidity, chlorophyll-a -> TEP SURROGATES, NEVER "TEP sensor"]
 [Photo reports (community/fisher) -> image classifier -> taxon call {UNVALIDATED, E53, NOT built}]
        │ (species axis — biases WHICH response; corroborated before any irreversible action, rule 10)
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
6. **Prediction is an input, not a claim.** The forecast layer consumes a third-party signal
   (lead time + probability + confidence). If that feed is absent, stale or ungraded, the alert
   layer degrades to the plant's own observations and says so; the decision layer still runs on
   whatever `p` the surrogates and historian support.
7. **No forecast-accuracy claim.** BloomShield publishes no HAB-forecast skill number — we hold
   no verified marine-HAB skill figure. The ledger's forecast entries are graded **B/C** and
   marked "re-verify before quoting" (E13, E27); the product's claim is on the *response
   decision*, never on the forecast's hit rate.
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
10. **The detection layer is unvalidated by construction.** A photo taxon call carries
    `provenance = UNVALIDATED` and is **advisory**. It may bias a cheap, reversible action but
    may not drive an irreversible one (throttle/shutdown) unless corroborated by a plant lab
    sample or a second independent signal; below its pre-registered accuracy floor its output is
    **discarded for response selection** and degrades to a generic bloom-reported flag
    (`architecture/DETECTION_LAYER.md` §6, §10). It is never a lab confirmation and never a
    substitute for the plant's toxin monitoring.

---

## 4. Technology stack (all buildable by a 4-person CS team)

| Layer | Choice | Why |
|---|---|---|
| Ingestion | Python (xarray/cfgrib for CMEMS, pandas for plant CSVs) | Standard, free |
| Exposure engine | Rule-based index from chl-a anomaly + turbidity, with a documented mapping | Explainable to an operator; ML only if it beats the rule |
| FCI model | Python, closed-form terms + Monte-Carlo bands | Auditable arithmetic, not a black box |
| Planner | Deterministic state machine (`CONTROLLER_SPEC.md`) | Testable; no ML in the safety path |
| Detection layer (image classification) | open framework, on a labelled set that does **not** exist yet | **design proposal, NOT built** (E53) — advisory, unvalidated, never in the safety path |
| Replay/evidence | Append-only event log (SQLite/Parquet) | Retrospective reports must reproduce exactly |
| Dashboard/demo | Next.js web app (the existing BloomShield frontend lineage) | Already built and hireable-looking |
| Package/deploy | Docker on a small VPS; on-prem option for a plant pilot | Data-governance friendly |

**Deliberate non-choices:** no planet-scale ML training in v4 (compute and data are not there),
**no trained bloom classifier in v4** (no labelled set exists — `architecture/DETECTION_LAYER.md`
§10), no SCADA write-back, no hardware.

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
| Community photo reports *(detection layer — design proposal, not built, E53)* | read | phone photo + coarse location + timestamp | none — a phone and a shoreline |

The pilot is deliberately designed to start with **exports, not integrations** — the cheapest
possible ask for the first plant and the fastest path to the retrospective.

---

## 6. Failure modes and responses

| Failure | System behaviour | Operator experience |
|---|---|---|
| Satellite data gap / cloud cover | confidence drops; planner holds last known state and says so | sees a stale-data banner |
| Plant records delayed | FCI marked PARTIAL; no savings claims | sees missing-terms list |
| Surrogate sensor drift | cross-check against lab/records; if inconsistent, disable that input | sees degraded-confidence badge |
| Model input out of range | clamp and log; never extrapolate silently | sees an out-of-range notice |
| Recommendation contradicts plant SOP | SOP wins; conflict logged and reported | learns where our logic and theirs differ — useful feedback |
| Photo taxon call wrong / below its accuracy floor | corroboration gate holds it at `UNVALIDATED`; below the floor it is discarded for selection and kept only as a "bloom reported" flag | sees a report, not a taxon-driven recommendation |
| Photo report confirms a toxigenic taxon | plant's own **toxin protocol** fires; the call never replaces it | sees the plant protocol, with the report as an additional signal |
