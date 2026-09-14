# BloomShield frontend

## Run locally

Requires Node.js 20.9 or newer (Node 22 recommended).

```sh
npm install
npm run dev
```

Open http://localhost:3000. For an optimized production run:

```sh
npm run build
npm start
```

Checks: `npm run typecheck`, `npm run lint`, `npm test`.

## Presenter walkthrough

1. The app opens with a healthy, paused **DEMO** baseline. No hardware connection is implied.
2. Press Play in the bottom replay dock. Use 2×/4× for a shorter presentation or Step Forward to narrate each observation.
3. Watch the regional chlorophyll anomaly, local sensor changes, fusion warning, red geographic bloom, and predicted approach.
4. Replay pauses at **Mitigation recommended**. The control panel moves above the fusion panel when action is needed.
5. Choose **Review & Authorize Treatment**. Read the simulated configuration, check the acknowledgment, then choose **Authorize Treatment**.
6. The 36-second accelerated duty cycle runs through pulse/rest stages and local stabilization. The modeled bloom contracts and fades in place, disappearing completely at completion. This is a simulated outcome, not verified biological efficacy.
7. Review the **Scenario complete** summary. Open Incidents to inspect/export the simulated event history.
8. Restart returns every source, chart, map region, event, timer, and authorization to the initial state.

Emergency Stop is available throughout an active cycle, including while playback is paused. It latches the transducer off; restart for another demonstration. Switching to LIVE shows UNAVAILABLE sources and disabled physical controls. It never falls back to demo data under a live label.

## Map and views

- Drag/pan and zoom the Leaflet chart. Recenter returns to the intake sector.
- Select BS-01, the intake, or the bloom to inspect details.
- Layer controls toggle the buoy, bloom, satellite context, trajectory, and protection zone.
- Satellite uses Esri World Imagery; Street uses OpenStreetMap. Both need internet access but no API key for this demo. Chart uses bundled Natural Earth geometry as an offline fallback. Attribution stays visible. No offline tile download or prefetch is implemented.
- Command center, BloomShield unit, Satellite intelligence, Incidents, and System & demo share one replay state.
- The interface supports desktop, tablet, and mobile, keyboard focus, native modal focus trapping, and reduced motion.

## Design and implementation

Manrope for operator-facing text, IBM Plex Mono for instrument values. Near-black navy panels, subdued geographic context, cyan/green telemetry, amber warnings, and restrained red for critical bloom regions. Plain CSS owns the responsive layout; Phosphor provides icons; SVG renders lightweight sensor plots. GSAP animates the modeled bloom; reduced-motion users receive immediate updates. Tile services supply geographic context, not live environmental observations.

See ARCHITECTURE.md Section 6 for the state machine, provider contract, physical-control boundaries, and remaining integrations. The original product concept is unchanged.
