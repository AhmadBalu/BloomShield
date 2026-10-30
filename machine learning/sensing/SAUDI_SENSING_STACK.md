# BloomShield Sensing Stack — Saudi Edition: Ideal, Budget, Free
### What sensors / satellites / information make bloom early warning work at a Saudi SWRO intake
*Researched + live-verified Oct 2026. Companion to HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md and IDEAL_SENSOR_SATELLITE_STACK.md (the California general version). Every price = ESTIMATE; every "verified" = live-tested keyless during this research.*

---

## 0. The three headline discoveries (change the whole Saudi plan)

1. **Saudi Arabia already has an HF radar network.** SAKMEO installed CODAR SeaSondes at **Rabigh (Coast Guard station) and KAUST, Thuwal** in 2015 — 16.14 MHz, 3-km resolution, ~100 km range, hourly surface currents, feeding the PORTUS system. This was assumed missing; it exists. Cost to BloomShield: **a data-access agreement, not $150k.** (Coverage is the Rabigh–Thuwal footprint; plants further south, e.g. Shuqaiq, are outside it today — SAKMEO has stated expansion plans.)
2. **Chlorophyll is NOT standard in SWRO intake suites** (Saudi NWC Desal Code / SCADA specs: turbidity, pH, T, conductivity, ORP, SDI, DO, chlorine — no chl). The fluorometer is genuinely additive — and a **Saudi-validated precedent exists: the SpectroMarine EEM sensor piloted 6 months at WTIIRA, Jubail** (Frontiers in Water 2025), zero fouling in 5 months. Our own target organization already hosted the exact sensor category we recommend.
3. **The publication gap is total: no continuous, instrumented HAB monitoring has ever been published at ANY Saudi/GCC SWRO intake** — every regional study uses satellite composites + grab samples. One 12-month pilot (satellite + intake chl/TEP + MFI-UF, co-located) is the first ever, and is itself a publishable validation asset.

## 1. The data layer (free, verified for Saudi waters)

| Rank | Source | Endpoint | Res. | Record | Verified |
|---|---|---|---|---|---|
| 1 | Sentinel-3A/B OLCI chl | coastwatch.noaa.gov/erddap/griddap/noaacwS3AOLCIchlaDaily (+ S3B) | ~300 m–1 km | 2016→ | **live, keyless** |
| 2 | VIIRS chl — NOTE: old `nesdisVHNSQchlaDaily` ID is DEAD; replacement `noaacwN20VIIRSchlaDaily` | coastwatch.noaa.gov/erddap | ~750 m–1 km | 2012→ (N20: 2018→) | **live, keyless** |
| 3 | MODIS-Aqua chl | coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1chla1day_R2022NRT (moved hosts; 3-bracket syntax, no altitude axis) | 4 km | 2002→ | **live, keyless** |
| 4 | CMEMS OC L3 NRT chl | marine.copernicus.eu `OCEANCOLOUR_GLO_BGC_L3_NRT_009_101` (free account) | 4 km | ongoing | catalog-confirmed |
| 5 | OC-CCI reprocessed chl — **29-year record, the Saudi climatology backbone** | oceancolour.org (PML THREDDS) / CEDA | 4 km (1 km chl) | 1997→ | URLs verified |
| 6 | HYCOM currents | tds.hycom.org/thredds/dodsC/GLBy0.08/latest | 0.08° | archive+forecast | **live** — ⚠️ Red Sea circulation known-poor; qualitative only |
| 7 | CMEMS PHY forecast currents (better than HYCOM for Red Sea) | `GLOBAL_ANALYSISFORECAST_PHY_001_024` | 0.083–0.25° | forecast+archive | free acct |
| 8 | NASA PACE OCI hyperspectral | pace.oceansciences.org / Earthdata | ~5 km | Mar 2024→ | live — only ~2.7 yr; add-on for *phytoplankton community* discrimination |
| 9 | ERA5/marine winds+waves | marine-api.open-meteo.com | 10 km | archive+forecast | **live, keyless** (tested at Shuqaiq + Ras Al Khair) |
| 10 | KAUST Red Sea Marine Data Catalog | integrated-reef-fisheries-lab.github.io/red-sea-catalog | MODIS chl + in-situ | varies | page live |

**Critical regional science caveat (must-cite):** standard OC3/OC4 chl algorithms **systematically overestimate chl in the Red Sea** (excess CDOM per unit chl — Brewin, Raitsos, … Burt Jones & Hoteit, *Remote Sens. Environ.* 165:64–85, 2015, who released regional per-sensor algorithms). Any Saudi satellite layer must use the Brewin correction or it's scientifically indefensible. Gulf side: dust + turbid shallow shelf is worse; regional algorithms less mature.

**The Saudi data gap vs California:** California had a 13.8-yr daily pier fluorometer + dense public HF radar. Saudi has **zero keyless public shore-station chlorophyll, no public real-time HAB feed** — every Saudi "pier" is a satellite pixel. Validation history must come from OC-CCI 1997→ (climatology) + the plant's own intake (P0). Also: no public HF radar outside Rabigh–Thuwal.

**Validation anchor events:** Shuqaiq Aug 2021 (reddish-brown bloom, fish kills, RO suspended, **−28% production**, SDI-driven pretreatment clogging) for the Red Sea; **2008–09 Gulf Cochlodinium** (Richlen et al. 2010, Harmful Algae — 8+ months, ~650 t fish killed, GCC-wide desal shutdowns) for the Gulf (Ras Al Khair/Jubail targets). Kuwait: 50 blooms 2004–2017 (Al-Yamani & Saburova 2019). The Gulf has the stronger published record — Gulf plants are the better first-validation site.

## 2. What actually kills an SWRO plant — and what warns earliest

Mechanism chain (Villacorte et al. 2015, *Desalination* 360:61 + 2022 fouling-control review): algal cells → pretreatment overload (DAF/UF run-length collapse, coagulant demand spike) → released **AOM/TEP (transparent exopolymer particles, acidic polysaccharides)** pass pretreatment → organic/biofouling of RO. Shuqaiq 2021 died at exactly this step.

**The counterintuitive finding we must own in the pitch:** *bulk chlorophyll is a lagging, imperfect proxy.* The literature-validated early-indicator cascade is:

```
satellite chl (days–weeks lead, regional-corrected)
   → intake chl + TEP (days lead)          ← TEP ~10x more sensitive than chl
      → MFI-UF (15/150 kDa) + SDI (hours)  ← converts warning into fouling-RATE forecast
```

TEP (Villacorte 2013) and LC-OCD biopolymers (Salinas Rodríguez / IHE Delft) lead chlorophyll as *operational* warnings; MFI-UF predicts particulate fouling rate in full-scale RO. Our chl-based model is the earliest-*available* layer, not the earliest-*actionable* one — say exactly that; it preempts the best technical objection.

## 3. The instrument stack — ideal / budget / free

| # | Instrument | IDEAL (street est.) | BUDGET alternative | FREE? | At the plant? (UNVERIFIED — audit first) |
|---|---|---|---|---|---|
| 1 | **Chl-a fluorometer** (core signal) | Turner **Cyclops-6K** ~$6–7k (⚠️ Cyclops-7F discontinued Apr 2025); packaged TDH-CF-200 intake monitor ~$10–20k | Seapoint ~$3.8k; **DIY open-source builds: $59–150** (Park et al. 2023 / Leeuw & Boss 2013, 0.1 ppb functional resolution) | — | ❌ **No** (the gap BloomShield fills) |
| 2 | Turbidity | inline ISO7027 ~$2–4k | cheap NTU logger $300–1.5k | — | ❓ **assumed, not confirmed** — likely via SCADA |
| 3 | CTD/salinity | AML-3 ~$7–12k | **OpenCTD $370–600 build** (±0.1 °C, 1% salinity) | — | ❓ **assumed, not confirmed** |
| 4 | pH + DO | Hach flow assembly $2–5k | — | — | ❓ **assumed, not confirmed** |
| 5 | fDOM/CDOM | Cyclops-6K FDOM channel ~$7k | piggyback same body — near-free marginal | — | ❌ |
| 6 | Offshore node | turnkey buoy $25–80k | **shore-cable mooring: $5–15k** (weighted line, 50–100 m offshore, plant power + SCADA) — the realistic Saudi choice | — | — |
| 7 | Nutrients (precursor) | SUNA V2 nitrate $20–30k (ISEs <$2k exist but drift badly at 40 PSU — trend only); phosphate: no good cheap in-situ | **weekly lab sampling $20–75/sample ≈ $2.5–4k/yr** — cheaper than any analyzer, standard at SWCC/KAUST labs | ~ | ❌ |
| 8 | Species ground truth | IFCB ~$150k / FlowCam ~$80–120k | **manual microscopy by lab tech: $5–10k/yr** + $5–15k rig; eDNA ~$100–250/sample quarterly | — | ❌ |
| 9 | HF radar currents | new CODAR site $150–250k ×2 (two sites needed for vectors) | **SAKMEO/K AUST data agreement: ~$0** (inside Rabigh–Thuwal footprint) | ✅ | n/a |
| 10 | Satellites (chl, currents, winds) | Sentinel-3/VIIRS/MODIS/HYCOM/ERA5 | — | ✅ **all free, verified** | — |

**Saudi-environment engineering flags:** titanium/PVDF housings (not plastic), active antifouling (UV lamp or copper), shaded ventilated enclosures, IP66+ dust rating, expect shortened calibration intervals at 40 °C / 40 PSU. Cite the WTIIRA Jubail pilot as the de-risking precedent.

## 4. The three build tiers

### TIER A — FREE (what BloomShield ships at zero hardware cost)
**the plant's own existing SCADA channels** (turbidity, SDI, temperature — the plant logs these anyway) are the model's input. Satellites, currents and ERA5 winds are **monitoring and context only**: the 2026-10-15 sweep measured every free add-on as noise (wind rejected on a 4-pier replication; Kd490 +0.0054 p=0.70; SPM +0.0031 p=0.65), and the Gulf satellite-only replication returned no skill (holdout AUC 0.545 vs persistence 0.614). 69%-class precision is reachable *if* the plant has ≥2–3 yr of intake history. Climatology, patch tracking and the satellite stack remain free and verified — they map and explain, they do not predict onset.

### TIER B — BUDGET (~$15–30k capital, the recommendation)
Tier A **plus**: one chlorophyll-a fluorometer (Seapoint SCF / In-Situ Aqua TROLL class — **⚠️ the Turner Cyclops line is retired**) + the plant's turbidity + OpenCTD on a **shore-cable mooring** (~$10–15k hardware), weekly lab nutrient sampling (~$3k/yr), microscopy species program ($5–10k/yr). This covers the land-mask blind band, gives true lead time, and starts the species-label record. SAKMEO radar via agreement where footprint reaches.

### TIER C — IDEAL (the fully-instrumented plant)
Tier B **plus**: offshore buoy with nutrient analyzer + fDOM, MFI-UF loop at pretreatment (the fouling-rate forecast — the genuinely novel operational layer), FlowCam/IFCB species ID, HF radar agreement as primary current source, PACE community discrimination as it matures. This is the version that ends bloom-driven shutdowns outright.

## 5. The regulatory angle (honest)

SWCC became the **Saudi Water Authority** (Cabinet Resolution 918, May 2024): regulator + operator, licensing + compliance regimes. **No HAB-specific intake monitoring mandate exists today.** That's a gap to *shape*, not a requirement to cite: the pitch is "SWA resilience rules are coming; BloomShield is the cheapest evidence-based way to be ahead of them." Never claim a current regulatory requirement — it would be false and checkable.

## 6. Bottom line

- **Free stack is real and Saudi-complete** (satellite + models + winds, all verified live today) — with the Brewin correction mandatory. It serves the monitoring/climatology layer; the measured negatives above mean none of it belongs in the onset model.
- **The one thing money must buy is an intake fluorometer** ($4–7k street; $59–150 DIY exists as a demonstration-scale fallback) because Saudi has no public pier data and the satellite cannot see the last 5 km.
- **TEP/biopolymers + MFI-UF are the earliest actionable warnings** — chlorophyll is the earliest *available* one; the pitch must say both.
- **Nobody has ever run this chain continuously at a Saudi/GCC SWRO intake** — one pilot plant makes BloomShield the first, and that pilot is the validation asset no competitor can shortcut.
