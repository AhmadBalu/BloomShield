# BloomShield — Full Idea Document
### Miyahthon 3 — Water Production & Resource Sustainability Track

---

## 1. The Problem

Harmful algal blooms (HABs) are a live, escalating, and recurring threat to seawater desalination — not a historical footnote.

- **September 2026 (ongoing):** Five of Israel's six coastal desalination plants shut down after a massive algal bloom, traced to a Nile Delta origin, swept across the Mediterranean — an event Israel's national water company described as unprecedented, disrupting the country's primary drinking water source in real time.
- **2008–09:** The Cochlodinium polykrikoides bloom in the Gulf of Oman and Arabian Gulf forced multiple SWRO plants — including Fujairah 2 — into shutdowns lasting weeks to as long as four months, as pretreatment systems were overwhelmed by algal biomass and RO membranes faced severe fouling risk.

As Gulf and Red Sea sea-surface temperatures rise, these events are expected to become more frequent. Most desalination operators still react to blooms after they reach the intake — via satellite bulletins with multi-day lag or manual sampling — rather than predicting and managing them proactively at the point of greatest leverage: the intake itself.

## 2. Target Customer (ICP)

A mid-to-large GCC/Red Sea SWRO plant operator (e.g., a SWCC-type entity or IWP developer) with:
- Prior direct or regional exposure to HAB-driven shutdown risk
- Existing reliance on satellite-only or manual bloom monitoring, with no in-situ real-time layer
- No existing non-chemical treatment option at the intake stage
- Sensitivity to unplanned downtime costs and chemical opex

## 3. The Solution

BloomShield is a **single solar-powered buoy** deployed near the intake, combining detection and treatment in one physical unit:

- **Tier 1 — Early Warning:** Fuses free Sentinel-3/Copernicus Marine (CMEMS) satellite chlorophyll-a data with on-buoy in-situ sensors — dissolved oxygen, pH, temperature, turbidity — for continuous, real-time, ground-truthed bloom-risk prediction that does not depend on satellite revisit timing or cloud cover.
- **Tier 2 — Non-Lytic Ultrasound Treatment:** An onboard ultrasonic transducer disrupts algal cells' buoyancy regulation, causing them to sink and aggregate away from the intake **without rupturing the cells** — no toxin release into feed water, no added chemicals.
- **Power:** Solar panel + battery bank powers sensors, telemetry, and duty-cycled ultrasound — no shore power or cabling required, enabling offshore or remote intake deployment.

**Roadmap tiers (explicitly not built for this hackathon):**
- Adaptive-depth intake engineering (MEDRC-documented, already proven in GCC plants — an integration play, not R&D)
- Microbubble DAF + chitosan polishing (a natural-polymer alternative to conventional coagulants)
- Biomass valorization for circular-economy revenue

## 4. Why Now / Why Us

- Sentinel-3/CMEMS data is free and publicly accessible today — no proprietary data contracts required.
- The underlying non-lytic ultrasound technology category is **already proven at TRL 9** — commercially deployed by LG Sonic's MPC-Buoy in lakes, reservoirs, and drinking-water treatment plants globally, confirmed effective in salt water, confirmed non-toxic-release (cell walls remain intact).
- **The gap we are closing, honestly stated:** that proven technology has not been validated for the physical conditions of a SWRO desalination intake — continuous high-flow drawdown, open-coastal currents and wave action, Gulf/Red Sea-specific bloom species — as distinct from the calm, enclosed water the existing commercial product targets. Fusing it with regional satellite bloom prediction is also, as far as available evidence shows, undone.
- We are not claiming to invent ultrasonic algae control. We are claiming to be the first to validate and adapt a proven category for a harder, higher-stakes, underserved application.

## 5. Competitive Landscape

| Player | What they do | Where they differ from BloomShield |
|---|---|---|
| **LG Sonic (MPC-Buoy)** | Solar buoy, real-time water quality monitoring, non-lytic ultrasound, TRL 9, deployed globally; confirmed effective in salt/brackish/freshwater | Targets calm, enclosed water bodies (lakes, reservoirs, treatment plants); no confirmed marine SWRO intake deployments found; no satellite-fusion prediction layer in published materials |
| **Conventional DAF/chemical pretreatment vendors** (Veolia, IDE, others) | Chemical coagulation + dissolved air flotation to remove algal biomass before RO membranes | Requires ongoing chemical dosing and higher opex; treats the bloom after it reaches the plant rather than at the intake |
| **Satellite-only monitoring services** | Chlorophyll-a bulletins, bloom alerts | No in-situ ground truth, no treatment capability, lower time-resolution, blind under cloud cover |

## 6. Current Readiness (Blunt, System-Level)

| Metric | System (marine-intake product) | Underlying ultrasound tech (elsewhere) | Satellite + sensor components |
|---|---|---|---|
| TRL | 3–4 | 9 | 8–9 individually; fusion model 3–4 |
| CRL | 2 | 5–6 | 4–5 |
| IRL | 1–2 | 4 | 3 |

Full detail and risk statement in `FEASIBILITY.md`.

## 7. 90-Day Plan (to the October In-Person Camps and Beyond)

- **Now – early Oct:** Build the sensor+satellite fusion dashboard; source sensor probes and an ultrasound bench rig; run first non-lytic parameter trials.
- **Riyadh Camp (6–8 Oct) / Rabigh Camp (13–15 Oct):** Present dashboard + bench data; refine parameters with mentor feedback; validate power-budget and cost assumptions.
- **Oct – Nov:** Scale up bench testing toward simulated marine flow conditions; integrate sensing + treatment into one buoy-form demo; build the financial model.
- **Nov – Dec:** Freeze the build, rehearse the pitch, prepare demo backups.
- **14–16 Dec:** Final Hackathon, Jeddah — present validated (or honestly reported partial) results.

Full week-by-week calendar in `Plan.md`.

## 8. Business Model Sketch

- **Revenue:** capex sale or lease of buoy units per intake point, plus a data/monitoring subscription for the dashboard and predictive model.
- **Cost baseline for the pitch:** avoided-downtime savings, benchmarked against the Fujairah 2 (weeks-to-months of shutdown) and the live 2026 Israel event, versus estimated buoy capex + opex (finalized once bench data confirms real power draw and unit cost).
- **Reference point, not a direct claim:** LG Sonic reports over 20% reduction in chemical consumption in reservoir deployments after adopting their ultrasound system — a directionally useful comparator once BloomShield's own marine-intake data exists.

## 9. Team

| Name | Role |
|---|---|
| _TBD_ | Water / desalination engineering |
| _TBD_ | Remote sensing & data |
| _TBD_ | Commercial / business lead |

Skill-complementarity statement: [to be completed per Miyahthon rulebook requirement — justify why each member was selected and how their skills are distinct, not overlapping].

## 10. The Ask

- A mentor with acoustics, water-treatment R&D, or marine biology experience — our highest-value gap given Tier 2 is the primary technical risk.
- Lab bench access through Miyahthon's network to accelerate the marine-condition validation timeline.
- An introduction to SWCC, MEDRC, or a GCC desalination operator for eventual pilot access — not a signed pilot today, only a credible path to one.

---
*BloomShield — Water Production & Resource Sustainability Track — Miyahthon 3*
