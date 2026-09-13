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
     │  Trigger: fire         │
     │  ultrasonic treatment  │
     │  on buoy (duty-cycled) │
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
