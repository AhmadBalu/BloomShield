# BloomShield v4 — Retrospective Protocol (M2)
## How we prove (or falsify) "this bloom cost you $X" on one plant's records

**Date:** Oct 10, 2026 · **Status:** v4 · **Author:** Ahmd + Hermes
**This is the P0 product and the feasibility test in one document.** If it cannot be run, we
have no product.

---

## 1. What the retrospective must output

For each historical bloom event at the partner plant:

| Output | Definition |
|---|---|
| **Event window** | Start/end dates of elevated bloom exposure (from plant observations + satellite chlorophyll, agreement noted) |
| **Observed cost** | Production lost (m³ × tariff) + incremental chemicals + incremental CIPs (chemicals, labour, downtime) + membrane amortisation delta |
| **Baseline** | The same quantities over matched non-bloom windows (same season, similar production mode) |
| **FCI (attributable)** | Observed cost − baseline cost, with an explicit attribution share (blooms are not the only variable — state the share and how it was chosen) |
| **Error band** | Range from input uncertainty (tariff, chemical price, attribution share) — Monte-Carlo or simple min/max |
| **Naive baseline** | "Average bloom-month cost from history" — the model must beat this or it is decoration (kill criterion K3) |
| **Counterfactual** | What the sequence (pre-dose at WATCH, depth bias) *would plausibly* have saved, with assumptions visible and labelled ESTIMATED |

**Rule:** every number is either OBSERVED (from records), ESTIMATED (from a stated assumption),
or SIMULATED (no plant data). No unlabelled numbers — ever.

---

## 2. Minimum data request sheet (the ask)

Aggregated/monitored values only; no raw SCADA export, no process control files.

| # | Field | Granularity | Why it is needed | Sensitivity |
|---|---|---|---|---|
| 1 | Daily production (m³) and design capacity | daily | Lost-production cost | Low |
| 2 | Tariff or transfer price per m³, or avoided-cost basis | annual | Money conversion | Medium — may be redacted to an index |
| 3 | CIP events: date, duration, chemicals used & quantities | per event | The core fouling-cost signal | Low-Medium |
| 4 | Coagulant/oxidant/antiscalant dosing: daily quantity or dose | daily | Chemical over-spend during blooms | Low |
| 5 | Feedwater turbidity, SDI (or MFI), chlorophyll-a if measured | daily | Exposure proxy if TEP is not measured | Low |
| 6 | Differential pressure / normalized flux / specific energy | daily-weekly | Fouling-rate evidence | Medium |
| 7 | Membrane replacement history: dates, elements, count | per event | Amortisation component | Medium |
| 8 | Bloom observations: dates, species if known, cell counts, plant's own notes | per event | Exposure truth set | Low |
| 9 | Pretreatment configuration: DAF/UF/dual-media, design dose ranges | static | Response options and constraints | Medium |
| 10 | Any existing bloom-response procedure (rule, dose table, SOP) | static | We are competing with an SOP, not with nothing | High — reveals current practice |

**Data handling commitments (write them into the NDA):** on-site or in-plant-premises
processing where possible; only derived aggregates leave the site; no customer identity in
published work without written consent; deletion on request.

---

## 3. Procedure

```
Step 1  Ingest       — load records into the replay engine (`../architecture/SYSTEM_ARCHITECTURE.md`)
Step 2  Label events — build the exposure time series (plant observations ∪ satellite chlorophyll);
                       disagreements between the two are listed, not averaged away
Step 3  Detect        — for each cost series (production, chemicals, CIP), do bloom windows differ
                       from matched baselines? Report effect size + significance, not just a chart
Step 4  Attribute     — pick an attribution share; justify it; propagate it into the error band
Step 5  Backtest      — hold out at least one event; fit on the rest; compare against the naive baseline
Step 6  Report        — one page: assumptions first, numbers second, error bands third, open questions last
Step 7  Hand over     — the plant's own staff edit the assumptions; only their edited version goes outward
```

**Step 7 matters:** the report becomes credible the moment the plant's own engineer corrects a
coefficient in our presence.

---

## 4. Pre-registered tests (fix these before looking at data)

Fixing the tests beforehand is what stops us from finding spurious patterns in 24 months of
noisy operational data.

| Test | Statistic | Pass condition |
|---|---|---|
| T1 — Exposure in records | Mean production loss rate (bloom vs matched baseline) | Direction correct with p < 0.05, or a clearly stated null |
| T2 — Chemical signal | Coagulant dose and oxidant dose during bloom vs baseline | Both reported; oxidant dose rising would undercut our design rule — report either way |
| T3 — CIP signal | CIPs per 30 days, bloom vs baseline | Report effect size; if absent, say so plainly |
| T4 — Model skill | Absolute error of FCI vs observed cost on held-out events | Beats naive baseline; target within ±40% |
| T5 — Response counterfactual | Modelled cost of WATCH-time response vs observed CRITICAL-time response | Cost reduction, with the mechanical assumption stated |
| T6 — Surrogate sanity | Correlation of turbidity/SDI/chl with cost series | Report r and CI; a weak surrogate must be stated, not buried |

**Null results are publishable and must be reported.** A clean "blooms are not visible in this
plant's cost records" is a genuinely useful engineering result and a legitimate senior-project
outcome — it also saves the team from building a product nobody can value.

---

## 5. What we cannot do without a plant

| Impossible without real records | Possible with public data only (labelled SIMULATED) |
|---|---|
| Attribution of cost to blooms | Structuring the model and its inputs |
| Calibrated coefficients | Literature-default coefficients with wide error bands |
| Real error band | Sensitivity analysis showing which coefficients matter |
| T2/T3/T4/T6 | The demo, the UI, the controller, the narrative |
| Credible savings claims | "Here is how we would measure it at your plant" |

The fallback narrative is honest and still strong: **"we built the measuring instrument; the
next step is one plant's records."**
