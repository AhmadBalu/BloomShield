# BloomShield — System Architecture

## Overview

BloomShield is a single deployable unit: a solar-powered buoy anchored near a SWRO desalination intake, combining sensing, prediction, and treatment. This document describes the physical hardware, the data/software pipeline, and how the two connect.

---

## 1. Physical Buoy — Hardware Components

```
                     ┌───────────────────────────┐
                     │        Solar Panel         │
                     │   (charges battery bank)   │
                     └─────────────┬─────────────┘
                                   │
                     ┌─────────────▼─────────────┐
                     │   Battery Bank + Charge    │
                     │        Controller          │
                     └───┬─────────────────────┬──┘
                         │                     │
           ┌─────────────▼───────┐   ┌─────────▼─────────────┐
           │   Sensor Suite       │   │  Ultrasonic Transducer │
           │  - Dissolved Oxygen  │   │  (non-lytic, duty-     │
           │  - pH                │   │   cycled on trigger)   │
           │  - Temperature       │   └────────────────────────┘
           │  - Turbidity         │
           └─────────┬────────────┘
                      │
           ┌──────────▼───────────┐
           │  Onboard Controller  │
           │  (data logging,      │
           │   trigger logic,     │
           │   telemetry)         │
           └──────────┬───────────┘
                       │
           ┌───────────▼────────────┐
           │  Telemetry / Comms      │
           │  (cellular / LoRa /     │
           │   satellite, TBD by     │
           │   distance from shore)  │
           └─────────────────────────┘
```

**Buoy hull:** marine-rated floating platform, GPS-tagged, anchored near the intake. Biofouling mitigation (copper mesh and/or mechanical wiper on sensor faces) required given deployment directly in bloom-prone water.

**Power budget note:** the ultrasonic transducer is the dominant power draw. It must be **duty-cycled** — firing only when the bloom-risk model crosses a threshold — not run continuously, to stay within the solar/battery budget. Sensor sampling and telemetry run continuously at low power.

---

## 2. Data & Software Architecture

```
┌─────────────────────────┐        ┌──────────────────────────┐
│   Satellite Data Feed    │        │   On-Buoy Sensor Feed     │
│  Sentinel-3 / Copernicus │        │  DO, pH, temp, turbidity  │
│  Marine (CMEMS)          │        │  (continuous, via         │
│  chlorophyll-a           │        │   telemetry)               │
└────────────┬─────────────┘        └────────────┬──────────────┘
             │                                    │
             └───────────────┬────────────────────┘
                              ▼
                ┌───────────────────────────┐
                │   Fusion / Bloom-Risk      │
                │   Prediction Model         │
                │  (ground-truths satellite  │
                │   data against local       │
                │   sensor readings)         │
                └─────────────┬─────────────┘
                              ▼
                ┌───────────────────────────┐
                │   Dashboard (operator-     │
                │   facing web UI)           │
                │  - Bloom-risk map/score    │
                │  - Sensor trends           │
                │  - Alert history           │
                └─────────────┬─────────────┘
                              ▼
              risk crosses threshold?
                     │            │
                    yes           no
                     │            │
                     ▼            ▼
     ┌───────────────────────┐   (continue monitoring)
     │  Recommend mitigation │
     │  Operator reviews and │
     │  explicitly authorizes│
     └───────────────────────┘
                 │
                 ▼
     ┌───────────────────────┐
     │  Duty-cycled response │
     │  Continued monitoring │
     └───────────────────────┘
```

**Key design decision:** the ultrasound trigger can be automatic (dashboard/model fires it directly) or operator-confirmed (dashboard recommends, human approves) — for the hackathon MVP, default to **operator-confirmed**, since automatic actuation of a physical device at a live desal intake is a bigger trust and safety claim than a hackathon prototype should make. Automatic triggering is a Phase 2 feature once the model is validated.

---

## 3. Data Flow Summary

1. Satellite passes provide regional chlorophyll-a data on a multi-day revisit cycle.
2. On-buoy sensors provide continuous, real-time local ground truth (DO, pH, temp, turbidity) that fills satellite gaps (cloud cover, revisit timing) and calibrates the prediction model.
3. The fusion model combines both into a bloom-risk score displayed on the dashboard.
4. When risk crosses a defined threshold, the system recommends (or, in a future version, automatically triggers) a duty-cycled non-lytic ultrasound treatment cycle at the buoy.
5. All data — sensor readings, satellite pulls, risk scores, treatment events — is logged for later bench-to-field correlation and reporting.

---

## 4. What's Explicitly Out of Scope for This Architecture (MVP)

- Adaptive-depth intake control (future roadmap tier)
- Microbubble DAF + chitosan dosing integration (future roadmap tier)
- Biomass capture/valorization hardware (future roadmap tier)
- Multi-buoy mesh networking (LG Sonic's product supports buoy-to-buoy communication at scale; single-buoy proof of concept is the MVP target)
- Fully autonomous (non-operator-confirmed) treatment triggering

---

## 5. Known Open Engineering Questions

- What telemetry method (cellular/LoRa/satellite) is appropriate given expected distance from shore at a target pilot site?
- What is the actual power draw of the ultrasonic transducer at the frequency/duration parameters that prove effective in bench testing — this determines final solar panel and battery sizing.
- What sensor housing and mounting design best resists biofouling and wave action at a real coastal intake site, versus the calmer conditions existing commercial buoy products are designed for?

---

## 6. Implemented Frontend MVP (September 2026)

The repository now contains a Next.js App Router / React / TypeScript frontend. The current demonstrable product is a **simulation**, with no live satellite ingestion, physical telemetry, validated fusion model, or hardware command path. The fundamental single-buoy architecture is unchanged.

### Authoritative MVP control flow

```text
Satellite observation + BS-01 sensor telemetry
  → fused intake-risk assessment
  → warning and predicted intake approach
  → mitigation recommendation
  → operator opens review and checks acknowledgment
  → operator explicitly authorizes the cycle
  → duty-cycled simulated ultrasound response
  → continued local sensing and incident summary
```

The trigger diagram in Section 2 includes this operator authorization gate. **Crossing a risk threshold alone never starts treatment.** Autonomous actuation is a future phase after validation.

### Application boundaries

- `src/types/operations.ts`: typed observation envelopes, telemetry, risk, bloom geography, events, and replay state.
- `src/data/scenario.ts`: centralized site, sensor baselines, policy parameters, and eleven scenario frames.
- `src/lib/replay.ts`: a pure reducer owns playback, authorization, treatment timing, emergency stop, and reset. No view independently controls treatment.
- `src/services/providers.ts`: separate satellite, buoy, and risk adapters return `{ status, observedAt, data, note }`. Demo adapters return DEMO. The disconnected live adapters return UNAVAILABLE with null data; they never substitute simulation.
- `src/hooks/use-operations.ts`: one replay clock and one derived snapshot drive every view.
- `src/components`: map, telemetry, fusion, operator control, incident timeline, and navigation are separate components. The five views share the same session state.

### Geography and offline operation

Leaflet loads only in the browser via a dynamic import with SSR disabled. Real, public-domain Natural Earth country/coastline geometry is bundled locally for the Gulf region. Local fonts and the offline Chart view remain available without network access. Satellite (Esri World Imagery) and Street (OpenStreetMap) use external tiles with visible attribution and an explicit offline fallback. Providers are centralized in `src/data/basemaps.ts`. `treatment-response.ts` drives continuous sensor/risk interpolation and stationary bloom contraction; at completion the modeled bloom is null. The last satellite acquisition is retained independently. The intake and buoy positions near Fujairah are illustrative, not a connected facility or surveyed deployment. This is not a navigation chart.

Satellite cells, irregular bloom polygons, and drift paths are generated from centralized scenario geography. The chlorophyll overlay is **simulated**, not a Sentinel-3 raster. There is one buoy and one protected zone. The 1.6 km protection visualization is illustrative; it is not a claim of acoustic treatment range.

### Demonstration semantics

The app starts paused in a healthy **DEMO** baseline. The contemporary reenactment is inspired by the documented 2008–09 Gulf bloom; neither exact telemetry nor Sentinel-3 observations are represented as historical measurements. Play, pause, restart, step, and 1×/2×/4× speed drive application state. Environmental stages last seven demo seconds. Playback halts at recommendation until acknowledgment and explicit authorization.

The accelerated illustrative cycle runs for 36 simulated seconds, with 4 seconds on and 8 seconds resting. Pulse and rest stages, elapsed/remaining time, estimated power, battery, map protection, sensor charts, and the event log follow that same state. These are UI demonstration parameters, **not validated acoustic settings**. Emergency Stop immediately de-energizes the simulated transducer and latches the scenario; a restart is required for another run. Restart and mode changes atomically clear authorization, timing, telemetry, and events.

Local simulated risk decreases continuously during the scripted response. The modeled bloom contracts and fades at its original coordinates, then clears completely. This visual demonstration does not establish biological efficacy. The latest elevated satellite observation remains unchanged until a new acquisition; its optional map layer is independent of the modeled response. The incident summary labels lead time and exposure reduction as simulated estimates. No real-world protection outcome is claimed.

### Live integration contract and remaining work

LIVE means real observations; STALE means an existing real observation exceeds its freshness budget; UNAVAILABLE means no usable observation. The provider module includes timestamp-based freshness classification. Satellite and buoy freshness budgets must be chosen independently when real feeds are connected. Satellite observation timestamps change only when a new observation arrives; buoy timestamps follow the local sampling clock.

Real integrations must add authenticated operators, server-side authorization and audit storage, backend command transport, device acknowledgments, interlocks, timeout/failure handling, appropriate permissions, and bench/field-validated treatment settings. A frontend confirmation dialog alone is not sufficient to control real equipment. The current app sends no physical commands and stores incident history only in memory, with an explicitly simulated JSON export.

### Validation

`npm test` checks reducer authorization barriers, automatic replay gating at all speeds, pause, pulse/rest timing, completion, emergency stop, atomic reset, live-source separation, freshness classification, and risk bands. `npm run typecheck`, `npm run lint`, and `npm run build` check static and production correctness. Browser testing covers the replay, interactive layers, confirmation modal, stop/reset, navigation, responsive layout, and refresh.
