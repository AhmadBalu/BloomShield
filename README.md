# 🌊 BloomShield

**A solar-powered smart buoy that detects and non-lytically treats harmful algal blooms at seawater desalination intakes.**

Built for **Miyahthon 3** — Water Production & Resource Sustainability track (Saudi Water Authority).

## Run the Frontend MVP

The Next.js / TypeScript command center is implemented with an interactive offline-capable map, centralized demo telemetry, a full bloom replay, and operator-authorized simulated treatment.

```sh
npm install
npm run dev
```

Open [localhost:3000](http://localhost:3000). The app starts in a clearly labeled healthy **DEMO** baseline. Press Play, watch the bloom approach, and review/authorize treatment when replay pauses. LIVE sources currently report UNAVAILABLE; no commands are sent to hardware.

Production: `npm run build` then `npm start`. Checks: `npm test`, `npm run typecheck`, `npm run lint`.

See [Frontend & Presenter Guide](docs/FRONTEND.md) and [Frontend Architecture](docs/ARCHITECTURE.md#6-implemented-frontend-mvp-september-2026).

---

## The Problem

Harmful algal blooms (HABs) are a live, recurring threat to seawater desalination, not a historical footnote:

- **September 2026:** Five of Israel's six coastal desalination plants shut down after a Nile Delta-origin algal bloom swept the Mediterranean — an event described by the national water utility as unprecedented.
- **2008–09:** The Cochlodinium polykrikoides bloom in the Gulf of Oman and Arabian Gulf forced multiple SWRO plants — including Fujairah 2 — into shutdowns lasting weeks to as long as four months, as pretreatment systems were overwhelmed and RO membranes faced severe fouling.

As Gulf and Red Sea sea-surface temperatures rise, these events are expected to become more frequent. Most desalination operators still react to blooms after they hit the intake, rather than detecting and managing them proactively.

## The Solution

BloomShield is a **single solar-powered buoy** deployed near the intake, combining detection and treatment in one physical unit:

| | Tier | What it does | Status |
|---|---|---|---|
| 🛰️📡 | **Tier 1 — Early Warning** | Fuses free Sentinel-3 / Copernicus Marine (CMEMS) satellite chlorophyll-a data with **on-buoy in-situ sensors** — dissolved oxygen, pH, temperature, turbidity — for continuous, real-time, ground-truthed bloom-risk prediction that doesn't depend on satellite revisit timing or cloud cover. | In development |
| 🔊 | **Tier 2 — Non-Lytic Ultrasound Aggregation** | An onboard ultrasonic transducer disrupts algal cells' buoyancy regulation, causing them to sink and aggregate away from the intake **without rupturing the cells** — no toxin release, no added chemicals. | Bench testing starting |
| ☀️ | **Power** | Solar panel + battery bank powers the sensor suite, telemetry, and duty-cycled ultrasonic treatment — no shore power or cabling required. | Design phase |

> **Why "non-lytic" matters:** conventional ultrasound treatment ruptures algal cells (lysis), which can release toxins and organic matter straight into the feed water. BloomShield's approach disrupts buoyancy instead of the cell wall — the algae sink out intact, not burst.

> **Why in-situ sensors matter:** satellite chlorophyll-a alone has revisit-time gaps and goes blind under cloud cover. On-buoy DO, pH, temperature, and turbidity readings fill those gaps with continuous ground-truth data and improve prediction accuracy beyond satellite data alone.

### How it fits together

```
Satellite (Sentinel-3/CMEMS) ──┐
                              ├──▶ Bloom-risk assessment
On-buoy DO/pH/temp/turbidity ──┘             │
                                Risk / approach threshold crossed
                                           │
                                Mitigation recommendation
                                           │
                                OPERATOR REVIEWS & AUTHORIZES
                                           │
                                Duty-cycled ultrasound response
                                           │
                                Continued local monitoring
```

### Roadmap (not built yet — the future vision)

- [ ] **Adaptive-depth intake** — variable-depth seawater intake engineering (MEDRC-documented, proven in GCC plants; integration play, not new R&D)
- [ ] **Microbubble DAF + chitosan polishing** — a natural-polymer alternative to conventional coagulants in dissolved air flotation pretreatment
- [ ] **Biomass valorization** — converting captured algal biomass into a circular-economy revenue stream

These are explicitly **not** part of the current MVP. They're the 12–18 month roadmap beyond the hackathon.

## Current Readiness

We're stating this bluntly because judges (and future users) deserve an honest baseline, not an inflated one.

| Metric | System (integrated buoy) | Tier 1 (sensing) | Tier 2 (ultrasound) |
|---|---|---|---|
| **TRL** (Technology Readiness) | 3–4 | 6–7 — individual sensors (DO/pH/turbidity) and satellite data pipelines are mature, off-the-shelf technology; the fusion model and physical buoy integration is the actual engineering work | 3–4 |
| **CRL** (Commercial Readiness, analog) | 2 | 4 | 1–2 |
| **IRL** (Investment Readiness, analog) | 1–2 | 3 | 1 |

Tier 1 and Tier 2 have never been built or tested together on one physical platform. Tier 2 specifically has no bench data of our own yet — that's our single biggest open risk, and closing it is the current top priority (see [Development Plan](#development-plan)).

**Known engineering considerations we're naming upfront, not hiding:**
- **Power budget** — the ultrasonic transducer must be duty-cycled (fired only when bloom-risk crosses a threshold), not run continuously, or the solar/battery budget breaks.
- **Biofouling** — sensors and the buoy hull will foul in bloom-prone water; standard marine mitigations (copper mesh, wipers) apply but add a maintenance line item.
- **Telemetry** — real-time data relay from an offshore buoy requires cellular, LoRa, or satellite comms depending on distance from shore; this is a design decision still open.

## Development Plan

- **Now – early Oct:** Build the Tier 1 dashboard (Sentinel-3/CMEMS ingestion + chlorophyll-a overlay); source sensor probes (DO/pH/temp/turbidity) and an ultrasound rig; run first bench trials on non-lytic parameters.
- **Oct (Riyadh + Rabigh camps):** Present dashboard + early bench data; refine parameters with mentor feedback; validate power-budget and cost assumptions.
- **Oct – Nov:** Scale up bench testing; integrate sensing + ultrasound into one detect-then-respond buoy demo; build the financial model.
- **Nov – Dec:** Freeze the build, rehearse the pitch, prepare demo backups.
- **14–16 Dec:** Final Hackathon, Jeddah.

## Why This Approach

- Sentinel-3/CMEMS data is free and publicly accessible — no proprietary data contracts required.
- On-buoy sensors are mature, off-the-shelf industrial hardware — low technical risk, real accuracy gain.
- Non-lytic ultrasound avoids both the toxin-release risk of lytic treatment and the added chemical load of coagulant-based pretreatment.
- Solar power makes the unit deployable without shore cabling — relevant for offshore intake points.
- The threat is current and proximate, not theoretical — see the live 2026 regional event above.

## Team

| Name | Role |
|---|---|
| Ahmad Balubaid | Feasibility & Platform Engineer & Leader |
| Mohammed Foad | Hardware Engineer |
| Ahmad Hakeem | AI/ML Engineer |
| Faisal alKhalili | Commercial / business lead |

## Status

🚧 Early-stage hackathon project — Digital Camp submission for Miyahthon 3, September 2026. The frontend demonstration is implemented. Live satellite/hardware integrations, the scientific fusion model, and marine treatment validation remain in progress. Demonstrated outcomes are simulated, not measured field results.

## License

TBD

---

*BloomShield — Water Production & Resource Sustainability Track — Miyahthon 3*
