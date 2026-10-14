# Buoy & Sensor Pricing + The Itemized Savings Ledger

**Doc-set revision:** v4.9 (Oct 13, 2026) · **Status:** pricing ESTIMATED (market order-of-magnitude, COTS vendor references, grade **C**) · savings **MODELLED** (grade **D**) until one plant's own records calibrate them (that is P0's job).

---

## 1. What a monitoring buoy + sensors actually cost (COTS — we build nothing, claim no novel sensor)

| Component | What it is | Market range (USD) | SAR ≈ (×3.75) | Reference vendors |
|---|---|---|---|---|
| Multiparameter sonde | The core instrument: turbidity, DO, pH, salinity, temperature in one probe | $8,000 – 20,000 | 30k – 75k | YSI EXO2/EXO3s, In-Situ Aqua TROLL 600, Eureka Manta |
| Chlorophyll-a optical sensor | Biomass proxy — the bloom quantity signal | $3,000 – 8,000 | 11k – 30k | YSI EXO OMO-W, Turner Cyclops-7 |
| Phycocyanin sensor | Cyanobacteria-specific pigment (brackish/freshwater influence signal) | $3,000 – 8,000 | 11k – 30k | same platforms |
| Buoy hull + solar + mooring | Float, battery/solar, anchor chain, navigation light | $10,000 – 35,000 | 38k – 130k | Fondriest/DataBuoy-class CB systems |
| Telemetry + logger + cloud | GSM/satellite modem, data logger, dashboard feed | $2,000 – 8,000 | 8k – 30k | Sutron, Campbell Scientific, vendor-included |
| Installation | Vessel day, mooring deployment, commissioning | $3,000 – 10,000 | 11k – 38k | local marine contractor |
| **TOTAL — complete monitored buoy** | | **$26,000 – 81,000** | **≈ 100k – 300k SAR** | |
| **TOTAL — sensor package only** (customer's existing buoy/structure) | sonde + chlorophyll (+phycocyanin optional) | **$11,000 – 28,000** | **≈ 40k – 105k SAR** | |

**Maintenance (the honest recurring cost):** biofouling in warm seas forces **sensor cleaning every 2–4 weeks during bloom season** (90-day anti-fouling intervals exist on premium sondes but degrade in high-biomass water); calibration 1–2×/year; battery/telemetry upkeep. Realistic service cost: **15–30% of hardware value per year** (≈ 15k–60k SAR/yr on a mid buoy). This is why we price P3 as hardware + **service contract**, not a one-off sale.

**How we sell it (P3, ESTIMATED):** sensor package for their own buoy/structure: **40k–120k SAR** + installation; complete monitored buoy: **100k–300k SAR** + **annual service contract**. Hardware margin ~10–20%; the profit is the service contract and the P1 subscription the local data pulls in. **P3 exists only for no-coverage markets — Saudi is excluded (the NCEC 35-buoy network exists, E25).**

---

## 2. What the plant actually loses per bloom event — itemized, not hand-waved

Modelled worked example (FCI_MODEL §6, plant 100,000 m³/d, tariff 2.5 SAR/m³, **10-day moderate bloom, baseline/unprepared response**):

| # | Cost item | SAR | Share | Why it happens |
|---|---|---|---|---|
| 1 | **Production loss** — 6 days at 25% capacity | **375,000** | 42% | throttled or shut when the bloom overwhelms un-prepared pretreatment |
| 2 | **Extra CIP cycles** — 3 additional chemical cleans (40k each) + 6 h offline each | **307,500** | 34% | membranes foul fast in bloom water; each clean = chemicals + downtime |
| 3 | **Membrane life consumed** — 3 extra CIPs × 1.25% of a ~4.7M SAR membrane set | **175,781** | 20% | every chemical clean ages the membranes |
| 4 | Energy penalty (+3% specific energy during the event) | 18,900 | 2% | fouled filters = higher pumping pressure |
| 5 | Extra coagulant (10 mg/L for 10 days) + oxidant | 20,000 | 2% | emergency over-dosing |
| | **TOTAL per unprepared event** | **≈ 897,000 (≈ $239k)** | 100% | |

**Same event, prepared response (pretreatment pre-dosed, DAF online, throttling started early): ≈ 282,000 SAR.**

---

## 3. What we actually save them — itemized by mechanism (the honest claim)

| Mechanism | What changes | Modelled saving per event (SAR) |
|---|---|---|
| **Earlier pretreatment switch-on** — DAF that normally sits bypassed comes online on a forecast, 24–48 h before instruments would reveal the bloom | membranes never drink raw bloom water → **filter runs hold** instead of collapsing to 10–12 h | enables both rows below |
| **Fewer CIP cycles** — 3 extra → 1–2 | 1–2 × (40k chemicals + 6 h downtime) | **80,000 – 107,000** |
| **Less membrane life consumed** — follows the CIP count | 1–2 × 1.25% × 4.7M | **59,000 – 118,000** |
| **Production days saved — moderate blooms only** | a prepared plant can ride out a *moderate* bloom at reduced capacity instead of an emergency shutdown: 1–2 days × 250k | **250,000 – 500,000** *(severe blooms still shut down — we never claim those)* |
| Lower emergency over-dose + energy | precise dosing vs panic dosing | ~10,000 – 20,000 |
| **TOTAL per event** | | **≈ 400,000 – 725,000 modelled** |

**What we claim out loud — the conservative line:**
> **SAR 250,000 – 400,000 per season** = one badly-timed production day avoided + 1–2 unnecessary CIPs avoided, across a season with 2–3 events. We do **not** pitch the 69% avoidable-fraction — the model flags it as "would be over-claiming" and we obey it. The claimed range survives even if only half the mechanisms work.

**The subscription math (P1, mid-capacity):** 15–35k SAR/month ≈ **300k SAR/year**. One avoided production day (250k) + two avoided CIPs (80k) = **330k in one season** — **one correct decision per season pays for the year.** And the entry is free: the P0 retrospective reads their own records and replaces every modelled number above with **their measured** C_fa and C_hit — if their records show no bloom cost, we say so and walk away. Share-of-savings tier (P4, 20–30% of verified avoided cost) exists for "no budget" objections: **no verified saving, no fee.**

---

## 4. Why the buoy matters for the prediction itself

The satellite layer is free but has three measured gaps: **clouds** (chlorophyll valid on only 48% of days), **4 km pixels** (an intake is a point), **~1–2 day latency** (Sentinel-3/MODIS NRT cut this to hours, clouds remain). A local buoy closes all three for one location: continuous, sub-hourly, at the intake, in all weather. **The buoy's data feeds the prediction — which is why P3 is "hardware + service" sold into no-coverage markets, and why in Saudi the right first move is an agreement to consume the existing NCEC network (E25) rather than buying iron.**

---

*Claim discipline: no day-level event-forecast accuracy claims (the event forecast is consumed, not claimed); no treatment device — we sequence the plant's own equipment; sensor pricing is ESTIMATED market order-of-magnitude (grade C) — a formal quote comes from vendors at pilot time; every savings figure is MODELLED (grade D) until the P0 retrospective calibrates it on one plant's records.*
