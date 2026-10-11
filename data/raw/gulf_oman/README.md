# Gulf of Oman — HAB feature matrix (raw)

**Download-only.** Nothing cleaned, merged, labelled, resampled or modelled.

Box **lon 56.8…57.6, lat 24.8…25.6** — the Fujairah coastal intake, UAE.
Source: **Copernicus Marine Service**, via the `copernicusmarine` toolbox.

Chosen to mirror the input set of *"Earth Observation–Based Machine learning for
operational forecasting of harmful algal blooms in the Arabian Gulf and Sea of
Oman"* (2026) — the published template for this exact sea.

---

## Files

| file | dataset ID | period | grid | variables |
|---|---|---|---|---|
| `oc_4km_multi.nc` (133 MB) | `cmems_obs-oc_glo_bgc-plankton_my_l3-multi-4km_P1D` | 1998-01-01 → 2026-10-03 (10,503 d) | 19×19 @ 4 km | **CHL**, CHL_uncertainty, **DINO**, **DIATO**, HAPTO, GREEN, PICO, NANO, MICRO, flags |
| `bgc_025.nc` (2.0 MB) | `cmems_mod_glo_bgc_my_0.25deg_P1D-m` | 1998-01-01 → 2026-07-31 (10,439 d) | 5×5 @ 0.25° | **chl**, no3, po4, o2, si |
| `phy_glorys.nc` (12.6 MB) | `cmems_mod_glo_phy_my_0.083deg_P1D-m` | 1998-01-01 → 2026-08-25 (10,464 d) | 10×10 @ 1/12° | **thetao** (SST), **so** (salinity), uo, vo, zos, mlotst |
| `wind_0125.nc` | `cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H` | 2007-01-11 → 2026-05-21, **hourly** | ~7×7 @ 0.125° | eastward_wind, northward_wind |

**~28 years of daily data + 19 years of hourly wind, ~145 MB.**

⚠️ **Wind starts 2007, not 1998.** See problem 7 below.

---

## Why these variables

**`DINO` — dinophytes — is the reason this product was chosen.** *Karenia
brevis* (Florida red tide), *Noctiluca scintillans* (the Arabian Sea bloom that
clogs desalination intakes), and the Gulf's *Cochlodinium / Margalefidinium
polykrikoides* are **all dinoflagellates**. A functional-type fraction is a far
more HAB-specific signal than bulk chlorophyll, which cannot distinguish a
harmful dinoflagellate bloom from an innocuous diatom bloom.

The 4 km multi-sensor product also reaches back to **1997** (it merges SeaWiFS,
MODIS, MERIS, VIIRS, OLCI), whereas the OLCI-300 m product used for the Florida
PoC only starts 2016.

---

## Measured quality (vs the Florida PoC)

| | Gulf of Oman | Florida PoC |
|---|---|---|
| satellite CHL valid | **48.0 %** | 16.0 % |
| days with ≥1 valid pixel | **63.9 %** | 54.4 % |
| pixels valid on a good day | **349 / 361** | 116 / 324 |
| gap-free modelled chl | ✅ 100 % | ❌ |
| SST / salinity / currents | ✅ 100 % | ❌ |
| record length | **28 years** | 8.9 years |

Measured coverage:

```
oc_4km_multi.nc
  CHL     valid 48.0%   min 0.048  med 0.557  max 63.116  mg m-3
  DINO    valid 23.9%   min 0.001  med 0.022  max 17.471
  DIATO   valid 23.9%   min 0.001  med 0.025  max 50.000
  flags   valid 100%    all zero (clean)
  days with >=1 valid px: 63.9%   median px/day when present: 349/361

bgc_025.nc      chl/no3/po4/o2/si   valid 100.0%  (modelled, gap-free)
phy_glorys.nc   thetao 28.5C med, so 36.8 med, uo/vo/zos/mlotst  valid 100.0%
```

`so` median **36.76** and `thetao` median **28.49 °C** are physically correct for
the Gulf — a good sanity check that the box and variables are right.

---

## Problems and notes

1. **Credentials.** The credentials *file* route
   (`~/.copernicusmarine/.copernicusmarine-credentials`) fails in
   copernicusmarine 2.5.0 with
   `Unicode decode error: 'utf-8' codec can't decode byte 0xb7 in position 1`.
   The **environment-variable route works**. Because env vars do not persist
   between shell invocations, every fetch must `source scripts/cmems_env.sh`
   first — it parses the on-disk file into env vars without printing values.

2. **Depth selection is required for 3-D products.** GLORYS has 50 levels; the
   BGC product's shallowest level is **0.50576 m**. Requesting `-z 0.505`
   fails with `Coordinates out of dataset bounds`. Use a small range
   (`-z 0.5 -Z 0.6`) to capture the surface level. Without a depth constraint
   GLORYS downloads all 50 levels.

3. **End dates differ per product** — each dataset has its own latency:
   ocean colour to 2026-10-03, physics to 2026-08-25, BGC to 2026-07-31.

4. **`flags` is uniformly 0** in this box (no flagged pixels in the returned
   grid), so it carries no information here. Keep it for provenance.

5. **DINO/DIATO/HAPTO share the 23.9 % valid fraction** — the functional-type
   products are only computed where the full multi-sensor optical inversion
   succeeds, so they are sparser than bulk CHL.

6. **No labels.** As with Florida, there is no cell-count record for this box.
   Bloom labels must be *constructed* from a region-specific, seasonally varying
   chlorophyll threshold — which is exactly what the 2026 paper does.

7. **WIND COVERAGE IS SHORTER THAN THE REST — 2007 onwards, not 1998.**
   The first wind product tried (`cmems_obs-wind_glo_phy_my_l4_0.25deg_PT1H`)
   silently returned only **1998-01-01 → 2009-10-31** — a 16-year hole in the
   modern record, which is exactly the period a live forecast system cares about.
   Cause: that dataset's reprocessing stops in 2009. The **0.125°** variant
   (`..._my_l4_0.125deg_PT1H`) covers **2007-01-11 → 2026-05-21** and is used
   instead. **Consequence: wind has a 1998–2007 gap** relative to the other three
   sources. Options if a full-length wind record is needed: ERA5 via the
   Copernicus Climate Data Store, or the per-satellite L3 daily products
   (`WIND_GLO_PHY_L3_MY_012_005`, which go back further but are scattered by
   mission — ERS-1/2, QuikSCAT, Oceansat-2, MetOp-A/B — and are not a single
   merged series).

8. **Wind is hourly, the rest is daily.** Aggregating to daily means (and
   retaining a daily-max gust) belongs to the feature-engineering step, not here.

---

## Reproduce

```bash
cd data/scripts
bash fetch_gulf_oman_cmems.sh 1998-01-01 2026-10-11
```
