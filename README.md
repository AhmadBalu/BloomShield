# 🌊 BloomShield

**Early detection + non-lytic in-situ treatment of harmful algal blooms at seawater desalination intakes.**

Built for **Miyahthon 3** — Water Production & Resource Sustainability track (Saudi Water Authority).

---

## The Problem

Harmful algal blooms (HABs) are a live, recurring threat to seawater desalination, not a historical footnote:

- **September 2026:** Five of Israel's six coastal desalination plants shut down after a Nile Delta-origin algal bloom swept the Mediterranean — an event described by the national water utility as unprecedented.
- **2008–09:** The Cochlodinium polykrikoides bloom in the Gulf of Oman and Arabian Gulf forced multiple SWRO plants — including Fujairah 2 — into shutdowns lasting weeks to as long as four months, as pretreatment systems were overwhelmed and RO membranes faced severe fouling.

As Gulf and Red Sea sea-surface temperatures rise, these events are expected to become more frequent. Most desalination operators still react to blooms after they hit the intake, rather than detecting and managing them proactively.

## The Solution

BloomShield is a **detect → respond** system operating at the seawater intake, before a bloom becomes a plant-wide shutdown:

| | Tier | What it does | Status |
|---|---|---|---|
| 🛰️ | **Tier 1 — Early Warning** | Dashboard built on free Sentinel-3 / Copernicus Marine (CMEMS) chlorophyll-a satellite data, giving operators days of lead time before a bloom reaches the intake. | In development |
| 🔊 | **Tier 2 — Non-Lytic Ultrasound Aggregation** | Uses ultrasound to disrupt algal cells' buoyancy regulation, causing them to sink and aggregate away from the intake **without rupturing the cells** — no toxin release, no added chemicals. | Bench testing starting |

> **Why "non-lytic" matters:** conventional ultrasound treatment ruptures algal cells (lysis), which can release toxins and organic matter straight into the feed water. BloomShield's approach disrupts buoyancy instead of the cell wall — the algae sink out intact, not burst.

### Roadmap (not built yet — the future vision)

- [ ] **Adaptive-depth intake** — variable-depth seawater intake engineering (MEDRC-documented, proven in GCC plants; integration play, not new R&D)
- [ ] **Microbubble DAF + chitosan polishing** — a natural-polymer alternative to conventional coagulants in dissolved air flotation pretreatment
- [ ] **Biomass valorization** — converting captured algal biomass into a circular-economy revenue stream

These are explicitly **not** part of the current MVP. They're the 12–18 month roadmap beyond the hackathon.

## Current Readiness

We're stating this bluntly because judges (and future users) deserve an honest baseline, not an inflated one.

| Metric | System (integrated) | Tier 1 | Tier 2 |
|---|---|---|---|
| **TRL** (Technology Readiness) | 3–4 | 6–7 | 3–4 |
| **CRL** (Commercial Readiness, analog) | 2 | 4 | 1–2 |
| **IRL** (Investment Readiness, analog) | 1–2 | 3 | 1 |

Tier 1 and Tier 2 have never been built or tested together. Tier 2 specifically has no bench data of our own yet — that's our single biggest open risk, and closing it is the current top priority (see [Development Plan](#development-plan)).

## Development Plan

- **Now – early Oct:** Build the Tier 1 dashboard (Sentinel-3/CMEMS ingestion + chlorophyll-a overlay); source ultrasound rig; run first bench trials on non-lytic parameters.
- **Oct (Riyadh + Rabigh camps):** Present dashboard + early bench data; refine parameters with mentor feedback; validate cost assumptions.
- **Oct – Nov:** Scale up bench testing; integrate Tier 1 → Tier 2 into one detect-then-respond demo; build the financial model.
- **Nov – Dec:** Freeze the build, rehearse the pitch, prepare demo backups.
- **14–16 Dec:** Final Hackathon, Jeddah.

## Why This Approach

- Sentinel-3/CMEMS data is free and publicly accessible — no proprietary data contracts required.
- Non-lytic ultrasound avoids both the toxin-release risk of lytic treatment and the added chemical load of coagulant-based pretreatment.
- The threat is current and proximate, not theoretical — see the live 2026 regional event above.

## Team

| Name | Role |
|---|---|
| _TBD_ | Water / desalination engineering |
| _TBD_ | Remote sensing & data |
| _TBD_ | Commercial / business lead |

## Status

🚧 Early-stage hackathon project — Digital Camp submission for Miyahthon 3, September 2026. No production code yet; this repo will track dashboard development and bench-test results as they're produced.

## License

TBD

---

*BloomShield — Water Production & Resource Sustainability Track — Miyahthon 3*
