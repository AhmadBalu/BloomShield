# Sensor Budget — Two Versions
### What to buy to make BloomShield work well — "Good Enough" vs "Best"
*All prices are street ESTIMATES from vendor pages, published price tables and equipment records (see SAUDI_SENSING_STACK.md for sources). Nothing here is a quote. Free sources (satellites, ERA5 winds, Copernicus, OC-CCI) are assumed in both versions — they are never bought.*

---

## VERSION A — "Good Enough" (the working-model version)

**Goal: train and run the ML model on the plant's own water, clear 70%+ precision with intake-local data.**

| Item | What / model example | Cost (est.) | Why it's on this list |
|---|---|---|---|
| 1 | Intake chl-a fluorometer (Turner Cyclops-6K class, or Seapoint) | **$4,000–7,000** | THE core sensor: kills the distance tax; trains the model on the intake's own water |
| 2 | Turbidity — **where the plant's SCADA exposes it** (unconfirmed; audit first) | **$0 if present**, else $300–1,500 logger | Ground-truth link to pretreatment load |
| 3 | Shore-cable mooring line for the fluorometer 50–100 m offshore (weighted line + junction box + comms piggyback on plant SCADA) | **$5,000–10,000** | Deploy without a buoy; plant power/comms already there |
| 4 | Antifouling: copper/UV wiper for the sensor face | **$1,000–2,000** | 40°C, 40 PSU, high-UV — without this the sensor dies in months |
| 5 | Weekly lab sampling: TEP + microscopy species ID (SWCC/KAUST labs) | **$3,000–8,000 /yr** | Label upgrade — the only lever that fixes the proxy-label ceiling |
| 6 | Engineering time: SCADA integration + data pipeline | **in-house** | — |
| | **CAPEX total** | **≈ $10,000–19,000** | |
| | **OPEX /yr** | **≈ $3,000–8,000** | |

**Expected performance:** precision 70–75% at the plant-relevant operating point (based on measured Carlsbad ladder + flux features if validated). Not included: buoy, HF radar, IFCB, nutrient analyzers — none of them improve day-level precision; they buy lead time and ETA instead.

## VERSION B — "Best" (the full early-warning system)

Everything in Version A, plus the layers that buy lead time, heading, ETA and species truth:

| Item | What / model example | Cost (est.) | What it buys |
|---|---|---|---|
| A1–A4 | the entire Good-Enough hardware core | **$10,000–19,000** | the working model |
| 5 | Weekly lab sampling upgraded: TEP + species + toxin screen (LC-MS outsourced quarterly) | **$8,000–15,000 /yr** | operational ground truth |
| 6 | Offshore buoy (YSI/Xylem sonde class) 2–5 km out: chl + turbidity + nitrate + pH/DO + met | **$25,000–80,000** | true lead time; the nutrient precursor signal |
| 7 | MFI-UF (15/150 kDa) fouling-index loop at pretreatment (IHE Delft method) | **$10,000–20,000** | converts warning into a fouling-RATE forecast — the desal-specific differentiator |
| 8 | HF radar surface currents | **$0 — data agreement with KAUST/SAKMEO** (Rabigh–Thuwal footprint; $150–250k×2 only if buying NEW sites outside coverage) | measured currents → trajectory layer accuracy (±8 km @ 24 h vs ±15–20 km wind-only) |
| 9 | Copernicus/OC-CCI/Sentinel/VIIRS/MODIS/ERA5 data | **$0** (verified keyless / free registration) | satellites, winds, climatology |
| 10 | Imaging FlowCytobot (McLane) — optional species truth at scale | **~$150,000** (skip in year 1; manual microscopy covers it) | autonomous species ID; the 80% unlock |
| | **CAPEX total (without IFCB)** | **≈ $45,000–120,000** | |
| | **OPEX /yr** | **≈ $10,000–20,000** | |

**Expected performance:** 73–78% episode-level dispatch precision; heading correct >85% (24 h) where radar coverage exists; lead time of days-to-weeks at the intake.

## Expected performance numbers (estimates, with basis)

| Version | Alert precision | Recall | Episode (DISPATCH) precision | Basis |
|---|---|---|---|---|
| Free satellite+SCADA only (no purchase) | 55–65% | 45–60% | 60–70% | satellite-proxy labels cost skill (dust, masking, 4-km pixels); anchored on Carlsbad measured drop when features degrade |
| **Version A (good enough)** | **70–75%** | 50–60% | **73–78%** | Carlsbad measured 73.9% with pier-at-35-km data; intake-local data removes the distance tax (+2–5 pts); CUSUM adds ~4 pts at episode level (measured there) |
| **Version B (best)** | **73–78%** | 55–65% | **78–85%** | A + species/TEP labels cleaning the target (+1–3 pts) + true local lead-time features (+1–2 pts); ceiling arithmetic caps per-day precision near 79% at AUC 0.89 — episode-level is where B's gain shows |

These are ESTIMATES anchored on measured results (73.9% same-site, 73% dispatch, 58% transfer with zero-label recalibration, +0.009 AUC from extra physical channels = the negative that justifies not buying more channels). Per the no-invented-numbers rule: every figure traces to either a measured run or a published anchor; nothing above has been measured on Saudi data yet — the free audit is what converts these estimates into plant-specific numbers.

## The decision rule (what we tell the plant)

- Start with the **15k audit** of their SCADA history (free for us to run — P0). It tells everyone which version they actually need.
- If their intake history is clean and long enough → Version A alone likely clears the target. **Buy nothing until the audit says so.**
- Version B is justified only after one season of operating Version A with a measured saved-event.

## Honest footnotes
- Dollar figures are ESTIMATES compiled from published price tables (Park et al. 2023 sensor comparison, Rutgers equipment records, vendor pages). Flagged per the no-invented-numbers rule.
- Prices exclude shipping, installation labor, permits (CITC licensing only if NEW radar sites), and plant-side engineering.
- The audit itself is the cheapest "sensor": it converts existing data into model skill without buying anything.


---

## Price verification pass — 30 October 2026

Checked the Version A / Version B estimates against live vendor listings. Result: **the estimates
hold**, with one procurement problem that needs fixing before you buy.

### ⚠️ The named fluorometer is discontinued

**The Turner Designs Cyclops-7F was discontinued effective 28 April 2025** (per Turner's own product
page: *"After more than two decades of trusted service, we are officially retiring our Cyclops line
of submersible fluorometers."*). This doc names a "Turner Cyclops-6K class" sensor — that lineage is
being retired. **Do not put a Cyclops model number on a purchase order without confirming
availability.** Substitutes, all currently listed:

| Instrument | Listed price | Source | Note |
|---|---|---|---|
| **Sper Scientific Online Digital Chlorophyll A Sensor** | **$3,946.48** | sperdirect.com (listed) | in-line/online, the cheapest verified chl-a option |
| **In-Situ Aqua TROLL 600** multiparameter sonde | **$4,695.00** | LakeTech (authorized distributor, listed) | 5-port, 4 interchangeable sensors + wiper; chl-a is one sensor port — buys turbidity/pH/DO in the same box |
| **In-Situ Aqua TROLL chlorophyll a sensor** (SKU 0038900) | quote only | in-situ.com | add-on port for the 600 |
| **Seapoint Chlorophyll Fluorometer (SCF)** | quote only | seapoint.com / General Oceanics / HYDRO-BIOS | the long-standing low-power in-situ standard; still in production |
| **bbe moldaenke AlgaeOnlineAnalyser II / microLAN ALGcontrol** | quote only | bbe-moldaenke.de, instrumenthive.com | online algae **class** discrimination, not just chl — higher tier, likely well above the budget band |

**Consequence for Version A:** the $4,000–7,000 line item is **realistic** — a listed $3,946 online
chl-a sensor sits inside it, and the $4,695 Aqua TROLL 600 also sits inside it *while adding the
turbidity/pH/DO the plan currently assumes comes free from SCADA*. The Versions do not change.

### Satellite: the money is in the wrong place

A commercial satellite purchase does **not** buy what this model runs on, and should not be in the
budget:

- **The chlorophyll-a instruments are already free.** Sentinel-3 OLCI, MODIS/Aqua, VIIRS and PACE
  are the ocean-colour sensors that actually retrieve chl-a, at 300 m–1 km. All free, keyless or
  free-registration. This doc already assumes them and correctly says they are *"never bought."*
- **Commercial high-resolution imagery does not give you chlorophyll.** PlanetScope is ~3 m
  multispectral imagery, **not an ocean-colour product** — you would have to derive a chl-a proxy
  yourself, from bands not designed for it. Planet's monitoring tiers are sold in credits
  (7,000 credits/month ≈ ~200 km²/month of streaming tiles; 40,000 ≈ ~1,000 km²/month), priced on
  contact-sales, and none of it is validated chl-a.
- **We already measured that this does not work.** The Saudi satellite-only box scored **AUC 0.545
  against a 0.614 persistence baseline** — it *lost to a naive baseline* — because daily coastal
  satellite chlorophyll is noise-dominated (lag-1 autocorrelation **0.24**, against **0.83** for the
  pier record). The literature agrees on the split: satellite's value is **spatial** (patch
  detection, drift/trajectory — HABNet's spatiotemporal datacube, the Red Sea atlas algorithm, the
  Lagrangian-trajectory early-warning work), **not** point-wise daily prediction.

**Therefore: budget $0 for satellite.** Put the money into the intake chlorophyll record, which is
the only input that has ever carried this model.

### The binding constraint is time, not money

The California result rests on **13+ years of daily chlorophyll-a** (Newport Beach Pier, 2013→).
A sensor bought today starts recording today. **You cannot buy history** — which is why the free
audit of the plant's existing SCADA records is the critical path, and why the standing advice in
this doc is correct: *"Buy nothing until the audit says so."*

### Still excluded from every figure above

Shipping and import duty, installation labour and boat time, **permits and CITC licensing** (only if
new radar sites are built), plant-side engineering, antifouling/wiper replacement and recalibration,
and the weekly lab sampling OPEX. Add these before presenting a total.
