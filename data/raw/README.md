# data/ — raw downloads for the HAB project

Download-only. **Nothing here has been cleaned, merged, labelled, resampled, or
modelled.** Files are saved exactly as received.

---

## 1. Sensor data — `raw/nerrs/`

| file | source | dataset / URL | date range | variables |
|---|---|---|---|---|
| `raw/nerrs/wqp_MB2_sensors.csv` | **USGS Water Quality Portal** (fallback) | `https://www.waterqualitydata.us/data/Result/search?siteid=21FLNAPL_WQX-MB2` | 2008-10-07 → 2025-03-13 (2,251 rows) | Temperature water (497), Dissolved oxygen mg/L (493), pH (491), Dissolved oxygen %sat (405), Turbidity (365) |
| `raw/nerrs/wqp_MB2_station.csv` | USGS WQP | `https://www.waterqualitydata.us/data/Station/search?siteid=21FLNAPL_WQX-MB2` | — | station metadata |
| `raw/station.json` | derived from the above | — | — | station id, name, type, lat/lon, datum |

**QC columns included in the download:** `ResultDetectionConditionText`,
`MeasureQualifierCode`, `ResultStatusIdentifier`, `ResultValueTypeName`,
`PrecisionValue`, `DataQuality/BiasValue`, `ConfidenceIntervalValue`,
`UpperConfidenceLimitValue`, `LowerConfidenceLimitValue`,
`ResultAnalyticalMethod/MethodQualifierTypeName`.

### Station chosen

`21FLNAPL_WQX-MB2` — **"South of Venetian Village"**, City of Naples (Florida).

- **type: Estuary** (genuinely coastal, not a canal or inland stream)
- lat/lon **26.188200 / −81.811870** (NAD83)
- Naples, Collier County, SW Florida — **Gulf of Mexico, inside the *Karenia
  brevis* red-tide zone**, warm and productive water
- **17 years** of record with **all four** required parameters
- chosen over the alternatives because every other candidate failed at least one
  requirement: Rookery Bay NERR stations (2012-2025) are true NERRS estuarine
  sites but **report no turbidity**; the Collier County all-5 stations
  (FAKA, TAMTOM, SANDPIPE, LELY, WCCO) are typed *Canal Drainage*; the Naples Bay
  USGS stations are typed *Estuary* but contribute **no rows** to WQP.

---

## 2. Satellite chlorophyll-a — `raw/satellite/`

| file | source | dataset ID | date range | variables |
|---|---|---|---|---|
| `cmems_obs-oc_glo_bgc-plankton_my_l3-olci-300m_P1D_multi-vars_81.86W-81.76W_26.14N-26.24N_2016-04-25-2025-03-13.nc` | **Copernicus Marine Service** | `cmems_obs-oc_glo_bgc-plankton_my_l3-olci-300m_P1D`<br>product `OCEANCOLOUR_GLO_BGC_L3_MY_009_103`, version `202211` | **2016-04-25 → 2025-03-13** (3,245 daily steps) | **CHL** (mg m⁻³), **CHL_uncertainty** (%), **flags** — plus latitude, longitude, time |

- grid **18 × 18** pixels at **300 m** (Sentinel-3 OLCI, L3), box
  lon −81.86…−81.76, lat 26.14…26.24 (≈0.1° around the station)
- NetCDF4, **7.1 MB**; retrieved with the `copernicusmarine` toolbox v2.5.0
- **quality flags kept**, as requested: `flags` is present and fully populated
  (0/1). `CHL` and `CHL_uncertainty` are valid on **16.0%** of pixels — the rest
  are cloud/land masked, which is expected.
- DOI `10.48670/moi-00280`

---

## Problems and deviations — read this

1. **PRIMARY SENSOR SOURCE FAILED: NERRS / CDMO.** The CDMO web service
   (`https://cdmo.baruch.sc.edu/webservices2/requests.cfc`) returned
   `Invalid ip 91.99.95.87` for every call. Their stated policy: *"You must
   request authorization and provide a static IP address before pulling data
   from the CDMO."* **This needs your action** — register the host IP at
   cdmo.baruch.sc.edu, then the primary NERRS route becomes usable.
   Fallback used instead: **USGS Water Quality Portal** (your sanctioned option).

2. **Sensor sampling is discrete, not continuous.** WQP holds grab samples at
   roughly **monthly** cadence (~500 records per parameter over 17 years), *not*
   the 15-minute continuous logger series that NERRS/CDMO would provide. If you
   need true continuous data, the CDMO registration in (1) is the path.

3. **SATELLITE DATE RANGE IS SHORTER THAN REQUESTED.** The OLCI-300 m archive
   begins **2016-04-25** (Sentinel-3 launch), so the requested start of
   2008-10-07 could not be honoured. Copernicus returned this verbatim:

   > `Some of your subset selection [2008-10-07 00:00:00+00:00, 2025-03-13
   > 00:00:00+00:00] for the time dimension exceed the dataset coordinates
   > [2016-04-25 00:00:00+00:00, 2026-10-03 00:00:00+00:00]`

   **Overlap with the sensor data is therefore 2016-04-25 → 2025-03-13.** The
   2008–2016 gap needs a different sensor — MODIS-Aqua (2002–) or VIIRS (2012–)
   via NASA `earthaccess` — which requires Earthdata credentials.

4. **Dataset version deprecation.** CMEMS warns version `202211` retires
   **2026-11-24**. Re-pull before then.

5. **Credentials handling.** Copernicus Marine credentials were supplied as an
   attachment. The file-based route
   (`~/.copernicusmarine/.copernicusmarine-credentials`) failed with
   `Unicode decode error: 'utf-8' codec can't decode byte 0xb7 in position 1`;
   the **environment-variable route worked**
   (`COPERNICUSMARINE_SERVICE_USERNAME` / `..._PASSWORD`). Credentials were
   never printed to the transcript.

6. **Maryland DNR (your other fallback) was not usable.** Its station pages are
   JS/chart-driven with no discoverable bulk download endpoint; `dnr.maryland.gov`
   also returned 403.

7. **Source data typo.** 18 WQP rows carry the year **`0017`** instead of `2017`
   (e.g. `0017-07-26`). Left as received — not corrected.
