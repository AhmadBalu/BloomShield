# The Full Price & Savings Sheet — every tier, everything itemized

**Doc-set revision:** v5 (Oct 16, 2026) · **Status:** prices **ESTIMATED** (grade C) · savings **MODELLED** (grade D) until one plant's own records calibrate them (P0's job).

> **v5 note (2026-10-16) — the sensing hardware is no longer the product.** The product is the
> **decision layer**, sold on the ladder **free retrospective audit (P0) → Monitor subscription
> (P1) → success fee per validated catch (P4) → fleet licence**. **P3 sensing is the customer's
> OPTIONAL capital decision**, kept in this annex only so the numbers are honest: the model runs
> with **no new hardware** (free public data + the plant's own records). The official ML sensor
> tiers are good-enough ≈ **$10–19k** (70–75% precision / 50–60% recall) and best ≈ **$45–120k**
> (73–78% / 55–65%); free-public-data-only ≈ **55–65% / 45–60%**
> (`../machine learning/planning/SENSOR_BUDGET_TWO_VERSIONS.md`). **Coagulant spend is the
> anchor** (1–2% of the chemical budget) — *ESTIMATED*.

---

## 0. The one-page summary — every tier, what they pay, what it costs us, what they gain

| Tier | What they pay (first time) | What they pay (recurring) | What it costs us to deliver | What they save / gain | How the saving happens |
|---|---|---|---|---|---|
| **P0** Retrospective (FREE entry point) | **FREE** (one plant, 12–24 months of records, under NDA) | — | ~2–4 weeks of analyst time — **the free P0 IS the first plant's CAC, paid in time not cash** | **The number they never had:** their real bloom-event cost, per event, from their own records; finds past unnecessary CIPs and over-dosing in hindsight | Reconstruct their last 3 bloom seasons from CIP logs, chemical dosing, downtime → the measured C_hit / C_fa pair that calibrates every other tier |
| **P1** Monitor subscription | nothing (software only) | **10–20k SAR/month, tiered by capacity** (mid ≈ 180k/yr ≈ $48k ACV); **first pilot season at 50% off** for the reference plant | ~10–15% of revenue (cloud, Copernicus, model upkeep) → **85–90% margin** | **250–400k SAR/season conservative** (400–725k modelled per event — §2) | Forecast → probability at their intake → priced act/wait verdict → response sequencing (mechanisms itemized in §2) |
| **P2** Advisory integration | **50–150k SAR** one-off (read-only API/historian in, panel out) | **10k SAR/month** | weeks of read-only integration — the switching cost is their data history living in our model | recommendations executed consistently, every decision logged — the audit trail management and regulators ask for | advisory out, read-only in; **no write path to plant control — ever**; plant SOP still governs every conflict |
| **P3** Optional sensing — sensors/buoy (no-coverage markets only — Saudi excluded, E25; **NOT a ladder rung, NOT the product**) | **good-enough ≈ $10–19k** or **best ≈ $45–120k** + install | service contract ≈ **15–30% of hardware value/yr** | hardware resold at 10–20% margin; our real cost is the service visits | closes the satellite's three measured gaps (~40% no-data days, 4 km pixels, 1–2 day latency) with continuous local data → sharper p at that intake | component pricing in §1 |
| **P4** Success fee per validated catch (alternative to P1) | nothing | **15–25% of verified avoided cost, year 1** (*ESTIMATED*) | same as P1 + a measurement & verification process | the objection "no saving, no pay" disappears | same engine as P1; fees tied to what their own records confirm was avoided |
| **—** Fleet licence (multi-plant) | nothing | priced per fleet (*ESTIMATED*) | same as P1 scaled across a fleet | one contract for several plants | extends P1 across an operator's portfolio; the rung above P1 |

---

## 1. P3 sensing (optional, the customer's capital decision) — component pricing (COTS — we build nothing, claim no novel sensor)

*Reminder per the v5 note: the model needs **no new hardware**. This section exists so a customer who chooses to buy sensing gets honest component ESTIMATES — it is not the product. The official ML tiers are good-enough ≈ **$10–19k** and best ≈ **$45–120k** (`../machine learning/planning/SENSOR_BUDGET_TWO_VERSIONS.md`); the component build-up below is the ESTIMATED composition.*

| Component | What it is | Market range (USD) | SAR ≈ (×3.75) | Reference vendors |
|---|---|---|---|---|
| Multiparameter sonde | turbidity, DO, pH, salinity, temperature in one probe | $8,000 – 20,000 | 30k – 75k | YSI EXO2/EXO3s, In-Situ Aqua TROLL 600, Eureka Manta |
| Chlorophyll-a optical sensor | biomass proxy — the bloom quantity signal | $3,000 – 8,000 | 11k – 30k | YSI EXO, In-Situ Aqua TROLL, Seapoint SCF — **⚠️ the Turner Cyclops-7F was discontinued 28 Apr 2025; do not order a Cyclops part number** |
| Phycocyanin sensor | cyanobacteria-specific pigment | $3,000 – 8,000 | 11k – 30k | same platforms |
| Buoy hull + solar + mooring + nav light | float, battery/solar, anchor chain | $10,000 – 35,000 | 38k – 130k | Fondriest/DataBuoy-class systems |
| Telemetry + logger + cloud feed | GSM/satellite modem, logger, dashboard | $2,000 – 8,000 | 8k – 30k | Sutron, Campbell Scientific |
| Installation | vessel day, mooring deployment, commissioning | $3,000 – 10,000 | 11k – 38k | local marine contractor |
| **TOTAL — complete monitored buoy** | | **$26,000 – 81,000** | **≈ 100k – 300k SAR** | |
| **TOTAL — sensor package only** (customer's existing buoy/structure) | sonde + chlorophyll (+phycocyanin optional) | **$11,000 – 28,000** | **≈ 40k – 105k SAR** | |

**How these component sums map to the official ML tiers** (`../machine learning/planning/SENSOR_BUDGET_TWO_VERSIONS.md`): the **good-enough** tier ≈ **$10–19k** (intake fluorometer + shore-cable mooring + antifouling + the plant's own SCADA turbidity — no buoy); the **best** tier ≈ **$45–120k** (= good-enough **plus** an offshore buoy, an MFI-UF fouling loop and upgraded lab sampling). So the *sensor-package* sum above is the buoy-free build, and the *complete-buoy* sum is the offshore-buoy line item inside the best tier — **not** the best tier itself.

**Maintenance (صيانة) — the honest recurring line:** biofouling in warm seas forces sensor cleaning every **2–4 weeks during bloom season** (premium 90-day anti-fouling degrades in high-biomass water); calibration 1–2×/year; battery/telemetry upkeep. Realistic service cost: **15–30% of hardware value per year** (≈ 15–60k SAR/yr on a mid buoy) — priced into the service contract, not hidden. **How we sell it (P3):** hardware margin ~10–20%; the profit is the service contract and the P1 subscription the local data pulls in.

---

## 2. P1's saving — itemized by mechanism (never quote a blanket number)

Modelled worked example (FCI_MODEL §6): plant 100,000 m³/d, tariff 2.5 SAR/m³, **10-day moderate bloom, unprepared response ≈ 897,000 SAR** — decomposed:

| Cost item | SAR | Share | Addressable by P1? |
|---|---|---|---|
| Production loss (6 days at 25% capacity) | **375,000** | 42% | **partially** — severe blooms shut down regardless; moderate blooms can be ridden through at reduced capacity if pretreatment is prepared: 1–2 days × 250k = **250–500k** |
| Extra CIP cycles (3 × 40k chemicals + 6 h offline each) | **307,500** | 34% | **yes — the most honest item:** prepared membranes don't collapse; 3 extra CIPs → 1–2 = **80–107k** |
| Membrane life consumed (3 CIPs × 1.25% of a ~4.7M SAR set) | **175,781** | 20% | follows the CIP count: **59–118k** |
| Energy penalty (+3% during the event) | 18,900 | 2% | marginal |
| Emergency coagulant + oxidant over-dose | 20,000 | 2% | marginal |

**The mechanism in one sentence:** the DAF that normally sits bypassed comes online 24–48 h before the plant's instruments would reveal the bloom — membranes never drink raw bloom water, filter runs hold instead of collapsing to 10–12 h, the CIP count drops, and moderate blooms are ridden through instead of turned into shutdowns.

**Claimed line (conservative):** **250–400k SAR per season** = one badly-timed production day avoided + 1–2 unnecessary CIPs avoided, across a season with 2–3 events. The modelled per-event total (400–725k) is shown for transparency; the model itself flags the 69% avoidable fraction as "would be over-claiming" and we obey it. The claimed range survives even if only half the mechanisms work.

**Payback:** subscription ≈ 180k SAR/yr (mid-capacity) → one correct decision (a saved day 250k + a saved CIP 40–60k) = **330k in one season** — **one correct decision per season pays for the year, with margin to spare; the anchor got STRONGER at the reduced price.**

---

## 3. The objections, answered with these exact numbers

- **"On what, exactly, are we losing?"** → the table in §2, line by line — production days and CIP cycles are the two big items, not vague "fouling."
- **"So your system just turns on the DAF we'd turn on anyway?"** → "The equipment is identical; the product is the 48-hour head start. Day-0 switch-on costs a low extra dose; day-3 discovery costs emergency dosing, collapsed filter runs, extra CIPs — and possibly a forced shutdown a prepared plant rides through."
- **"We barely shut down — why pay?"** → "You don't pay to stop shutdowns — you pay to stop the invisible losses: shortened filter runs, extra CIPs, season-long over-dosing. The free audit proves it first: if your records show no bloom cost, we say so and walk away."
- **"Prove the savings."** → "P4: we take 15–25% of what your own records confirm was avoided. No verified saving, no fee."
- **"What's your probability's accuracy?"** → "We hold no accuracy figure and won't invent one — the audit's deliverable is the calibrated threshold on your measured costs."
- **"Is the onset model real, or a slide?"** → "Measured on California, on data it never saw: **73.9% precision @ 61.5% recall, ROC-AUC 0.899, 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium** on a 572-day unseen holdout (`../machine learning/bloom-onset-poc/POC_REPORT.md`). It is **not** validated on your water yet — our satellite-only Gulf test failed honestly (NO-SKILL), which is exactly why your own **12–24 months of records is the test**."

---

## 4. Where each number's confidence sits

| Number | Grade | What upgrades it |
|---|---|---|
| 897k / 282k event model | **D — MODELLED, literature defaults** | one plant's real records (P0) |
| 250–400k/season claimed saving | **D — conservative derivation** | post-season verification against their CIP/downtime logs |
| Tier prices (P0–P4) | **C — ESTIMATED** | first signed contract |
| Buoy/sensor component ranges | **C — ESTIMATED market ranges** | vendor formal quotes at pilot time |
| Bloom climatology (28.8 yr, 2.84%, 63.1 µg/L) | **A/D — dataset A, our statistics D** | already reproducible (`data/scripts/bloom_event_stats.py`) |

---

*Claim discipline: no day-level event-forecast accuracy claims (the event forecast is consumed, not claimed); no treatment device — we sequence the plant's own equipment; nothing added to the treatment path; every number carries its grade; sensor pricing is ESTIMATED market order-of-magnitude (grade C) — a formal quote comes from vendors at pilot time.*
