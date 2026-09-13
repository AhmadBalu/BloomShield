# BloomShield — Feasibility Assessment

## Scope

BloomShield MVP for Miyahthon 3: a solar-powered buoy combining (1) satellite + in-situ sensor bloom prediction and (2) non-lytic ultrasound treatment, deployed near a SWRO desalination intake.

---

## 1. Readiness Scorecard

Using TRL (Technology Readiness Level, standard 1–9 scale) and CRL/IRL (Commercial/Investment Readiness, 1–9 *analog* scales — not official standardized scales, stated as such deliberately).

| Component | TRL | CRL | IRL | Notes |
|---|---|---|---|---|
| Satellite bloom data (Sentinel-3/CMEMS) | 8–9 | 4 | 3 | Mature, free, public infrastructure — pure integration |
| In-situ sensors (DO/pH/temp/turbidity) | 8–9 | 5 | 3 | Off-the-shelf industrial hardware |
| Sensor + satellite fusion model | 3–4 | 1–2 | 1 | Our actual engineering work — no model built yet |
| Non-lytic ultrasound (as a technology category) | **9** — proven and commercially deployed (LG Sonic MPC-Buoy, TRL 9, deployed globally, confirmed for salt water) | 5–6 (as sold today, for lakes/reservoirs/treatment plants) | 4 (established company, existing revenue) | **We are not inventing this. It exists and is proven.** |
| Non-lytic ultrasound **for SWRO marine intake conditions specifically** | **3–4** — no published or known validation at continuous high-flow, open-coastal conditions | 1–2 | 1 | **This is our actual technical risk — not "does ultrasound work," but "does it work fast/strong enough in this specific, harsher environment"** |
| Solar power system for buoy | 8–9 | 5 | 3 | Standard marine solar/battery engineering, well precedented (LG Sonic's own buoy proves this pattern works) |
| Physical buoy integration (sensors + transducer + solar on one hull, marine-rated) | 4–5 | 2 | 1 | Engineering integration work, not R&D — but not done yet |
| **System (as a marine-intake product)** | **3–4** | **2** | **1–2** | **Open the pitch with this number** |

---

## 2. The Honest Risk Statement

BloomShield is **not** inventing non-lytic ultrasonic algae control — that already exists at TRL 9 (LG Sonic's MPC-Buoy, deployed at scale, confirmed effective in salt water, confirmed non-toxic-release). What does not exist, as far as available evidence shows, is a **validated adaptation of this approach to the specific physical conditions of a SWRO desalination intake**: continuous high-flow drawdown, open coastal currents and wave action, and Gulf/Red Sea-specific bloom species — as opposed to the calm, enclosed lakes and reservoirs the existing commercial product targets.

This reframes the core hackathon bet precisely:
- ❌ Wrong framing: "We invented an ultrasonic algae buoy."
- ✅ Right framing: "A proven technology category exists for calm water; we are the first to validate and adapt it for the harsher, faster-flow marine intake environment that GCC/Red Sea desalination plants actually operate in, fused with regional satellite bloom prediction."

This is a narrower, more testable, and more credible claim — and it is exactly what the upcoming bench tests need to prove or disprove.

---

## 3. Competitive Landscape

| Player | What they do | Where they differ from BloomShield |
|---|---|---|
| **LG Sonic (MPC-Buoy)** | Solar buoy, real-time water quality monitoring, non-lytic ultrasound, TRL 9, deployed globally (lakes, reservoirs, drinking-water treatment plants); confirmed effective in salt/brackish/freshwater | Targets calm, enclosed water bodies, not open-coastal SWRO intakes; no confirmed marine desalination intake deployments found; no satellite-fusion prediction layer described in their published materials |
| **Conventional DAF/chemical pretreatment vendors** (Veolia, IDE, others) | Chemical coagulation + dissolved air flotation to remove algal biomass before RO membranes | Requires chemical dosing, higher opex, doesn't prevent the bloom from reaching the intake in the first place |
| **Satellite-only monitoring services** | Chlorophyll-a bulletins, bloom alerts | No in-situ ground-truth, no treatment capability, lower time-resolution and blind under cloud cover |

**Differentiation to state explicitly in every pitch:** marine-intake-specific validation + satellite/in-situ fusion + no chemical dosing + designed for the Gulf/Red Sea species and flow regime, not adapted from a lake product after the fact.

---

## 4. Feasibility Gaps to Close

1. **No bench data yet proving non-lytic parameters work at marine-intake flow rates.** This is the single most important open question — closing it (or honestly reporting a negative result) is the priority of the next 6 weeks.
2. **No named pilot partner.** MEDRC, SWCC, or a GCC desal operator — request an intro through Miyahthon mentors.
3. **No financial model yet.** Capex/opex per buoy, avoided-downtime savings, comparison to LG Sonic's published cost-reduction figures (>20% chemical consumption reduction in their reservoir deployments) as a reference point, not a direct transferable claim.
4. **Team skill-complementarity** must be documented per the rulebook before the first milestone.
5. **Regulatory/permitting** — marine deployment of buoys and underwater acoustic emissions near a desal intake; Saudi environmental compliance for both.
6. **Biofouling and power budget** — sensors and transducer housing will foul in bloom-prone water; ultrasound duty-cycling is required to protect the solar/battery budget. Both are known, solvable marine-engineering problems, not scientific unknowns — but they are unscoped as of today.

---

## 5. Bottom Line

System-level readiness is honestly TRL 3–4 / CRL 2 / IRL 1–2 **as a marine-intake product**, even though the underlying ultrasound technology itself is TRL 9 elsewhere. The entire feasibility case rests on one dated deliverable: bench-validated evidence, by early November, that non-lytic ultrasound parameters can be tuned to work under marine intake flow conditions. Everything else on the timeline is standard, low-risk engineering integration.
