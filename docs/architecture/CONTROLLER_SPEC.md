# BloomShield v4 — Response Controller Specification
## States, transitions, setpoints, guardrails, and the tests that prove them

**Date:** Oct 10, 2026 · **Status:** v4 · **Companion:** `SYSTEM_ARCHITECTURE.md`, `FCI_MODEL.md`

---

## 1. Purpose

The controller turns a bloom load index `L(d)`, a **detected taxon**, and the FCI model into a
**recommendation**: which response mode, at what intensity, starting when, and with what
rationale. In v4 it is **advisory** (human-in-the-loop); the transitions, thresholds and
guardrails are identical to a future closed-loop version, which is why they are specified now.

> **v4.1:** selection is now **species-aware**. The same load index does not imply the same
> response — a buoyancy-regulating dinoflagellate and a diatom bloom are different problems
> (§3b). This is the corrected core of the product: not prediction, not hardware, but *method
> choice by species at least cost*.

---

## 2. States

| State | Trigger (bloom load index `L`) | Recommended posture | Chemical posture |
|---|---|---|---|
| `IDLE` | `L = 0` | Baseline operation; no special watch | Baseline |
| `MONITOR` | `L` rising but < 0.5, or satellite anomaly without plant confirmation | Increase sampling of surrogates; **attempt taxon ID** (imaging/flow-cytometry or lab) | Baseline |
| `WATCH` | `0.5 ≤ L < 1.5`, or bloom confirmed offshore and drifting in | **Pre-position:** confirm depth stratification; prepare coagulant dose; bias intake depth if stratified; **arm the species-selected ultrasonic program on the buoy line between the bloom and the intake** (if the taxon is ultrasonic-responsive) | Gentle pre-dose allowed |
| `WARNING` | `1.5 ≤ L < 2.5`, bloom at/near intake | **Capture mode:** gentle coagulation + DAF, low shear, no oxidant; continue depth bias | Coagulant up, oxidant flat/off |
| `CRITICAL` | `L ≥ 2.5`, turbidity/pretreatment limits breached | Capture + polish (UF in-line coagulation); consider controlled throttle | Max coagulant within design range |
| `THROTTLE` | Pretreatment limits exceeded or product quality at risk | Controlled reduction/pause of intake until load subsides | Minimal dosing |

**Transitions require persistence** (hysteresis): a state change needs the trigger held for
`T_up` (default 6 h) to advance and `T_down` (default 24 h) to retreat. This prevents
oscillation during a drifting bloom — the target is fewer, better-timed actions, not reactive churn.

---

## 3. Decision table (what makes the recommendation different from "dial it all up")

| Condition | Recommended action | Rationale shown to operator |
|---|---|---|
| Stratified column, clean layer exists, `WATCH`+ | Bias draw depth to the clean layer | Removes load with no chemical addition and no lysis |
| Well-mixed water | Skip depth bias; go to capture directly | Depth selection is void in mixed water — state it, don't pretend |
| Cells and particulate TEP dominant | Gentle coagulation + DAF, low shear | DAF proven for algal-laden water; flotation beats settling for buoyant cells |
| Dissolved/colloidal TEP residual | UF + in-line coagulation | Conventional pretreatment removes ~30% of TEP — the residual is the gap |
| Oxidant proposed by plant SOP during bloom | **Flag and log**; recommend against, with the TEP/lysis explanation | Lysis adds the foulant; escalate to human |
| Load so high that pretreatment cannot keep up | Controlled throttle, with FCI cost of throttling vs risk of breakthrough shown | Uptime is the headline cost — make the trade-off explicit |

---

## 3b. Species → method selection (v4.2 — the product)

The selector takes the **detected taxon** and returns a **ranked, priced** method list. It
refuses methods the evidence does not support for that taxon.

**Two objectives, not one.** Every recommendation is scored on **cost** *and* on **lysis risk** —
because a method that kills cells by rupturing them dumps the intracellular organic matter
(including TEP precursors) straight into the plant's feed. "Popping the algae" is the failure
mode this project exists to avoid, and it is a *risk* axis independent of *cost*.

| Taxon trait | Depth bias | Coag + DAF | UF in-line | **Ultrasonic (buoy or basin)** | Throttle |
|---|---|---|---|---|---|
| **Buoyant dinoflagellate** (*Noctiluca*, *Cochlodinium*, *K. brevis*) | ✅ if stratified | ✅ primary | ✅ for dissolved TEP | ⚠️ **plausible** — buoyancy regulators; needs the right program | last resort |
| **Diatom / non-buoyant** | ⚠️ limited | ✅ primary | ✅ | ❌ not indicated (no gas-vesicle target) | last resort |
| **Cyanobacteria** (brackish/freshwater) | ⚠️ | ⚠️ | ✅ | ✅ **strongest evidence base** | last resort |
| **Unknown taxon** | ✅ if stratified | ✅ default | ✅ | ❌ **do not select** — no evidence for an unidentified taxon | last resort |

**Lysis risk by method** (the second axis):

| Method | Lysis risk | Why |
|---|---|---|
| Depth-selective intake | **none** | removes cells physically, never touches them |
| **Low-power ultrasonic** | **none** | disrupts buoyancy (gas vesicles), does not rupture the cell (E34) |
| Coagulation + DAF | low | flotation is gentle; shear must stay low |
| UF in-line | low | physical barrier |
| **Oxidant** | **HIGH** | ruptures cells → releases TEP precursors. **Always flagged against.** |
| High-power ultrasonic | **HIGH** | cavitation lyses cells — why we specify **low power** (E34) |

The selector therefore prefers **non-lytic** methods where they are adequate, and treats
"pop the algae" as a cost *and* a risk, not just a chemistry choice.

**Ultrasonic constraints (all enforced in the planner):**
1. **Two admissible deployments:**
   - **Buoy-mounted** — retrofit onto the **35 existing smart monitoring buoys** (E25/E35).
     A moored buoy is a **fixed point**, so it is not a "flowing intake" (E33). This is the
     low-capex option because the platform already exists, is powered and telemetered.
   - **Enclosed pre-intake basin** — where residence time is controlled.
   A plant's **flowing intake channel is never** an admissible ultrasonic site (E32).
2. **Low power only** — the planner must not select a power regime capable of cavitation (E34).
3. **Species-selected program** — the planner must name the program and the taxon it targets
   (E30). "Ultrasound on" with no program is not a valid output.
4. **Program rotation** — a program may not run unchanged beyond `T_rot` (default 14 d) because
   algae develop resistance (E30).
5. **Non-target organisms** — the recommendation carries a note that ultrasonic devices have
   documented effects on fish; the operator owns that call.
6. **Open-coast efficacy is unproven** (E36) — any fleet-scale buoy deployment is labelled
   **PILOT**, never a demonstrated result.

The ultrasonic option is a **distinct mechanism** from acoustophoresis (acoustic trapping in
flowing water), which remains infeasible at plant scale (E15/E33). Do not conflate them.

---

## 4. Guardrails (hard constraints, with tests)

| # | Guardrail | Behaviour | Test |
|---|---|---|---|
| G-a | **No oxidant to lyse cells.** The planner has no branch that raises oxidant dose for cell control | Oxidant can only be increased by a human-approved deviation, which is logged as an override | `test_no_oxidant_branch`: exhaustive state × load sweep asserts oxidant setpoint never exceeds baseline without override flag |
| G-b | No mode requiring kit the plant lacks | Planner filters modes by plant configuration | `test_mode_availability` |
| G-c | No action on stale/absent data | Data older than `max_age` (default 24 h) ⇒ `HOLD` | `test_stale_input_holds` |
| G-d | Reversibility | Every transition is reversible and logged with its inputs | `test_log_roundtrip` |
| G-e | No recommendation without a rationale | Every output carries the FCI terms that produced it | `test_explainability_present` |
| G-f | Advisory-only in v4 | No write path to plant control exists in the shipped build | `test_no_writeback` |
| G-g | Dosing within design envelopes only | Clamp to plant-provided min/max, never extrapolate | `test_clamp_bounds` |
| G-h | **No ultrasonic without a named taxon and program** | Planner refuses ultrasonic for unknown taxa or without an explicit program ID | `test_ultrasonic_requires_taxon_and_program` |
| G-i | **No ultrasonic on a flowing intake** | Ultrasonic branch enabled only for plant configs declaring a **moored buoy** or an **enclosed basin** — never an intake channel | `test_ultrasonic_fixed_point_only` |
| G-j | **Program rotation** | A fixed program cannot persist beyond `T_rot` (default 14 d) | `test_ultrasonic_rotation` |
| G-k | **Low power only** | Planner rejects any ultrasonic regime capable of cavitation (lysis) | `test_ultrasonic_low_power` |
| G-l | **Non-lytic preference** | Where two methods are adequate and within cost tolerance, the lower-lysis-risk method is selected | `test_prefers_non_lytic` |

**G-a is the design rule of the whole project.** A controller that can add oxidant is a
controller that can add the foulant. **G-h/G-i/G-k are the ultrasonic honesty rails** — they
exist so the option cannot be misused as a blanket "ultrasound kills algae" claim, and so the
power regime cannot silently become a lytic one.

---

## 5. Setpoint outputs

| Output | Units | Range (example plant) | Notes |
|---|---|---|---|
| Intake depth bias | m or tap index | plant-specific | Only if a selectable draw exists |
| Coagulant dose | mg/L as Fe or Al | design min–max, e.g. 1–4 | Aligns with published bloom-mode dosing ranges |
| Flocculation shear | rpm / G-value | low-shear band | Low shear protects cell integrity |
| DAF recycle ratio | % | plant-specific | Enough for flotation, not violent |
| UF mode | on/off/in-line-coag | boolean + dose | Backup path |
| **Ultrasonic program** | program ID + taxon + schedule + **site** | enumerated | Site = `buoy` \| `basin` (**never** `intake`); low power; must name taxon; rotates ≤ `T_rot` |
| Throttle | % of design flow | 40–100 | Last resort |

---

## 6. Simulation & validation (no bench, no plant needed)

1. **Replay engine:** feed historical exposure series (Sept 2026 Israel, 2008–09 Gulf, plus a
   synthetic Gulf series) and a synthetic plant configuration through the state machine.
2. **Property tests:** hysteresis monotonicity; no oscillation above a set rate; guardrails hold
   across the full state × load × configuration space.
3. **Cost comparison:** for each replay, compute FCI under (a) baseline reaction at CRITICAL and
   (b) the planner's WATCH-time sequence. Report the difference with all assumptions visible.
4. **Adversarial cases:** satellite gap during WARNING; contradictory plant observation; SOP
   conflict; sensor drift — the controller must degrade to `HOLD`, not to a guess.

**Acceptance for the demo build:** guardrail tests green; hysteresis verified; at least one
replay where the planner's sequence costs less under the model than CRITICAL-only reaction, with
the mechanical assumption stated on the same page. **This is a simulation result — label it.**

---

## 7. What we deliberately did not specify
- Predictive control tuning (no plant model exists to tune against).
- Sensor hardware selection (plant-specific; a partner decision).
- Full safety-case documentation for write-back (belongs to the plant's own engineering
  authority, and is the phase after a successful pilot).
