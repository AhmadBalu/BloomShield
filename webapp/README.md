# BloomShield Web (Next.js) — California live prototype

Production-style dashboard for the Carlsbad / Newport Beach corridor. It pulls **live** data,
computes the model features, and runs the exported gradient-boosting model **inside the app**
(no Python service, no external ML host).

## Run it

```bash
cd "webapp"
npm install
npm run dev        # http://127.0.0.1:3000
# or
npm run build && npm start
```

Bound to **127.0.0.1 only** by design (never `0.0.0.0`). To look at it from your laptop:
`ssh -L 3000:localhost:3000 root@<server>` then open http://localhost:3000.

## What is live

| Layer | Source | Endpoint |
|---|---|---|
| Pier chlorophyll + temperature | SCCOOS via CALOOS ERDDAP | `erddap.caloos.org/erddap/tabledap/newport-pier-automated-shore-sta` |
| Sea-surface temperature (gap fill) | Open-Meteo marine (CMEMS) | `marine-api.open-meteo.com/v1/marine` |
| Satellite chlorophyll (monitoring) | NOAA CoastWatch Sentinel-3A OLCI | `coastwatch.noaa.gov/erddap/griddap/noaacwS3AOLCIchlaDaily` |
| Toxicity context | NOAA C-HARM v3.1 Pseudo-nitzschia probability | `coastwatch.pfeg.noaa.gov/erddap/griddap/wvcharmV3_0day` |

All keyless. Responses are cached in-process (30–60 min) because the station CSV is ~10 MB.

**Satellite region:** `32.85–33.75°N, 118.15–116.95°W` — the Newport→Carlsbad corridor plus margin
(~100 km × 110 km). Product grid 0.0375° (≈ 3.5 km zonal, 4.2 km meridional). Values above 100 µg/L are
discarded as retrieval artifacts (glint / land adjacency), and the last 5–10 km of coast is land-masked.

## Model

`public/model.json` — GradientBoosting exported to JSON (trees + imputer medians + monthly
thresholds), evaluated by `src/lib/model.ts`. Exported from the same feature pipeline as the
documented POC:

- onset AUC **0.899**, precision **73.9%** at recall **61.5%** — measured on the frozen holdout
  by `machine learning/bloom-onset-poc/train_champion.py`, the same numbers the panel displays
- precision @ watch 0.556 · recall @ watch 0.729 (blind 15% time holdout, never touched)
- severity regressor: R²(log) 0.424, rank correlation 0.621

Parity check: JSON-tree inference vs scikit-learn max abs difference **1.6e-09**.

## Views

- **Overview** — status banner, four KPIs, pier chlorophyll (log scale, with the seasonal p90 line) and model probability chart, C-HARM toxicity, model quality, recent satellite passes
- **Map** — a real **Leaflet map with satellite imagery tiles** (Esri World Imagery; also Ocean chart and Streets basemaps) — no schematic projection (real lat/lon projection): five SCCOOS piers, the Carlsbad intake, the 35 km separation line, and the **monitored region box** (`32.85–33.75°N, 118.15–116.95°W`, ~100 × 110 km). Two layers: **detected bloom patches** (contiguous pixels ≥ 3 µg/L, 8-connected on the 0.0375° product grid, ≥ 4 pixels; circle radius = effective patch extent; patches that moved closer to the intake since the previous pass are linked) and **raw chlorophyll pixels**. Patches and paths are clickable (popups with peak/mean/radius/distance/trend). Below: a table of every detected patch (peak, mean, pixels, radius, distance to intake, trend) and the pass log
- **Bloom history** — 68 bloom periods at Newport (and 76 / 31 / 51 at Scripps, Stearns Wharf, Santa Monica) from 2005–2026: filterable event table with per-event peak/duration/tier, events-per-year and seasonality bars, and the monthly p90 thresholds behind the definition
- **Plant view** — the calm, client-facing wording: one status, one recommendation, what the tiers mean, and the single ask (intake instrument + operating log)

## Projected paths (per pass)

After every satellite pass the map draws, for each detected patch, a **72 h projected drift path**:

- Advection = CMEMS surface current (Open-Meteo marine, keyless) + windage at 1% of the 10 m wind rotated 25° right
  (northern-hemisphere Ekman deflection), 1-hour Euler steps
- The shaded band spans **current-only → 2% / 30°** — the honest spread, ≈±15–20 km at 24 h
- Table columns: detected date · position · peak · bearing · speed (km/day) · distance to intake now / +24 h / +72 h ·
  ETA if the path closes within 10 km · verdict (approaching / holding / diverging)
- **Validation status:** tested against pass-to-pass movement on this record — only 6 patch pairs matched and observed
  displacement spanned 0.9–43 km/day with scattered bearings, so it is labelled a planning aid, not a certified forecast.
  No path output feeds the onset model (the transport→pier correlation was null).

## Tiers shown

- `QUIET` — no signal
- `WATCH` — onset probability > 9% (the never-miss tier: in the CA holdout it flagged 10 of 10 majors (peak ≥35 µg/L) before onset, plus 2 of 2 medium)
- `PREPARE` — watch + predicted peak ≥ 20 µg/L (77% of such profiles became major events)
- `ACT` — CUSUM > 1.75 (correct 3 of 4 times, 2–6 days ahead of the largest events)

## Honest limits (also printed in the UI)

Research prototype, not a control system. Onset ≠ toxicity. Satellite is a monitoring layer
(it cannot carry the daily forecast — measured and documented). The pier is 35 km from the plant
intake. If the live station feed fails, the app serves a bundled snapshot and says so.

## Files

```
webapp/
├── public/model.json              exported model (150 KB)
├── public/fallback_station.json   bundled snapshot for graceful degradation
└── src/
    ├── lib/model.ts               JSON tree inference (parity-verified)
    ├── lib/features.ts            feature engineering (mirrors the Python pipeline)
    ├── lib/sources.ts             live fetchers + TTL cache
    ├── lib/predict.ts             tiers, CUSUM, operator messages
    └── app/                       page, layout, styles, /api/predict route
```
