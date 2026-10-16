# CalHABMAP — species-level ground truth at our own pier

*Added 2026-10-15. Triggered by a third-party claim about "NOAA HABSOOS" and paired fluorescence/cell-count
bloom labels. The named system does not exist as described; the underlying need is real and satisfiable.*

## 1. What the claim got wrong

- **"HABSOOS" does not exist.** The real system is **HABSOS — Harmful Algal BloomS Observing System**
  (NOAA NCEI + NCCOS; began as a 2001 pilot focused on *Karenia brevis*). It is a data collection and
  distribution system for the **Gulf of America** (Texas→Florida) plus water-quality observations,
  satellite imagery and HAB status/forecasts. It is **not** California, **not** paired to fluorescence
  time-series per site, and **does not** ship "explicit binary labels indicating whether a fluorescence
  spike was algal or non-algal turbidity."
- **"NOAA NCEI HAB Data Portal"** is loose naming. NCEI does host HAB data (HABSOS datasets via the NCEI
  geoplatform; the **NCCOS HAB Operational Forecast System** archive, 2004→, with forecast products and
  processed satellite imagery), reachable through NCEI product pages / `habsos.noaa.gov`.
- **HAB-OFS is real**: NCCOS operational forecasts for the Gulf of America and Lake Erie. That is a
  *forecast* service, not a labelled training set.

## 2. What actually exists and matters to us: CalHABMAP

On **the same ERDDAP we already use** (`erddap.caloos.org/erddap/tabledap/HABs-NewportBeachPier`), at the
**same pier as our fluorescence series** (33.6061 N, −117.9311 W):

- **Weekly sampling since 2008-06-30** — 886 samples, currently to 2026-08-18
- **40 variables**, including cell counts (cells/L) for:
  `Pseudo_nitzschia_delicatissima_group`, `Pseudo_nitzschia_seriata_group`, `Alexandrium_spp`,
  `Dinophysis_spp`, `Lingulodinium_polyedra`, `Akashiwo_sanguinea`, **`Cochlodinium_spp`**,
  `Gymnodinium_spp`, `Other_Diatoms`, `Other_Dinoflagellates`, `Total_Phytoplankton`
- **Toxins**: particulate / dissolved / total domoic acid (`pDA`, `dDA`, `tDA`), units **ng/mL**
- **Supporting**: filtered chlorophyll, phaeophytin, nutrients (nitrate, nitrite, ammonium, phosphate,
  silicate), salinity, water and air temperature

Network: SCCOOS/CeNCOOS CalHABMAP — 9 pier stations San Diego→Humboldt; same data model on ERDDAP.

## 3. First join: our 68 Newport episodes against species truth

Our episode catalogue = contiguous days above the site's monthly p90, min 2 days (peak-tiered
MAJOR ≥35, MEDIUM 15–35, SMALL <15 µg/L). Matched each episode to the nearest CalHABMAP sample within ±7 days.

| | count | share |
|---|---|---|
| episodes | 68 | — |
| with a species sample within ±7 d | **64** | **94%** |
| confirmed algal (a HAB species ≥10,000 cells/L **or** domoic acid detected) | **41** | **64%** |
| no species/toxin signal in the window | **23** | **36%** |

By tier: MAJOR 30/47 algal, MEDIUM 9/15, SMALL 2/2.

*Denominators, so the two counts are not confused:* the **catalogue** holds 68 episodes (51 MAJOR /
15 MEDIUM / 2 SMALL); **64** of them matched a CalHABMAP sample within ±7 days (47 MAJOR / 15 MEDIUM /
2 SMALL) — the 4 non-matching majors simply had no sample in that window.

Individual species hits among the 64 matched episodes:

| species / toxin | episodes ≥10,000 cells/L (or >0) |
|---|---|
| *Pseudo-nitzschia delicatissima* | 28 (44%) |
| *Pseudo-nitzschia seriata* | 19 (30%) |
| *Lingulodinium polyedra* | 11 (17%) |
| *Akashiwo sanguinea* | 6 (9%) |
| *Dinophysis* spp (present) | 6 (9%) |
| particulate domoic acid detected | 6 (9%) |

Domoic-acid episodes: 2025-04-18 (*seriata* 116,945 cells/L, pDA 3.109 ng/mL), 2025-03-07 (38,982, 0.200),
2023-01-24 (64,969, 0.043), 2022-10-13 (*delicatissima* 10,395, 0.054), 2014-04-10 (46,797, 0.060),
2014-04-05 (325,847, 0.130). Record maximum pDA = **7 ng/mL = 7,000 ng/L**.

## 4. Why this matters

1. **The label ceiling is now attackable.** Our model's labels are a chlorophyll *proxy*. With species
   counts at the same pier we can build the real binary label — *algal bloom vs non-algal spike* — and
   measure how much of our 69.4% precision was earned against genuinely algal events. The 36% with no
   species signal are exactly the cases that matter: either our proxy fired on non-algal water
   (turbidity, resuspension, an uncounted species) or the weekly sample simply missed the event.
2. **It makes species-aware selection real.** The v4.2 differentiator ("pick the method by what is
   blooming") needs species at the point of decision. This is that data type, at a pier we already read.
3. **`Cochlodinium` spp is measured at Newport** — the same genus that shut Gulf desalination plants in
   2008–09. We can demonstrate the species-label path on a genus that matters in the Arabian Gulf.

## 5. Caveats (state these with any number above)

- **Weekly samples vs daily fluorescence** — temporal mismatch is the dominant error source; the ±7-day
  window is generous and may credit or miss an event.
- **10,000 cells/L is a chosen cut**, not a magic number. Report raw counts alongside it.
- **"No species signal" ≠ proven non-algal.** It means no counted species crossed our cut in that sample.
- **Units:** domoic acid in ng/mL, cell counts in cells/L. Do not mix them in a single claim.
- Sampling is **Mondays, AM**; event timing within a week is not resolvable.

## 6. Next steps

- [ ] Build the binary `algal_bloom` label from species counts + domoic acid, joined to the daily series
- [ ] Re-run the onset model against the upgraded label; report the delta vs the chlorophyll-proxy labels
- [ ] Quantify the 36% no-signal episodes individually (turbidity? resuspension? uncounted species?)
- [ ] Pull the same CalHABMAP model for Scripps and Stearns to test cross-site consistency
- [ ] For Saudi: identify whether any equivalent cell-count series exists (none found so far) — if not,
      the weekly microscopy protocol is what the pilot must create
