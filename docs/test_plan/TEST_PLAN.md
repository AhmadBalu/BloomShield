# BloomShield v4 — Test & Validation Plan
## Bench-free validation: what we can prove, in what order, and with what acceptance criteria

**Date:** Oct 10, 2026 · **Status:** v4 · **Companion:** `../feasibility/RETROSPECTIVE_PROTOCOL.md`

---

## 1. What changed from v2/v3 and why

v2 planned a **bench rig** (Chamber Gate) to measure acoustic extraction and lysis. v3 showed the
physics cannot scale (400–700 mL/min per channel ⇒ ~1,000 channels for a 1% slipstream), so the
bench lost its purpose. v4 therefore validates **software behaviour and economic claims**, in four
layers, none of which needs a lab.

| Layer | What it validates | Needs a plant? |
|---|---|---|
| L1 Unit | Arithmetic, logic, guardrails | No |
| L2 Property/fuzz | Invariants hold across the whole input space | No |
| L3 Replay | Pipeline behaves sensibly on real historical events | No (public data) |
| L4 Retrospective | The claim is true for a real plant | **Yes (G1)** |
| L5 Pilot | The recommendation changes outcomes in operations | Yes (post-hackathon) |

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

Full protocol: `../feasibility/RETROSPECTIVE_PROTOCOL.md`. Pre-registered tests T1–T6.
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
| Nov 7–13 | L3 | Sept-2026 and Gulf-2008 replays produce reports |
| Nov 14–20 | L3 | Adversarial + determinism suite green |
| Nov 21–27 | L4 (if G1) | Retrospective on real records |
| Nov 28–Dec 4 | — | Freeze; regression suite green; backup video recorded |
| Post-hackathon | L5 | Pilot agreement + baseline data |
