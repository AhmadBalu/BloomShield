# BloomShield v4 — Test & Validation Plan
## Bench-free validation: what we can prove, in what order, and with what acceptance criteria

**Date:** Oct 10, 2026 · **Status:** v4.5 (Oct 12, 2026) · **Companion:** `../feasibility/RETROSPECTIVE_PROTOCOL.md`

---

## 1. What changed from v2/v3 and why

v2 planned a **bench rig** (Chamber Gate) to measure a hardware treatment concept. That line of
work was retired — the project proposes no physical treatment device (E15, a scope rule) — so the
bench lost its purpose. v4 therefore validates **software behaviour and economic claims**, in four
layers, none of which needs a lab.

| Layer | What it validates | Needs a plant? |
|---|---|---|
| L1 Unit | Arithmetic, logic, guardrails | No |
| L2 Property/fuzz | Invariants hold across the whole input space | No |
| L3 Replay | Pipeline behaves sensibly on real historical events | No (public data) |
| L4 Retrospective | The claim is true for a real plant | **Yes (G1)** |
| L5 Pilot | The recommendation changes outcomes in operations | Yes (post-hackathon) |

The **forecast alert** and the **decision layer** are validated inside L1–L3: the alert's
completeness and the threshold arithmetic are unit/property tests (§3b), and the act/wait behaviour
is exercised on the replay series. None of this needs a plant — it is the cheapest evidence we hold.

---

## 2. L1 — Unit tests

| ID | Test | Acceptance |
|---|---|---|
| U1 | Each FCI term reproduces a hand-calculated value from a fixture record set | exact match to ±0.5% |
| U2 | Attribution α correctly scales the output and appears in the report | present in every artefact |
| U3 | Provenance tags (`OBSERVED`/`PARTIAL`/`SIMULATED`) cannot be absent | render test fails without a tag |
| U4 | Error band: Monte-Carlo output is monotone and brackets the point estimate | P10 ≤ P50 ≤ P90 always |
| U5 | CIP / chemical / energy terms handle missing data without imputation | explicit `MISSING` propagates |

## 3. L2 — Property tests (guardrails)

| ID | Property | Acceptance |
|---|---|---|
| P1 | **No oxidant increase for cell control** across all states/loads/configurations (G-a) | exhaustive sweep passes; only human override can exceed baseline |
| P2 | Mode availability respected (G-b) | plan never emits an unavailable mode |
| P3 | Stale input ⇒ `HOLD` (G-c) | no action emitted on data older than threshold |
| P4 | Hysteresis prevents oscillation | state changes ≤ 1 per 12 h under a noisy synthetic series |
| P5 | Every transition logged with inputs and rationale (G-d, G-e) | round-trip replay reproduces the decision exactly |
| P6 | Dosing clamped to design envelope (G-g) | no output outside plant-provided min/max |
| P7 | No write path to plant control in the shipped build (G-f) | static check + runtime assertion |

## 3b. L2b — decision-layer & forecast-alert acceptance tests

The forecast-aware framing adds two behaviours to validate. These run in simulation, before any
plant data exists (they are the tests behind kill criteria K6 and K7).

| ID | Test | Acceptance |
|---|---|---|
| D1 | **Threshold moves with the costs** — sweep `C_fa` up, then `C_hit` up | Raising `C_fa` raises `p\*`; raising `C_hit` lowers `p\*`; direction is monotone and `p\* = 1/(1+R)` holds to ±0.5% against a hand-calculated value |
| D2 | **No churn on noisy probability updates** | Under a noisy synthetic p-series, act/wait flips ≤ 1 per 12 h (hysteresis, cf. P4) |
| D3 | **Reproducibility from stated inputs** | Same p and same costs ⇒ byte-identical decision and rationale; every modelled figure regenerates from its stated inputs |
| F1 | **Alert completeness** | No alert renders without a lead time, a probability, and a provenance/confidence tag |
| F2 | **Stale feed ⇒ HOLD** | An alert on data older than `max_age` is suppressed (extends P3/G-c) |
| F3 | **Surrogate-only inputs** | Static + runtime check: no code path ingests a "TEP sensor" reading; TEP enters only as a **modelled** load driven by chl-a / turbidity / UV254 / fluorescence |

**Worked default used by D1/D3:** `C_hit − C_mit = 250,000 SAR`, `C_fa = 25,000 SAR` ⇒ `R = 10`,
`p\* ≈ 9%` (labelled ESTIMATED — see `../feasibility/FEASIBILITY.md` §4.3).

**Validity condition for D1/D3:** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal error in both
costs cancels — the `p\* ≈ 9%` default holds **only while R ≥ 9** (at R = 2.5 the same rule says
**WAIT** on a 10% signal, p\* = 28.6%). Every threshold is **MODELLED** (ESTIMATED), not measured.
The layer under test is **advisory** (human-in-the-loop) and does not control the fouling load.

### 3c. L2c — measured-model & input-integrity acceptance tests (added v4.10)

These lock the frozen champion and the input rules the ML work measured. Source of truth for the
numbers: `machine learning/`.

| ID | Test | Acceptance |
|---|---|---|
| M1 | **Frozen champion reproduces its holdout numbers** | Re-executing the frozen pipeline on the 572-day unseen holdout returns **precision 69.4% @ recall 55.8%, ROC-AUC 0.887, PR-AUC 0.557** (±0.5 pt); **6 of 8 majors flagged at the never-miss tier** (7 of 8 with the ramp tier); **DISPATCH (CUSUM) 73%**; M2 (sudden onset) the only true miss |
| M2 | **Land mask is enforced before any box-mean or detector** | With the coastline mask disabled the test asserts the detector is **refused**, not silently run (unmasked land pixels averaged **21.9 µg/L** vs **0.21** at sea; the Gulf box is **31% land**) |
| M3 | **Channel-level failure ⇒ degrade, never assume a live feed** | A chlorophyll channel that returns blank while temperature is live (the Newport **2026-08-11** case) raises a channel-death alarm and downgrades the alert; any code path that assumes a **continuously available chlorophyll feed** fails the test |
| M4 | **Rejected inputs stay out** | Static check: wind, precipitation, Kd490, SPM and SMOS salinity appear in **no** feature list (the free-sensor sweep is closed — `machine learning/planning/ML_PLAN.md` §3) |

---

## 4. L3 — Replay validation (public events)

Replay the exposure series for: **Sept 2026 eastern Mediterranean** (verified: 5 of 6 plants down,
~100 × 7 km bloom), **2008–09 Arabian Gulf** (*C. polykrikoides*, weeks–months of shutdowns), and
one synthetic Gulf series for stress.

| ID | Test | Acceptance |
|---|---|---|
| R1 | Pipeline ingests, normalises and produces `L(d)` without manual intervention | end-to-end run, no crashes |
| R2 | `L(d)` aligns with the documented event windows | event days fall in high-`L` states |
| R3 | Planner's WATCH-time sequence costs less than CRITICAL-only reaction **under the model** | difference reported with the mechanical assumption on the same page; **labelled SIMULATED** |
| R4 | Adversarial cases degrade to `HOLD`, not to a guess | pass on all four adversarial scenarios |
| R5 | Same inputs ⇒ same outputs (determinism) | byte-identical report hash across 3 runs |

## 5. L4 — Retrospective on one plant (the only evidence that counts)

Full protocol: `../feasibility/RETROSPECTIVE_PROTOCOL.md`. Pre-registered tests T1–T8 (T7/T8 calibrate the decision threshold `p\*`).
**Acceptance for calling it evidence:** at least one event replayed on real records where FCI beats
the naive baseline, with the attribution α stated and the error band reported. Anything less is
reported as a partial result — and a clean null is reported as a null.

## 6. L5 — Pilot (post-hackathon)

| Item | Definition |
|---|---|
| Baseline period | 6–12 months of plant records before the pilot |
| Intervention | Planner advice delivered to the operations team (advisory only) |
| Primary metric | Response latency (time from bloom signal to first mitigating action) |
| Secondary metrics | Chemical consumption per m³, CIP count, production retained during bloom, FCI error vs realised cost |
| Statistical caution | One plant, one season ⇒ descriptive, not causal. State this; do not claim causality from a pilot |
| Exit criteria | Either a measurable latency improvement with no increase in chemical use, or an honest null |

---

## 7. Evidence discipline (applies to every layer)

1. Every artefact carries a provenance tag; unlabelled numbers are a build bug.
2. Every quantitative claim in the deck exists in `../research/EVIDENCE_LEDGER.md` with a grade.
3. Negative and null results are written down and kept — they are the team's main defence against
   the "you're just a story" challenge.
4. Nothing is demonstrated live that has not been replayed offline three times first.

---

## 8. Test plan schedule

| Week | Layer | Deliverable |
|---|---|---|
| Oct 24–30 | L1 | FCI unit fixtures green on literature defaults |
| Oct 31–Nov 6 | L2 | Guardrail sweep green (P1–P7) |
| Oct 31–Nov 6 | L2b | Decision & alert tests green (D1–D3, F1–F3) |
| Nov 7–13 | L3 | Sept-2026 and Gulf-2008 replays produce reports |
| Nov 14–20 | L3 | Adversarial + determinism suite green |
| Nov 21–27 | L4 (if G1) | Retrospective on real records |
| Nov 28–Dec 4 | — | Freeze; regression suite green; backup video recorded |
| Post-hackathon | L5 | Pilot agreement + baseline data |
