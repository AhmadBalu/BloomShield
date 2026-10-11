# BloomShield v4 — FCI Model Specification
## The Fouling-Cost Impact model: equations, defaults, calibration, error bands

**Date:** Oct 10, 2026 · **Status:** v4 · **Companion:** `../feasibility/RETROSPECTIVE_PROTOCOL.md`

---

## 1. What FCI is (and is not)

**Is:** a decision number, in SAR, attached to a bloom event and to each candidate response.
**Is not:** a forecast, a removal efficiency, or a savings promise.

> **FCI(event, response) = Σ cost terms attributable to bloom load, given that response,
> minus the same terms under the plant's baseline response.**

If a term cannot be measured at the partner plant, it is driven by a **stated default** and the
output carries a wider error band. Nothing is silently imputed.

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

---

## 9. Validation plan
- **Unit-level:** each term reproduced by hand from a synthetic record set (property tests).
- **Pipeline-level:** replay of a public event (Sept 2026 Israel, or 2008–09 Gulf) — sanity,
  not proof, because we lack plant cost data for those.
- **Real-level:** the retrospective protocol on one plant's records (G1) — the only test that
  counts as evidence.
