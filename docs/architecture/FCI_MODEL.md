# BloomShield v4 — FCI Model Specification
## The Fouling-Cost Impact model: equations, defaults, calibration, error bands

**Date:** Oct 10, 2026 · **Status:** v4 (own content) · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Companion:** `../feasibility/RETROSPECTIVE_PROTOCOL.md`

---

## 1. What FCI is (and is not)

**Is:** a decision number, in SAR, attached to a bloom event and to each candidate response.
**Is not:** a forecast, a removal efficiency, or a savings promise.

> **FCI(event, response) = Σ cost terms attributable to bloom load, given that response,
> minus the same terms under the plant's baseline response.**

If a term cannot be measured at the partner plant, it is driven by a **stated default** and the
output carries a wider error band. Nothing is silently imputed.

**It now prices a *decision*, not just an event.** Because the product is a forecast-aware
adaptive pretreatment controller (`CONTROLLER_SPEC.md` §3e), the model computes both sides of
the act-or-wait choice — the cost of being caught (`C_hit` vs `C_mit`) and the cost of acting
needlessly (`C_fa`) — and derives the threshold probability `p*` below which acting is not
worth it (§6b). The event terms are unchanged; §6b only re-buckets them for the decision.

---

## 2. State variables & notation

| Symbol | Meaning | Source |
|---|---|---|
| `Q` | Plant capacity (m³/d) | Plant spec |
| `t` | Value of water (tariff or avoided cost, SAR/m³) | Plant / redactable to an index |
| `L(d)` | Bloom load index, `[0,3]`, day `d` (0 = clean, 3 = severe) | Satellite chl-a anomaly + turbidity/SDI + plant observation |
| `q(d)` | Actual production (m³/d) | Plant records |
| `c(d)` | Chemical dose vector (coagulant, oxidant, antiscalant) | Plant records |
| `n_CIP` | CIP count in window | Plant records |
| `E_spec(d)` | Specific energy (kWh/m³) | Plant records |
| `r` | Response mode ∈ {baseline, intercept, capture, polish, throttle} | Controller |

---

## 3. Cost terms

```
FCI_event(r) =  PL + CC + CIP + EN + MEM
```

| Term | Definition | Data quality |
|---|---|---|
| **PL** — production loss | `Σ_d [Q_avail(d) − q(d)] · t` | **High** — production and tariff are the easiest records to obtain |
| **CC** — chemical cost | `Σ_d Σ_c [c_c(d) − c_c,base] · q(d) · price_c` | **High** — dosing logs are standard |
| **CIP** — cleaning cost | `n_CIP,bloom − n_CIP,base) · (chem + labour + hours_offline · Q/24 · t)` | **Medium** — CIP logs exist; labour rates vary |
| **EN** — energy penalty | `Σ_d [E_spec(d) − E_spec,base] · q(d) · price_kWh` | **Medium** — often aggregated monthly |
| **MEM** — membrane amortisation | `ΔLife_Fraction(n_CIP, TMP_slope) · Value_membrane_set / Life_years` | **Low — the weakest term. State it as ESTIMATED, never as a headline** |

**Design principle (important):** the model is *weighted toward the verifiable*. In the worked
example below, PL + CC are ~43% of the modelled total; CIP + MEM are ~54% but far less certain.
**Whenever a plant can only supply production and chemical records, FCI is computed from those
two terms and is explicitly labelled a PARTIAL FCI.** A partial, honest number beats a complete,
invented one.

**Attribution:** `FCI_attr = α · FCI_event`, where α ∈ [0,1] is the share of the cost change we
attribute to bloom load rather than other operations. Default α = 1.0 when the window is defined
by plant-observed bloom dates; α = 0.6–0.8 when the window comes from satellite data alone.
**α is always shown next to the number**, and its range drives the error band.

---

## 4. Response terms (what each mode changes)

| Mode | Effect modelled | Modelled cost signature |
|---|---|---|
| `baseline` | Do nothing different; the plant's historical response | Reference case |
| `intercept` | Depth-selective draw (if the column stratifies) → lower `L` reaching the train | Lower CC, EN; no added chemical; **void in well-mixed water** |
| `capture` | Gentle coagulation + DAF, low shear, **no oxidant** | Higher coagulant CC, lower CIP/MEM, higher DAF energy |
| `polish` | UF + in-line coagulation | Higher CC; best residual TEP control |
| `throttle` | Reduce/stop intake | PL dominates; protects membranes |

Each mode carries a **feasibility precondition** from the plant's configuration (does it have
DAF? UF? a depth-selectable intake?) — the controller may not select an unavailable mode.

---

## 5. Defaults when plant data is missing (all clearly labelled)

| Parameter | Default | Basis |
|---|---|---|
| `L(d)` mapping | chl-a anomaly percentile → 0/1/2/3 | Design choice; document it |
| Coagulant price | 1.5 SAR/kg (ferric/alum class) | Market order-of-magnitude |
| Extra coagulant at bloom | 5–15 mg/L | Consistent with published bloom-mode dosing (Evides: buffer-tank dosing 1–4 mg Fe/L unstable, fixed by in-line coagulation) |
| Oxidant extra | plant-specific; **modelled as cost with a lysis penalty**, never as a benefit | Our design rule |
| CIP chemicals | 30–60 k SAR per event | Plant-specific; centre 40 k |
| CIP downtime | 4–8 h per event | Implementation-specific |
| Membrane set value | ~2,500 elements × $500 ≈ SAR 4.7M for 100k m³/d | Order-of-magnitude |
| Life loss per extra CIP | 0.5–2% (centre 1.25%) | **ESTIMATED — weakest assumption in the model** |
| Energy penalty during bloom | +1–3% specific energy | Fouling-consistent |

Any deck slide using these must carry **"SIMULATED — literature defaults"** on the slide.

---

## 6. Worked example (SIMULATED)

Plant 100,000 m³/d, `t` = 2.5 SAR/m³, 10-day moderate bloom event, baseline response.

| Term | Modelled value (SAR) | Share | Confidence |
|---|---|---|---|
| Production loss (6 d at 25% capacity) | 375,000 | 42% | **High** |
| Extra coagulant (10 mg/L over 10 d) | 15,000 | 2% | High |
| Extra oxidant/other chemicals | 5,000 | 1% | High |
| CIP (3 extra events × 40k + 6 h offline) | 307,500 | 34% | Medium |
| Energy penalty (+3%) | 18,900 | 2% | Medium |
| Membrane amortisation (3 CIPs × 1.25% of set) | 175,781 | 20% | **Low** |
| **FCI_event (baseline response)** | **897,181 (≈ $239k)** | | |
| FCI under WATCH-time response (modelled) | 281,894 | | ESTIMATED |
| **Modelled avoidable** | **615,288 (69%)** | | **would be over-claiming** |

**Claim discipline:** we do **not** pitch the 69%. The demo shows the *instrument and the
difference*, and the team claims only what a plant's own records later confirm. For orientation
only, a full production day at this plant is worth `Q · t` = **SAR 250,000** — which is why
uptime, not membranes, is the headline term.

---

### 6b. Decision-rule economics: pricing both sides of the decision

The controller needs three quantities, all built from the §3/§6 terms — no new economy is
invented:

| Symbol | Meaning | Built from FCI terms | Default (SIMULATED) |
|---|---|---|---|
| `C_hit` | cost if the bloom **hits while you waited** | the full event under the baseline response: `PL + CC + CIP + EN + MEM` | **531,894** = `C_mit` (281,894, §6 *WATCH-time* row) + the 250,000 net downside below — **derived, not independent** |
| `C_mit` | residual cost if it hits but you **had prepared** | the same terms under the WATCH-time / prepared response | **281,894** — §6 row *WATCH-time response* |
| `C_fa` | cost of **acting and being wrong** (wasted pre-dose, or unnecessary throttle) | the added chemical/operational cost of the preparation itself | worked default **25,000** |

> **Note on `C_hit` (v4.2).** Earlier drafts gave `C_hit` only as "§6 row *baseline response*"
> while the demo hard-coded an absolute of 531,894 that appeared nowhere here — a documentation
> gap found in hostile review. `C_hit` is **derived** as `C_mit + (C_hit − C_mit)`, both of which
> are stated below, and the code derives it the same way so the two cannot drift. The absolute
> matters only for the expected-value display; the **threshold depends solely on the ratio `R`**.

The **net downside** of being caught unprepared is `C_hit − C_mit`; the controller acts when
`p > p*`, where

```
p* = 1 / (1 + R),      R = (C_hit - C_mit) / C_fa        (equivalently p* = C_fa / (C_fa + (C_hit - C_mit)))
```

> **The measured model runs at this same 9% operating point.** The frozen onset champion
> (HistGradientBoosting on one pier's daily chlorophyll + temperature; 572-day unseen holdout:
> **69.4% precision @ 55.8% recall, ROC-AUC 0.887, PR-AUC 0.557**; 6 of 8 majors flagged at the never-miss tier (7 of 8 with the ramp tier), first
> warning ~7–12 days, DISPATCH 73%, one sudden-onset major missed; `machine learning/`) is
> deployed at exactly this `p* ≈ 9%` threshold. The *threshold* is a measured operating point;
> the *dollar costs behind it* (`C_hit`, `C_mit`, `C_fa`) remain SIMULATED until a plant
> calibrates them.

**Worked default — kept consistent across the whole repo:** `C_hit − C_mit = 250,000 SAR` and
`C_fa = 25,000 SAR` → **R = 10, p\* ≈ 9%.** Both anchors tie straight to the §6 magnitudes:

- **`C_fa ≈ 25,000 SAR` is the chemical top-up** — §6's *extra coagulant (15,000)* + *extra other
  chemicals (5,000)* ≈ 20,000, rounded up to 25,000 to cover a false-alarm window with labour.
- **`C_hit − C_mit = 250,000 SAR` is the conservative one-production-day net downside** — §6
  states a full production day here is worth `Q·t` = 250,000. It is deliberately **below** §6's
  modelled event-avoidable of 615,288, so the decision default leans only on the High-confidence
  anchors (production, chemicals) and not on the weakest terms (CIP, MEM). It is a **floor, not
  the ceiling.**

**Sensitivity of `p*` to `C_fa`** (with `C_hit − C_mit` = 250,000 fixed) — this is the number a
plant manager actually sets:

| `C_fa` (SAR) | R | `p*` | action class |
|---|---|---|---|
| 5,000 | 50 | ≈ 2% | cheap reversible low-dose polish |
| 10,000 | 25 | ≈ 4% | operational staging (DAF/UF, shift) |
| **25,000** | **10** | **≈ 9%** | **worked default — coagulant/chemical top-up** |
| 50,000 | 5 | ≈ 17% | a costlier pre-dose |
| 100,000 | 2.5 | ≈ 29% | light throttle |
| 250,000 | 1 | 50% | full stop — act only when a hit is more likely than not |

**This table is the point of the layer: a cheap reversible pre-dose must trigger at a far lower
probability than an expensive throttle.** The threshold is therefore computed **per action** from
that action's own `C_fa` (`CONTROLLER_SPEC.md` §3g), and the guardrail G-m enforces the ordering.

**Validity condition.** Because `R = (C_hit − C_mit)/C_fa` is a *ratio*, an equal error in both costs
cancels — what decides the threshold is whether the ratio holds, not the absolute magnitudes. The
'act at ~10%' headline is therefore conditional: it holds **only while R ≥ 9**, and the R = 2.5 row
above shows the same rule returning **WAIT** on a 10% signal (p* = 28.6%). Every threshold here is
**MODELLED** (the default row SIMULATED, a plant's own ESTIMATED), never measured — the project has
no plant data to calibrate `R`. The decision layer is **advisory** (human-in-the-loop) and does not
control the fouling load.

**Calibration dependencies (stated plainly).** Every cell above is **SIMULATED** until one
plant's records set the three costs. `C_fa` is the most tractable to observe (a dosing-log line);
`C_mit` inherits the uncertainty of the terms it is built from (CIP = Medium, MEM = Low per §3);
`C_hit` carries the production-loss and tariff records the plant already holds. **Nothing here
resolves without one real plant's bloom + CIP + chemical + production records** — the single hard
dependency, unchanged from the rest of the model.

---

## 7. Calibration (with one plant's records)

```
y_d = β0 + β1 · L(d) + ε          y = cost/dose/fouling proxy  (one regression per series)
```

1. Fit on all months except the hold-out event; report β1, CI, and R².
2. **Skill test:** MAE of FCI vs observed on the hold-out event must beat the naive baseline
   (mean bloom-month cost). If it does not, the model is not shown as proof (kill criterion K3).
3. Convert `y`-series coefficients into the cost terms; propagate the CI into the FCI error band.
4. Never fit on the same event used to calibrate and to demonstrate — report both numbers.

---

## 8. Error reporting (how the number appears on screen)

```
FCI = SAR 897k   [P10 640k · P50 897k · P90 1.28M]   α = 0.8   data: SIMULATED
```

1. Always a range, never a single point without a band.
2. Always a data provenance tag: `OBSERVED` / `PARTIAL` / `SIMULATED`.
3. Always α visible.
4. The three terms that dominate the uncertainty are listed under the number (CIP, MEM, α).
5. When a decision is shown, `p`, `p*` and the `C_fa` that set it appear *next to the FCI*, e.g.
   `decision: p = 0.62 > p* = 0.09 (C_fa 25k) → ACT`, so an operator can see both the money and
   the odds that produced the recommendation.

---

## 9. Validation plan
- **Unit-level:** each term reproduced by hand from a synthetic record set (property tests).
- **Pipeline-level:** replay of a public event (Shuqaiq 2021, or 2008–09 Gulf) — sanity,
  not proof, because we lack plant cost data for those.
- **Real-level:** the retrospective protocol on one plant's records (G1) — the only test that
  counts as evidence.
