# BloomShield v3 — Mitigation Redesign (v3.1)
## "Don't kill the bloom. Divert, capture, polish."

**Date:** Oct 9, 2026 · **Doc revision:** v3.1 — this document's own last-revised marker · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Supersedes the framing in:** TIER2_LAYERED_DESIGN.md

---

## 1. The reframe (what changed and why)

| Old objective | New objective |
|---|---|
| Remove/kill the algae | **Minimise the TEP that reaches the RO membrane** |

Because the research is now clear on two things:
1. **TEP — not the cells — is the primary RO foulant** (Meng 2020; Bar-Zeev & Passow).
2. **Killing cells RELEASES more TEP.** So the standard "kill the bloom" instinct is
   self-defeating — it protects the intake and poisons the membrane.

Therefore the mitigation is not a killer. It is a **five-option train under a control loop
that never adds lysis** — and, as of v4, a control loop that is **forecast-aware**: it consumes a
bloom forecast (lead time + probability) as an *input* and decides **when** to start, weighing the
cost of a wasted pre-dose against the cost of being caught.

> **One line:** divert the bloom, separate the cells *intact* (gently first, then
> conventionally), polish out the dissolved fraction, contain only if forced — and never dose
> an oxidant.

---

## 2. The train — the industry-standard five

*The response menu is not our invention: it is the five the industry's own reference ranks
(IOC/UNESCO–IDA Guide No. 78, Ch. 9; full page-level citations in `../research/RESPONSE_OPTIONS.md`,
ledger E30–E37). We orchestrate these five; we build only the control layer above them.*

```
0. CONTROL  ── the brain (the ONLY thing we build) — forecast-aware
   ingest: forecast {lead time, P(bloom reaches intake), confidence}
           (CONSUMED input — already a Gulf commodity: 35 buoys + satellite->drone->buoy->lab
            stack (E25/E26); SWCC/ACWA/TAQA AI intake models 24-72 h ahead (E27). Not ours.)
   sense : fluorescence-EEM + UV254 + turbidity + chlorophyll  (TEP SURROGATES — NEVER a "TEP sensor")
   decide: ACT/WAIT per action via  p > p* = 1/(1+R),  R = (C_hit - C_mit)/C_fa
           cheap reversible pre-dose fires early (~2-9%); throttle demands strong evidence (~29-50%)
   act   : intake tap · coagulant pump · DAF/GMF/UF mode · throttle
   report: surrogate TEP in->out + fouling-$ avoided + which decision, why, and its outcome
```

**Threshold validity.** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal error in both costs
cancels — the ~2–9% early-fire figure holds **only while R ≥ 9** (at R = 2.5 the same rule says
**WAIT** on a 10% signal, p* = 28.6%). Thresholds are **MODELLED** (SIMULATED), not measured — no
plant data exists to calibrate `R`. The layer is **advisory** (human-in-the-loop) and does not
control the fouling load.

**What feeds it, measured (added v4.10).** The `sense` inputs are led by the **intake
chlorophyll-a probe + thermistor** — the one-pier daily package on which the champion onset model
was measured (572-day unseen holdout: **69.4% precision @ 55.8% recall, ROC-AUC 0.887**; 6 of 8 major blooms at the never-miss tier
majors caught, first warning ~7–12 days, one sudden-onset major missed; `machine learning/`).
Satellite is the **display/context** layer with a **mandatory land mask** — it never enters the
model. The **free-sensor sweep is closed**: wind, precipitation, Kd490, SPM and SMOS salinity were
each tested and rejected, so no input list here may add them. Sensors fail **channel-by-channel and
silently** (Newport's chlorophyll channel has been blank since 2026-08-11 while its thermistor
reports normally) — hence the sensor-redundancy and channel-monitoring requirement.

```
1. AVOID      ── subsurface / beach-well intake  (STRONG FORM)          [grade A]
   draw seawater THROUGH sand/alluvium: intake AND first pretreatment.
   nearly all algae removed, >90% bacteria, biopolymers that cause organic membrane
   biofouling virtually eliminated; SWRO opex -5 to -30% (E29).
   NP: site-specific hydrogeology; capacity may be limiting.
   WEAK FORM: surface depth-selective draw — only works if the column stratifies, is
   VOID in mixed water, and motile / diel-migrating species move through the column so a
   fixed deep intake is NOT a guarantee (Ch.6 §6.6, E36).

2. SEPARATE (gently) ── coagulation + DAF  (cells + particulate TEP)
   low-dose Fe/Al at optimal pH, LOW SHEAR, NO OXIDANT; cells float out INTACT.
   HONEST NUMBER: seawater DAF practical removal is only 40-50% (as low as 40%), vs 90-99%
   freshwater; up to 99% only with optimised coagulation; full-scale seawater experience is
   "very limited" and needs ~30% more pressure or ~20% more recycle (E31).

3. SEPARATE (conventionally) ── coagulation + granular media filtration (GMF)
   "the most commonly used source water pretreatment process for SWRO desalination plants
   today" (E32). Algal removal 20-90%+; TOC 20-30% single-stage dual media, 40-60% deep
   two-stage; first stage 60-80% of solids, second >99%. UF beats dual media on algae:
   99%+ vs 74% (Gustalli et al. 2013, E32). This is the world's default SWRO pretreatment.

4. POLISH     ── coagulation + UF/MF  (the dissolved/colloidal gap)
   >99% cell removal, stabilised at 0.5-1.5 mg Fe/L in-line (E33); >80% biopolymer removal
   needs 5-10 mg Fe/L at extra cost and sludge complexity (E33).
   HONEST LIMITS: shear/pressure can damage cells and RELEASE AOM; large cells such as
   Noctiluca plug UF fibres (E33); above a chl-a baseline of ~20 ug/L a UF-only train does
   not hold, and in-line coag at 0.5 mg/L Fe3+ is what saved the dosed line (E34).

5. CONTAIN    ── throttle / stop the intake, then re-tune the train
   reduce capacity or shut down the RO at severe load; SUSPEND chlorination; consider a
   non-oxidizing biocide (e.g. DBNPA) to the RO; CIP afterwards — pH 12 alkaline for
   biofilm, ~2% citric acid for iron (E35). Lowering flux/recovery gives only minor benefit;
   optimising pretreatment is the better lever (E35).
   NOTE: suspending chlorination is paired with the plant's toxin barrier and toxin monitoring
   — never a substitute for them (ledger #11 / G-n).

REJECTED COUNTERFACTUAL ── oxidative lysis (chlorination, copper, ferrate)
   "broken cells will release AOM, causing downstream fouling. The AOM is more important in
   terms of negative impacts than the intact cells" (E30, Ch.9 §9.11 p.307). This is the
   documented standard error this project exists to avoid.
```

---

## 3. Honest novelty (what is ours vs the world's)

| Element | Status |
|---|---|
| Coagulation, DAF, UF unit ops | **Proven kit — not ours.** We orchestrate them. |
| Real-time optical TEP *surrogate* sensor | **Not novel** — fluorescence-EEM + IoT sensors exist (e.g. SpectroMarine; Saudi pilot at Jubail). We USE them. |
| Direct online TEP measurement | **Does not reliably exist** (salinity corrupts staining; online methods still need field validation). We do NOT claim it. |
| **Control logic + lysis-avoidance objective + surrogate→action mapping** | **Novel-ish, IP-clean.** This is our actual contribution. |
| Forecast ingestion (lead time + probability) | **Event forecast: consumed input.** Already a Gulf commodity (E25/E27). Our own prediction is the measured seasonal RISK model; we never claim event-forecast accuracy. |
| **Risk-and-cost decision layer (ACT/WAIT, `p*` = 1/(1+R))** | **Novel-ish, IP-clean.** Deciding *when* to pre-position vs wait, priced both ways — the response decision, not the prediction. |

**Rule we hold:** we never claim a TEP sensor, and never claim "zero TEP."

---

## 4. What we actually build & demo

| Build | Scope | Which team can do it |
|---|---|---|
| **Control cabinet** | software + surrogate sensor + dosing pump + valve relay + dashboard | **CS — fully** |
| **Bench mini-rig** | fluorescence in/out + coag jar + mini-DAF + UF cell → show surrogate TEP dropping **with no oxidant** | **CS + cheap hardware** |
| Plant train (depth tap, DAF, UF) | spec only | needs the plant |

The mini-rig is the **physical artifact** a water hackathon judge can watch act:
bloom-green in → gentler coag → cells float intact → clear out, sensor-logged.

---

## 5. Why this beats the earlier "settle-intact" version
- It targets the **actual foulant (TEP)**, not a proxy (cells).
- It **owns the gap** no incumbent does: dissolved/colloidal TEP, and the *control* of it.
- It stays **plant-scale-correct** (divert/polish a stream; don't fight m³/s).
- It is **IP-clean and CS-buildable** (control + system integration, not chemistry).
- It keeps the one true safety rule: **no oxidant → no added lysis.**

---

## 6. Risks (stated plainly)
| Risk | Severity | Mitigation |
|---|---|---|
| TEP not directly measurable → we rely on surrogates | High | validate surrogate↔fouling correlation on one plant's data |
| Dissolved-TEP polish (step 3) is the weakest link | Medium | UF+in-line-coag is proven; adsorption flagged unproven |
| Depth selection needs stratification | Medium | fall back to capture+polish in mixed water |
| Whole thing still needs one plant's data (M1 gate) | High | the intro / data request |
| Forecast feed absent / stale / ungraded | Medium | degrade to plant observations; the decision layer still runs on surrogate-supported `p`; no forecast-accuracy claim (G-k) |

**Not in the menu, and staying out:** any physical treatment device (E15 — a scope rule, not an
evidence claim); velocity caps (cannot stop algal entrainment, E36); microstrainers and cartridge
filters (foul during blooms, E36); and every oxidant route (chlorine, copper, ferrate — the
rejected counterfactual above).

---

## 7. Lineage
- Supersedes the "depth-select + gentle coag/DAF" framing in `TIER2_LAYERED_DESIGN.md`
  by adding the **GMF** stage, the **CONTAIN** option and the **surrogate-control** core.
- v4 (Oct 11, 2026): the response list is now the **industry-standard five**, aligned to
  `../research/RESPONSE_OPTIONS.md`; the control loop is **forecast-aware** and gated by the
  expected-value rule `p > p* = 1/(1+R)` (`CONTROLLER_SPEC.md` §3e).
- Companion: `../lit/LITERATURE_REVIEW.md`, `../problem/PROBLEM_STATEMENT.md`,
  `../research/RESPONSE_OPTIONS.md`.
