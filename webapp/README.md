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

## Model

`public/model.json` — GradientBoosting exported to JSON (trees + imputer medians + monthly
thresholds), evaluated by `src/lib/model.ts`. Exported from the same feature pipeline as the
documented POC:

- onset AUC **0.870** (champion HistGB scores 0.887 — small, documented gap from the export format)
- precision @ watch 0.556 · recall @ watch 0.729 (blind 15% time holdout, never touched)
- severity regressor: R²(log) 0.424, rank correlation 0.621

Parity check: JSON-tree inference vs scikit-learn max abs difference **1.6e-09**.

## Views

- **Overview** — status banner, four KPIs, pier chlorophyll (log scale, with the seasonal p90 line) and model probability chart, C-HARM toxicity, model quality, recent satellite passes
- **Map** — geographic SVG map of the Southern California coast (real lat/lon projection): five SCCOOS piers, the Carlsbad intake, the 35 km separation line, and live Sentinel-3A chlorophyll hotspots (selectable by pass date), plus a pass log
- **Bloom history** — 68 bloom periods at Newport (and 76 / 31 / 51 at Scripps, Stearns Wharf, Santa Monica) from 2005–2026: filterable event table with per-event peak/duration/tier, events-per-year and seasonality bars, and the monthly p90 thresholds behind the definition
- **Plant view** — the calm, client-facing wording: one status, one recommendation, what the tiers mean, and the single ask (intake instrument + operating log)

## Tiers shown

- `QUIET` — no signal
- `WATCH` — onset probability > 9% (the never-miss tier: 10/10 majors in the CA holdout)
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
