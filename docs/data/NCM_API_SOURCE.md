# NCM Weather API — what they actually have (verified 30 Oct 2026)

Source: `https://api-doc.ncm.gov.sa/` — pages read: getting-started, available-parameters
(+ marine-parameters, particles, station-parameters), FAQ, overview. Retrieved through Trawl
(local stealth engine); `web_extract` is unavailable on this host (search-only backend).

**Verdict: NCM offers far more than the open-data portal page suggested — the entire physical
forcing stack for our coastline, historical and gridded, with a free test account. It offers
NOTHING biological. This upgrades our forcing/context layer and does not change the conclusion
that the intake chlorophyll record is the load-bearing input.**

## 1. The mechanism

- **Endpoint pattern:** `api-mm.ncm.gov.sa/{validdate}/{parameters}/{locations}/{format}`
- **Time:** ISO 8601. Interval form `2026-06-24T00:00:00Z--2026-06-27T00:00:00Z:PT1H`
  (hourly). Shortcuts: `now`, `tomorrowT18Z`.
- **Locations:** `lat,lon` for a point; multiple points joined by `+`; grids as
  `50,10_40,20:0.02,0.04` (bbox:resolution); named areas e.g. `north-atlantic:0.1,0.1`.
- **Parameters:** comma-separated, `name:unit` — e.g. `t_sea_sfc:C,salinity:psu,significant_wave_height:m`.
- **Formats:** `html`, `png`, `xml`, `json`, `netcdf`, `csv`. Gridded **time series requires netcdf**.
- **Auth:** HTTP **basic auth only** (username/password emailed on signup). This is why the links
  prompt for credentials. Free test account: `/en/sign-up-weather-api-test-account/`.
- **Quota check:** `api-mm.ncm.gov.sa/user_stats` and `/user_stats_json`.
- **Coverage:** API "online since May 2015"; historic dates query back further (see §4 caveat).
- **Datums:** WGS84 lat/lon; vertical datum EGM96.
- **Directions:** **meteorological convention** for wind, wave AND ocean current
  (0° = from north, 90° = from east). Matches the alongshore-wind convention used in our sweep.

## 2. What they HAVE (relevant to BloomShield)

**Marine parameters (a dedicated category):** bathymetry · ocean current (speed + direction) ·
salinity · water temperature · **sea surface temperature (`t_sea_sfc:C`)** · wave height ·
wave direction · wave period · Stokes drift · ocean tides · sea ice.

**Station / buoy observations** — the docs state plainly: *"a wide selection of weather station
data around the globe. This also includes **buoy measurement data**."* Station parameters include:

| Domain | Parameters |
|---|---|
| Wind | `wind_speed_10m/2m:ms`, `wind_gusts_10m_1h`, `wind_dir_10m/2m:d` |
| Thermal | `t_2m:C`, levels −100cm…2m, `t_sea_sfc:C` (SST), `dew_point_2m:C` |
| Water | **`salinity:psu`**, `ocean_current_speed:ms`, `ocean_current_direction:d` |
| Waves | `significant_wave_height:m`, `mean_wave_period:s`, `peak_wave_period:s`, wind-wave and total-swell height/period |
| Tides | `tidal_amplitude:cm` |
| Radiation | `global_rad:W`, `global_rad_<interval>:J`, `diffuse_rad:W`, `sunshine_duration` |
| Other | `relative_humidity_2m:p`, `precip_<interval>:mm`, cloud cover, visibility, `msl_pressure`, `sfc_pressure`, `number_lightnings:x` |

**Particles — the iron-deposition proxy (this is the surprise):**
Dust (0.03–0.55 µm / 0.55–0.9 µm / 0.9–20 µm) · **Dust AOD 550 nm** · Sea Salt (3 size fractions) ·
**PM10 / PM1 / PM2.5** · Total AOD at 550/670/865/1240 nm.

Dust deposition supplies **iron**, which can fertilise a bloom — so this is a *mechanistic*
covariate and the one genuinely HAB-relevant item on the portal list. It is also gauged data
(AOD) rather than model-only.

**Also available:** satellite imagery (RGB, 3.9 µm etc.), topography and land usage, solar power,
soil parameters, agricultural parameters, atmospheric trace gases, sun/moon.

## 3. What they DO NOT have — the decisive gap

Searched every doc page for biological and biogeochemical terms. **Zero hits for:**
`chlorophyll` · `algae` / `algal` / `bloom` · `oxygen` · `nutrient` · `nitrate` · `nitrite` ·
`phosphate` · `silicate` · `turbidity` · `secchi` · `transparency` · `CDOM` / `fDOM` · `Kd490` ·
`biomass` · `plankton` · `water quality` · `coliform` · `bacteria`.

**It is a physical-forcing API, not a biogeochemical one.** No chlorophyll, no bloom state, no
oxygen, no turbidity. Same conclusion as the open-data catalogue, from the authoritative source.

## 4. Caveats to state before quoting it

- **Provenance is blended, not observational, unless you ask.** Without a model specified you get
  "the best available forecast". Their own FAQ: historic dates (e.g. 1980) come from a
  **reanalysis model**; ~2015→present prefers high-res radar where available, otherwise models.
  **Do not call pre-2015 output "measurements".**
- **Force raw observation:** station queries with `model=mix-obs&temporal_interpolation=none` —
  gaps are then filled with **`-999`** instead of being interpolated. This is exactly the honest
  gap handling we were told to add, and NCM gives it to us directly.
- **Reserved values:** `-888` / `-999` mean invalid / no data. Must be masked, never averaged.
- **Basic auth only** — no OAuth/token. Fine for a batch pull, awkward for a web app; proxy it.
- **Grid time series only in netcdf** — plan for a netcdf reader (xarray).

## 5. The recipe (once we have a test account)

```
# 1. find the nearest coastal station to the intake
api-mm.ncm.gov.sa/find_station?location=<lat>,<lon>&startdate=<ISO>&enddate=<ISO>\
    &parameters=t_sea_sfc:C,salinity:psu,wind_speed_10m:ms,wind_dir_10m:d

# 2. pull raw hourly observations for that station, gaps left as -999
api-mm.ncm.gov.sa/<start>--<end>:PT1H/\
t_sea_sfc:C,salinity:psu,wind_speed_10m:ms,wind_dir_10m:d,wave_height.../id_<N>/csv\
    ?model=mix-obs&temporal_interpolation=none

# 3. gridded marine fields over the intake box, as netcdf
api-mm.ncm.gov.sa/<ISO>/t_sea_sfc:C,significant_wave_height:m/<lat1>,<lon1>_<lat2>,<lon2>:0.02,0.02/netcdf
```

`find_station` accepts `location`, `elevation`, `startdate`, `enddate`, `parameters` — so we can
locate the nearest marine station with the variables we need and the historical coverage we need,
before committing to a pull.

## 6. What this changes for us

- **We do not need a data-sharing agreement to start.** A free test account gives us the pulling.
- **Upgrades the forcing layer:** SST, salinity, currents, significant wave height, tidal amplitude
  and dust/AOD are all directly queriably — better than the wish-list we were going to hand them.
- **Adds a mechanistic covariate we did not have:** dust deposition (iron) as a bloom fertiliser.
- **Does not change the conclusion:** no chlorophyll exists here, so the **intake fluorometer
  remains the load-bearing purchase** and the SCADA audit remains the critical path.
- **Open question to raise with NCM:** they hold *buoy measurement data*. Ask whether any of those
  buoys sit on the Saudi Red Sea / Gulf coast and whether they record **chlorophyll or turbidity** —
  that is the one thing that could shortcut the sensor decision.
