# What information we still lack, and which agency holds it

Compiled 30 Oct 2026. Grounded in our own docs (`PROBLEM_STATEMENT`, `SAUDI_SENSING_STACK`,
`CURRENT_DECISION_LAYER_SAUDI`, `HARDWARE_BUOY_PRICING_SAVINGS`) plus the NCM API review
(`NCM_API_SOURCE.md`).

## The short answer

**Almost none of what we still need is in a national open-data catalogue.** The load-bearing
items live *inside the plant* and behind *one regulator*. The Saudi open-data "Real-Time API"
list is a **business-and-records catalogue** — it contains the environment *ministry* but not the
environmental *data* we need.

## 1. The things we still lack

| # | What we need | Why it matters | Priority |
|---|---|---|---|
| 1 | **Intake water-quality history** — chlorophyll, turbidity, SDI, temperature, at the intake | This is the training label AND the predictive signal. Everything else is context. | **Critical** |
| 2 | Pretreatment dosing logs + CIP (clean-in-place) records | Reconstructs what the plant actually did; calibrates the counterfactual | High |
| 3 | Outage / reduced-output records | Gives the measured event cost, not a modelled one | High |
| 4 | **The cost pair** — tariff, production-loss rate, chemical spend, membrane-set cost | The cost-loss threshold (p*=9%) is only real once these are the plant's own numbers | **Critical** |
| 5 | Species identity + toxin concentrations | Determines *which* response is right; our forecast does not cover it | Medium |
| 6 | Currents and sea state at **intake scale** (last 5 km) | The land-mask blind band; satellite cannot see it | Medium |

## 2. Who holds it

| Need | Who holds it | On the open-data list? | Access route |
|---|---|---|---|
| Intake water-quality history (1) | **The plant operator** — SWCC, restyled **Saudi Water Authority (SWA)** per Cabinet Resolution 918, May 2024 | **No** | Pilot / data-sharing agreement — the free retrospective audit |
| Dosing + CIP logs (2) | Plant operator + its O&M contractor | No | Same agreement; usually commercially sensitive |
| Outage records (3) | Plant operator; MEWA publishes only sector-level statistics | No | Same agreement |
| The cost pair (4) | Plant commercial / finance function | No | Same agreement — needs a commercial contact, not a technical one |
| Species + toxins (5) | **NCW** (National Center for Wildlife); **MEWA**; **KAUST** (Red Sea research); **SFDA** for shellfish toxins | **No** (MEWA is listed, but not this data) | Research collaboration — KAUST is the realistic route |
| Waves, SST, salinity, currents, dust/AOD (6) | **NCM** | **Yes** | Free API test account — already in progress |
| HF-radar surface currents | SAKMEO; KAUST (Thuwal) | No | Data agreement; hardware already exists at Rabigh and Thuwal |
| Nutrient sources — agriculture, runoff, aquaculture | **MEWA** (licensing, fisheries) | **Yes** | Open data is animal/site *counts*, not nutrient *loads* |
| Coastal geology + bathymetry | **Saudi Geological Survey** | **Yes** | On the list |
| Agriculture / land-use statistics | **GASTAT** | **Yes** | On the list |
| Regulatory limits, monitoring mandates | **SWA** (regulator *and* operator); MEWA (EIA, discharge) | No | Public regulation. Our docs already state **no HAB-specific intake mandate exists today** |
| Ballast-water / shipping vectors | MAWANI (ports); Transport General Authority | No | Not required for the model |

## 3. On your list vs missing from your list

**On the list and genuinely useful:** NCM · MEWA · SGS · GASTAT

**On the list but not HAB-relevant:** KAPSARC · SAMA · Royal Commission for Riyadh City ·
Ministry of Media · the health bodies · every business/legal registry (MoC, MoJ, Chambers,
Wathq, Saudi Business Center)

**Not on the list, and the important one:** the **plant operator (SWA / SWCC)** — plus NCW, SFDA,
SAKMEO, KAUST and MAWANI.

## 4. The conclusion

The single most valuable dataset in this project — **the plant's own intake record** — is not
published by any agency, and will not be. It is commercially sensitive operational data held by
the operator. That is exactly why:

- the **free retrospective audit is the critical path**, not a formality;
- **no amount of open-data mining closes the gap**; and
- the honest pitch is *"give us your logs"*, not *"we found public data"*.

The agencies can supply the **forcing layer** (NCM) and the **context** (MEWA, SGS, GASTAT).
They cannot supply the **signal**.
