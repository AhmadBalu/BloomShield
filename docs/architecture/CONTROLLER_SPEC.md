# BloomShield v4 — Response Controller Specification
## States, transitions, setpoints, guardrails, and the tests that prove them

**Date:** Oct 10, 2026 · **Status:** v4 · **Companion:** `SYSTEM_ARCHITECTURE.md`, `FCI_MODEL.md`

---

## 1. Purpose

The controller turns a bloom load index `L(d)`, a **detected taxon**, and the FCI model into a
**recommendation**: which response mode, at what intensity, starting when, and with what
rationale. In v4 it is **advisory** (human-in-the-loop); the transitions, thresholds and
guardrails are identical to a future closed-loop version, which is why they are specified now.

> **The product is the decision layer.** Selection is **species-aware**: the same load index
> does not imply the same response — a buoyancy-regulating dinoflagellate and a diatom bloom
> are different problems (§3b). Not prediction, not hardware — *method choice by species at
> least cost and least lysis risk*, using only the plant's own treatment levers.

---

## 2. States

| State | Trigger (bloom load index `L`) | Recommended posture | Chemical posture |
|---|---|---|---|
| `IDLE` | `L = 0` | Baseline operation; no special watch | Baseline |
| `MONITOR` | `L` rising but < 0.5, or satellite anomaly without plant confirmation | Increase sampling of surrogates; **attempt taxon ID** (imaging/flow-cytometry or lab) | Baseline |
| `WATCH` | `0.5 ≤ L < 1.5`, or bloom confirmed offshore and drifting in | **Pre-position:** confirm depth stratification; prepare coagulant dose; bias intake depth if stratified | Gentle pre-dose allowed |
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

## 3b. Species → method selection (the product)

The selector takes the **detected taxon** and returns a **ranked, priced** method list. It
refuses methods the evidence does not support for that taxon.

**Two objectives, not one.** Every recommendation is scored on **cost** *and* on **lysis risk** —
because a method that kills cells by rupturing them dumps the intracellular organic matter
(including TEP precursors) straight into the plant's feed. "Popping the algae" is the failure
mode this project exists to avoid, and it is a *risk* axis independent of *cost*.

| Taxon trait | Depth bias | Coag + DAF | UF in-line | Throttle |
|---|---|---|---|---|
| **Buoyant dinoflagellate** (*Noctiluca*, *Cochlodinium*, *K. brevis*) | ✅ if stratified | ✅ primary | ✅ for dissolved TEP | last resort |
| **Diatom / non-buoyant** | ⚠️ limited | ✅ primary | ✅ | last resort |
| **Cyanobacteria** (brackish/freshwater) | ⚠️ | ⚠️ | ✅ | last resort |
| **Unknown taxon** | ✅ if stratified | ✅ default | ✅ | last resort |

**Lysis risk by method** (the second axis):

| Method | Lysis risk | Why |
|---|---|---|
| Depth-selective intake | **none** | removes cells physically, never touches them |
| Coagulation + DAF | low | flotation is gentle; shear must stay low |
| UF in-line | low | physical barrier |
| **Oxidant** | **HIGH** | ruptures cells → releases TEP precursors. **Always flagged against.** |

The selector therefore prefers **non-lytic** methods where they are adequate, and treats
"pop the algae" as a cost *and* a risk, not just a chemistry choice.

**The method set is deliberately limited to the plant's own treatment train.** We do not
propose physical treatment devices: acoustophoresis (acoustic trapping in flowing water) is a
documented dead end at plant scale (E15), and the design stays inside the plant's existing
depth-selectable draw, coagulation/DAF, UF and throttle levers. The decision layer is the
product — not hardware.

---

## 3c. The structural horizon — subsurface intake

The levers above are **operational**: they move a tap or a dose during a bloom. There is a
second class of answer that is not a lever at all — it is a **plant-design choice**, and it is
the single best-evidenced method in this entire document.

**Subsurface intakes** — vertical, angle or radial wells, or seabed/beach galleries — draw
seawater *through* sand and alluvial material before it reaches the plant. They act as intake
**and** as the first pretreatment stage, because the seabed does the filtration and the
attached biology does the biotreatment:

| Measured effect | Value | Source |
|---|---|---|
| Silt Density Index reduction | **75–90%** | E29 |
| Algae removal | **nearly all** | E29 |
| Bacteria removal | **>90%** | E29 |
| TOC / DOC | reduced | E29 |
| **Biopolymers + polysaccharides that cause organic membrane biofouling** | **virtually eliminated** | E29 |
| SWRO operating cost | **−5 to −30%** | E29 |
| Capital cost | higher | E29 |

![Surface intake vs subsurface intake](../figures/intake-types.svg)

*Left: a conventional **surface intake** — open-ocean intake, intake tunnel, wet well, pump
station. Right: a **subsurface intake** — a vertical beach well drawing through sand/alluvial
material. (Figure after Missimer et al. 2013, E29.)*

**Why this matters to the argument, not just the method list.** E29 is the strongest statement
in the ledger that removing the *dissolved and colloidal organic load* — the TEP precursors —
is achievable, and it does so by the one mechanism this project's design rule already favours:
**without lysing a single cell.** The water is filtered, not poisoned. It is the same "don't pop
the algae" principle as §3b, executed at the intake instead of at the membrane.

**The honest catch — this is why it sits in a different horizon.** A subsurface intake is not
something a controller can select at 03:00 during a bloom. It is a **capital project** with a
10–30 year life-cycle case (E29), a site-specific feasibility question (does this coast have
permeable seabed and adequate aquifer yield?), and a permitting path. Capacity is also
**limited** — the original paper's title is *"Capacity limitation…"* for a reason, and a
large-capacity SWRO plant may not be able to draw its full flow through wells.

So the decision layer has **two horizons**:

| Horizon | Options | Time constant | What the layer returns |
|---|---|---|---|
| **Operational** | depth bias · coag + DAF · UF in-line · throttle | hours | a setpoint sequence for *this* bloom |
| **Structural** | subsurface intake (wells / galleries) | years | a **retrofit case**: does this plant's own bloom record justify the capex? |

The same FCI engine serves both. For the operational horizon it prices a response against one
event; for the structural horizon it prices the plant's *recurring* bloom cost over a decade
against the retrofit's capex and opex — which is exactly the life-cycle comparison E29 reports
as favourable.

**Guardrail G-j.** The structural recommendation is **advisory and capex-framed**: the layer may
recommend a subsurface-intake study, but it must state (a) that capacity may be limiting, (b)
that feasibility is site-specific, and (c) the payback horizon it assumed. It never presents a
retrofit as a cheap fix.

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
| G-h | **No physical-treatment device** | The planner's method set contains no hardware we would add; only the plant's own levers | `test_no_device_methods` |
| G-i | **Non-lytic preference** | Where two methods are adequate and within cost tolerance, the lower-lysis-risk method is selected | `test_prefers_non_lytic` |
| G-j | **Structural advice is capex-framed** | A subsurface-intake recommendation must state capacity limits, site-specific feasibility, and its assumed payback horizon; never presented as a cheap fix | `test_structural_advice_qualified` |

**G-a is the design rule of the whole project.** A controller that can add oxidant is a
controller that can add the foulant. **G-h keeps the product a decision layer** — it cannot
drift into proposing devices the plant would have to buy.

---

## 5. Setpoint outputs

| Output | Units | Range (example plant) | Notes |
|---|---|---|---|
| Intake depth bias | m or tap index | plant-specific | Only if a selectable draw exists |
| Coagulant dose | mg/L as Fe or Al | design min–max, e.g. 1–4 | Aligns with published bloom-mode dosing ranges |
| Flocculation shear | rpm / G-value | low-shear band | Low shear protects cell integrity |
| DAF recycle ratio | % | plant-specific | Enough for flotation, not violent |
| UF mode | on/off/in-line-coag | boolean + dose | Backup path |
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
