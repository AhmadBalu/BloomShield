# BloomShield v4 — Response Controller Specification
## States, transitions, setpoints, guardrails, and the tests that prove them

**Date:** Oct 10, 2026 · **Status:** v4.5 (Oct 12, 2026) · **Companion:** `SYSTEM_ARCHITECTURE.md`, `FCI_MODEL.md`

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

**The probability `p` this layer gates on has a measured source.** Where the plant's own record
supports it, `p` is the output of our onset model — HistGradientBoosting on ONE pier's daily
chlorophyll + temperature: **73.9% precision @ 61.5% recall, ROC-AUC 0.899, PR-AUC 0.703 on a
572-day unseen holdout, 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, first warning median **10 days** (range 2–30), one sudden-onset major
missed** (`machine learning/`). Where an event is already inbound, `p` may instead come from a
consumed third-party forecast. The onset model is measured on **California** water only;
**nothing is validated on Saudi water yet.**

---

## 2. States

| State | Trigger (bloom load index `L`) | Recommended posture | Chemical posture |
|---|---|---|---|
| `IDLE` | `L = 0` | Baseline operation; no special watch | Baseline |
| `MONITOR` | `L` rising but < 0.5, or satellite anomaly without plant confirmation | Increase sampling of surrogates; **attempt taxon ID** (imaging/flow-cytometry or lab) | Baseline |
| `LEAD-TIME` | **A forecast alert**, not a load index: e.g. "bloom expected in ~8 h, P = 62%" (§3d) | **Pre-position:** run the preparation checklist while the bloom is still offshore | Top up stock; pre-dose only if the ACT rule (§3e) passes |
| `WATCH` | `0.5 ≤ L < 1.5`, or bloom confirmed offshore and drifting in | **Pre-position:** confirm depth stratification; prepare coagulant dose; bias intake depth if stratified | Gentle pre-dose allowed |
| `WARNING` | `1.5 ≤ L < 2.5`, bloom at/near intake | **Capture mode:** gentle coagulation + DAF, low shear, no oxidant; continue depth bias | Coagulant up, oxidant flat/off |
| `CRITICAL` | `L ≥ 2.5`, turbidity/pretreatment limits breached | Capture + polish (UF in-line coagulation); consider controlled throttle | Max coagulant within design range |
| `THROTTLE` | Pretreatment limits exceeded or product quality at risk | Controlled reduction/pause of intake until load subsides | Minimal dosing |

**Transitions require persistence** (hysteresis): a state change needs the trigger held for
`T_up` (default 6 h) to advance and `T_down` (default 24 h) to retreat. This prevents
oscillation during a drifting bloom — the target is fewer, better-timed actions, not reactive churn.
The same anti-churn discipline applies to the **probability** that drives `LEAD-TIME`: a
dead-band around `p*` plus a shorter persistence window `T_alert` (default 2 h) keeps the
controller from flipping on noisy forecast updates (§3f). The product is **fewer, better-timed
actions** — acting early when the odds justify it, and *not* acting when they do not.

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
propose any physical treatment device (E15 — a scope decision, not an evidence claim), and the
design stays inside the plant's existing depth-selectable draw, coagulation/DAF, UF and throttle
levers. The decision layer is the product — not hardware.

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

### 3d. Forecast-driven pre-positioning — the `LEAD-TIME` state

The controller does not wait for the bloom to arrive. When a Tier 0 forecast alert arrives with
`{lead time, p = P(bloom reaches the intake within the lead time), confidence}` — for example
**"bloom expected in ~8 h, P = 62%"** — the controller enters `LEAD-TIME` and executes a
**preparation checklist** so the plant is positioned *before* the load lands:

| # | Preparation action | Why | Cost side if wrong |
|---|---|---|---|
| P1 | Top up coagulant stock to cover the projected event window | dosing capacity, not shelf stock, is the binding constraint at peak | `C_fa` |
| P2 | Confirm polymer / flocculant supply and delivery lead time | flocculation cannot start without it | `C_fa` |
| P3 | Clear / prepare clear-water and buffer storage; line up filtrate tank space | storage buys reaction time and smooths the dose ramp | operational |
| P4 | Stage DAF and UF availability — confirm train health, valves, recycle pumps | a mode that is not staged is not available when needed | operational |
| P5 | Staff the shift / call the standby roster | blooms peak off-hours | labour |
| P6 | Verify CIP chemicals on hand (caustic to pH 12 for biofilm; ~2% citric acid for iron, E35) | post-event cleaning is the largest modelled cost term | operational |
| P7 | Pre-position the alternate draw depth (stratified sites only) | the free lever — removes load with no chemical and no lysis | none |

Every preparation action is **cheap, reversible and low-consequence** next to throttling the
intake. That asymmetry is exactly what sets their *low* thresholds in §3g.

---

### 3e. The ACT-vs-WAIT rule (expected value) — the gate on every action

Pre-positioning and every other action is gated by an explicit expected-value test, so the
controller acts when the odds justify it and — just as important — **waits when they do not**.
With

- `p` = probability the bloom reaches the intake within the lead time,
- `C_hit` = cost if it hits while you waited (production loss + extra chemicals + CIP + membrane
  amortisation),
- `C_mit` = residual cost if it hits but you had already prepared, and
- `C_fa` = cost of acting and being wrong (a wasted pre-dose, or an unnecessary throttle),

the two arms are:

```
EV(act)  = (1 - p) * C_fa + p * C_mit
EV(wait) = p * C_hit
```

Acting wins when `(1 - p) * C_fa < p * (C_hit - C_mit)`, which rearranges to:

```
p  >  C_fa / ( C_fa + (C_hit - C_mit) )     equivalently     p  >  p* = 1 / (1 + R)
where   R = (C_hit - C_mit) / C_fa
```

**Worked default (kept consistent across the repo):** `C_hit - C_mit = 250,000 SAR` and
`C_fa = 25,000 SAR` give **R = 10** and **p\* ≈ 9%** (valid only while **R ≥ 9**) — act once the bloom is a better than
~1-in-11 chance. `p`, `C_fa`, `C_hit`, `C_mit` and `p*` are shown with every recommendation
(guardrail G-e); the FCI model (`FCI_MODEL.md` §6) owns these quantities and their uncertainty
bands. Because `R` is set by the *ratio* of downside to false-alarm cost, the rule is cheap to
state and cheap to audit — and it is what a raw forecast does **not** give a plant.

**Validity condition (stated once for this spec).** Because `R` is a *ratio*, an equal error in both
costs cancels — what decides the threshold is whether the ratio holds, not the absolute magnitudes.
The worked headline 'act at ~10%' therefore holds **only while R ≥ 9**; at R = 2.5 the same rule says
**WAIT** on a 10% signal (p* = 28.6%). `p` and the costs are **MODELLED** (SIMULATED/ESTIMATED),
never measured — no plant data exists to calibrate `R`. The layer is **advisory** (human-in-the-loop,
G-f) and does not control the fouling load.

---

### 3f. Hysteresis and anti-churn (probability is noisy)

`p` is a running estimate and will jitter. Three rules stop the controller churning the plant:

1. **Dead-band on `p`.** An action flips only when `p` crosses `p*` by a margin `Δp` (default
   ±0.05 probability) — ON above `p* + Δp/2`, OFF below `p* − Δp/2`. This is the same
   Schmitt-trigger pattern the load-index states already use via `T_up`/`T_down` (§2).
2. **Persistence.** A forecast-driven transition must hold for `T_alert` (default 2 h — shorter
   than `T_up`, because the point of `LEAD-TIME` is to act *before* the load arrives).
3. **No de-prepare/re-prepare within a window.** A rising `p` may ladder the controller *up* the
   preparation steps without re-arming the whole decision; a falling `p` steps *down* one level
   at a time and never fully de-prepares and re-prepares inside one event window.

---

### 3g. One rule, many thresholds — cheap actions fire early, expensive ones don't

`p* = 1 / (1 + R)` is computed **per action**, because `C_fa` differs enormously between them.
A coagulant top-up costs a few thousand SAR if it is wasted; throttling the intake costs lost
production and is hard to undo. The same formula therefore yields a **low** threshold for cheap
reversible actions and a **high** one for expensive, hard-to-reverse actions:

| Action | Reversibility | Modelled `C_fa` (SAR) | `R` (Δ = 250k) | Threshold `p*` |
|---|---|---|---|---|
| Cheap polish pre-dose at low dose | cheap, reversible | ~5,000 | 50 | **≈ 2%** |
| Stage DAF/UF, staff shift (P4–P6) | operational, reversible | ~10,000 | 25 | **≈ 4%** |
| Coagulant / chemical top-up (P1–P3) | cheap, self-reversing | ~25,000 *(worked default)* | 10 | **≈ 9%** |
| Throttle / pause the intake | expensive, lost production, hard to reverse | ~100,000–250,000 | 2.5–1 | **≈ 29–50%** |

The asymmetry is the design: **do the cheap reversible thing early, and demand much stronger
evidence before doing the expensive thing.** The thresholds are derived and banded in
`FCI_MODEL.md` §6b (the `C_fa` cells there are labelled SIMULATED).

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
| G-k | **Consumed forecast is unclaimed input** | The alert shows provenance, lead time and confidence; the system never publishes or implies a skill/accuracy figure for a *consumed third-party* forecast (no marine-HAB event-forecast number is held). Our own onset model's measured holdout numbers are stated as ours | `test_no_forecast_skill_claim` |
| G-l | **No probability churn** | Probability-driven transitions obey the dead-band + persistence of §3f; action toggles are rate-limited | `test_no_prob_churn` |
| G-m | **Threshold ordering** | If action A costs less to get wrong than action B (`C_fa,ᴬ < C_fa,ᴮ`), the controller must never use a threshold for B below A's (§3g) | `test_threshold_ordering` |
| G-n | **Toxin barrier is never waived** | Where a toxin-forming taxon is present or cell counts cross the plant's toxin-trigger, any recommendation to suspend or withhold intake oxidant must carry the toxin-barrier requirement and the monitoring obligation alongside it. The controller may not present lysis-avoidance as removing the toxin barrier, and may not suppress a plant's oxidant barrier without that statement attached | `test_toxin_barrier_stated`, `test_no_toxin_waiver` |

**G-a is the design rule of the whole project.** A controller that can add oxidant is a
controller that can add the foulant. **G-h keeps the product a decision layer** — it cannot
drift into proposing devices the plant would have to buy. **G-n is the rule that keeps the design
rule honest:** lysis-avoidance must never be presented as a substitute for the plant's toxin
barrier. The guide gives the toxin justification for avoiding lysis (E39) *and* the reason the
rule is not absolute (E40) — the controller carries both, or it carries neither.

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

### 5b. Preparation outputs (emitted in `LEAD-TIME`)

| Output | Units | Notes |
|---|---|---|
| Coagulant stock target | days of cover | top-up instruction to stores |
| Chemical-supply confirm | boolean / lead time | polymer, CIP chemicals |
| Storage readiness | tank index | clear-water / buffer space reserved |
| DAF / UF availability | boolean | train staged and healthy |
| Shift / standby call | roster | staff the projected window |
| Alternate draw depth | m or tap index | stratified sites only |
| Pre-dose setpoint | mg/L | emitted only if §3e passes; otherwise 0 |

---

## 6. Simulation & validation (no bench, no plant needed)

1. **Replay engine:** feed historical exposure series (Shuqaiq 2021, 2008–09 Gulf, plus a
   synthetic Gulf series) and a synthetic plant configuration through the state machine.
2. **Property tests:** hysteresis monotonicity; no oscillation above a set rate; guardrails hold
   across the full state × load × configuration space.
3. **Cost comparison:** for each replay, compute FCI under (a) baseline reaction at CRITICAL and
   (b) the planner's WATCH-time sequence. Report the difference with all assumptions visible.
4. **Adversarial cases:** satellite gap during WARNING; contradictory plant observation; SOP
   conflict; sensor drift — the controller must degrade to `HOLD`, not to a guess.
5. **Forecast-driven replay:** drive the state machine with a forward-probability series (from a
   public event) plus the plant configuration, and assert the ACT/WAIT decisions, the `p*` per
   action, the dead-band and the persistence behave; report the FCI difference between a
   `LEAD-TIME`-led response and a CRITICAL-only reaction. **Label SIMULATED.**

**Acceptance for the demo build:** guardrail tests green; hysteresis verified; at least one
replay where the planner's sequence costs less under the model than CRITICAL-only reaction, with
the mechanical assumption stated on the same page. **This is a simulation result — label it.**

---

## 7. What we deliberately did not specify
- Predictive control tuning (no plant model exists to tune against); we *consume* a third-party
  event forecast and claim no skill for it (G-k). Our own **onset model is trained and validated**
  — 73.9% precision @ 61.5% recall, ROC-AUC 0.899 on a 572-day unseen holdout, 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium,
  first warning median **10 days** (range 2–30) (`machine learning/`) — and it is the
  measured source of `p` where the plant's own record exists; it is validated on California data
  only, not Saudi.
- Thresholds `C_hit`, `C_mit`, `C_fa` calibrated to a specific plant: the worked default
  (R = 10, p* ≈ 9%) is a SIMULATED starting point until one plant's records set them.
- Sensor hardware selection (plant-specific; a partner decision).
- Full safety-case documentation for write-back (belongs to the plant's own engineering
  authority, and is the phase after a successful pilot).
