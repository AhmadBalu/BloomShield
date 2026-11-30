# Station snapshot

Daily aggregates of public shore-station records used for every station result.
Snapshot taken: 2026-11-30.

| file | rows | first | last | sha256 (first 16) |
|---|---|---|---|---|
| newport_daily.csv | 3887 | 2013-01-24 | 2026-08-11 | `237e9e2791a61146...` |
| santamonica_daily.csv | 5582 | 2005-06-16 | 2026-09-15 | `a626be1baf965565...` |
| scripps_daily.csv | 3959 | 2013-01-18 | 2026-04-03 | `d626bf6e054c6df0...` |
| stearns_daily.csv | 1911 | 2020-07-01 | 2026-10-14 | `b8e5af4ac0d0c96c...` |

## Provenance

Fetched from `https://erddap.caloos.org/erddap/tabledap/<station>.csv` with
`time, mass_concentration_of_chlorophyll_in_sea_water_ctd,
mass_concentration_of_chlorophyll_in_sea_water_ctd_qc_agg, sea_water_temperature_ctd`:

- newport: `newport-pier-automated-shore-sta`
- santamonica: `santa-monica-pier-automated-shor-1`
- stearns: `stearns-wharf-automated-shore-st-1`
- scripps: `scripps-pier-automated-shore-sta-1`

## Processing

Rows retained where the QC aggregate is <= 2 and chlorophyll is in [0, 100] ug/L.
The daily value is the median of at least 12 valid hourly observations; temperature
likewise. No gap filling: missing days are absent rows, not zeros.

## Note on dates

Santa Monica and Stearns extend past the frozen split date (2024-08-11). The
training code truncates every station at that date before computing thresholds,
so the extra rows are published for inspection but never enter a threshold.
