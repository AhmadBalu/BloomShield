# Data Sources — Complete Reference

*Every data source for the project, with access method, cost, coverage, and verification status. Live-tested by us unless marked otherwise. Last verified: 2026-10.*

---

## Legend

- **FREE** = no cost, no key | **FREE-REG** = free, email registration | **PAID** = costs money
- ✅ = we pulled data through it successfully | ⚠️ = known trap

## 1. In-situ station data (the ground truth layer)

| Source | Data | Cost | Access | Status |
|---|---|---|---|---|
| **SCCOOS** (Southern CA Coastal Ocean Observing System) | daily pier chl fluorescence + temp, 13+ yr | FREE | sccoos.org + coastwatch ERDDAP tabledap | ✅ our primary (Newport Beach Pier, 3,887 days) |
| **CalHABMAP** | CA pier/HAB sampling network | FREE | calhabmap.org | verified |
| **SCCOOS expanded streams** | salinity, pH, O₂, pressure, sigma-t | FREE | same ERDDAP | ✅ tested — no model gain (documented) |
| CMEMS in-situ collections | global buoy/float chl, sparse | FREE-REG | data.marine.copernicus.eu | validation points only, too sparse for training |
| Saudi coastal stations | — | — | **none public** | the market gap |

## 2. Satellite ocean color (the eyes)

| Source | Resolution / span | Cost | Access | Status |
|---|---|---|---|---|
| **Sentinel-3A OLCI** `noaacwS3AOLCIchlaDaily` | ~300m–1km, 2019-06→present | FREE | coastwatch.noaa.gov ERDDAP griddap | ✅ primary tracker (CA done; Saudi Gulf pulling) |
| **Sentinel-3B OLCI** `noaacwS3BOLCIchlaDaily` | same | FREE | same server | catalog-confirmed |
| **VIIRS NOAA-20** `noaacwN20VIIRSchlaDaily` | 750m, 2012→ | FREE | same server | ✅ verified — ⚠️ old ID `nesdisVHNSQchlaDaily` is DEAD |
| **MODIS-Aqua** `erdMH1chla1day_R2022NRT` | 4km, 2002→ (longest record) | FREE | **coastwatch.pfeg.noaa.gov** ERDDAP (different server!) | ✅ verified — ⚠️ 3-bracket syntax, no altitude axis |
| NOAA CoastWatch gap-filled products | multi-sensor merged | FREE | coastwatch ERDDAP | ⚠️ gap-filled = model output, not observation; never fire alerts on it alone |
| **Copernicus Marine** `OCEANCOLOUR_GLO_BGC_L3_NRT_009_101` | 4km daily NRT, global incl. Red Sea + Gulf | FREE-REG | data.marine.copernicus.eu | ✅ catalog-verified |
| **Copernicus Marine** `OCEANCOLOUR_GLO_BGC_L3_MY_009_107` | 4km, **1997→present** reanalysis | FREE-REG | same | ✅ the 29-year backbone (Climatology, Saudi studies) |
| Copernicus forecast `GLOBAL_ANALYSISFORECAST_BGC_001_028` | 0.25° daily chl forecast | FREE-REG | same | coarse, useful context |
| OC-CCI | 4km, 1997→ merged multi-sensor | FREE | oceancolour.org THREDDS | ⚠️ endpoint intermittently broken; use Copernicus mirror |

**Land mask is mandatory.** The S3A OLCI product does not reliably mask land: inland water and
land-adjacent pixels return valid-looking chlorophyll (measured in the CA box: land pixels averaged
21.9 µg/L and peaked at 99.9, while genuine ocean pixels averaged 0.21 µg/L with max 2.9). Any
detection or box-mean computed on this product must first be masked seaward of a coastline polyline,
or it will report 100 µg/L "blooms" over reservoirs. Gulf box: 31% of pixels were land.

**Satellite physics limits (know before claiming anything):** near-shore 5–10 km land-masked; ~40% no-data days (cloud/dust); chl algorithm biased in optically-complex Case-2 waters; Red Sea needs the Brewin 2015 regional correction; slicks read LOW ×4 (Omand 2012).

## 3. Currents & drift (the trajectory layer)

| Source | Data | Cost | Access | Status |
|---|---|---|---|---|
| **EMODnet HF radar** `HFRADAR_US_WESTCOAST_Totals` | 6-km hourly surface currents, US West, 2019→ | FREE | erddap.emodnet-physics.eu | ✅ verified live |
| **SAKMEO HF radar** (Saudi) | CODAR SeaSonde, Rabigh + KAUST/Thuwal, 16.14 MHz, 3-km, ~100-km footprint | **data agreement** (not purchase; $150–250k only for NEW sites) | via KAUST | Saudi's only measured-current source |
| **HYCOM** GLBy0.08 | 1/12° global model currents | FREE | tds.hycom.org THREDDS OPeNDAP | ✅ live — ⚠️ Red Sea circulation known-poor: qualitative only |
| Copernicus `GLOBAL_ANALYSISFORECAST_PHY_001_024` | currents + SST + salinity, 10-day forecast | FREE-REG | data.marine.copernicus.eu | better than HYCOM in Red Sea |

## 4. Weather / wind

| Source | Data | Cost | Access | Status |
|---|---|---|---|---|
| **Open-Meteo** | ERA5 hourly wind, waves, marine | FREE, no key | marine-api.open-meteo.com | ✅ verified at Carlsbad, Shuqaiq, Ras Al Khair |
| **Open-Meteo SST** | hourly sea-surface temp 2019→ (Copernicus-based), one call covers 7 years | FREE, no key | `marine-api.open-meteo.com/v1/marine?...hourly=sea_surface_temperature` | ✅ Gulf: autocorr 0.999, range 18.6–34.1 °C — satellite SST CONFIRMED as in-situ-thermistor substitute |
| NOAA ERA5 direct | same, full archive | FREE | cds.climate.copernicus.eu (reg) | for bulk pulls |

## 5. Sensors (the hardware layer) — quick costs, details in `sensing/`

| Item | Price (ESTIMATE) | Buys |
|---|---|---|
| Intake chl fluorometer (Turner Cyclops-6K class) | $4–7k | in-pipe ground truth, kills the distance tax |
| Shore-cable mooring | $5–10k | deploy without a buoy |
| Sensor antifouling wiper | $1–2k | survival in 40°C / 40 PSU water |
| Weekly lab: TEP + species ID | $3–8k/yr | label quality; earliest actionable precursor |
| Offshore buoy (sonde class) | $25–80k | true lead time + nutrient precursor |
| MFI-UF fouling-index loop | $10–20k | fouling-RATE forecast (desal-specific) |
| HF radar NEW site | $150–250k | measured currents (only outside SAKMEO footprint) |
| Imaging FlowCytobot | ~$150k | autonomous species ID — the 80% precision unlock |
| Intake camera (jellyfish CV) | ~$1–3k | medusa detection at the gate |

## 6. ERDDAP syntax survival kit (the gotchas that waste afternoons)

1. Raw `[ ] < >` in URLs → HTTP 400. Encode: `%5B %5D %3E=` etc.
2. `noaacwS3*` datasets need the altitude bracket: `chlor_a[(DATE)][(0.0)][(lat1):(lat2)][(lon1):(lon2)]`
3. pfeg MODIS datasets: NO altitude axis — 3 brackets only
4. Range subsets randomly fail on NOAA grids; **point/singleton brackets** `(33.1)` are reliable
5. `nesdisVHNSQchlaDaily` is dead; `nesdisVHNnoaaSNPPnoaa20chlaGapfilledDaily` exists but is gap-filled (model output)
6. pfeg catalog intermittently returns "unknown datasetID" for everything — wait days, or use coastwatch.noaa.gov
7. Search any server: `https://<server>/erddap/search/index.html?q=chlorophyll`

## 7. Validation anchors (what proves the model on new waters)

| Anchor | Where | Use |
|---|---|---|
| Shuqaiq 2021 event (−28% production) | Saudi Red Sea, Aug 2021 | the headline event |
| 2008–09 Cochlodinium bloom (8 months, GCC desal impact) | Arabian Gulf / Strait of Hormuz | Richlen et al. 2010 |
| Kuwait bloom catalog — 50 documented blooms 2004–2017 | Arabian Gulf | Al-Yamani & Saburova 2019 — ready-made event scoring |
| Kuwait Gymnodinium 1999–2001 | Kuwait Bay | Heil et al. 2001 |
| CalHABMAP / SCCOOS events | California | our existing holdout events |
