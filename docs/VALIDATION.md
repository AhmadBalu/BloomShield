# Frontend validation

Verified locally on 13 September 2026 against the implemented frontend. This records software behavior only, not marine treatment validation.

## Automated checks

- `npm run build`: passed, optimized Next.js production build with statically prerendered application shell.
- `npm run typecheck`: passed.
- `npm run lint`: passed.
- `npm test`: 10 tests passed. Covers normal initialization, recommendation gating, explicit acknowledgment, duplicate authorization prevention, duty-cycle pulse/rest, completion, emergency stop, reset, live-source separation, automatic playback at all speeds, pause, freshness, and risk bands.
- `git diff --check`: passed for tracked changes.

## Browser checks

The actual UI was exercised through browser automation, including on the production server:

- Map loads the bundled geographic coastline and exactly one BS-01 buoy; pan/zoom controls and recenter work.
- Buoy and bloom selection reveal current detail panels; the buoy layer can be hidden and restored.
- Critical bloom polygons render with the red fill `#f46169`.
- Automatic 4× replay reaches CRITICAL and pauses at operator authorization.
- Review modal starts with Authorize disabled. The checkbox enables authorization; Escape dismisses without starting treatment.
- Explicit authorization starts the simulated cycle. Pause and stepping preserve the same control state.
- Emergency Stop de-energizes and latches off; Play remains disabled until restart.
- Treatment progresses through WARNING, WATCH, and NORMAL; the completion summary is clearly labeled simulated.
- The elevated regional satellite observation and bloom remain after local stabilization.
- Restart restores NORMAL / 14%, clears the previous cycle and region, and resets the event stream.
- LIVE shows UNAVAILABLE observations and disables control. No simulated numeric risk remains under LIVE.
- All five views work. Mobile navigation opens, closes, and selects views.
- No horizontal overflow at 390×844, 1366×768, and 1920×1080. Authorization is visible above the replay dock at the tested laptop size.
- Production page refresh restores a clean paused demonstration with the map rendered. No production-origin console warnings or errors were observed during the tested flow.

## Limits

Testing used the available Chromium-based browser. Safari/Firefox and real devices have not been independently tested. Live sources, authenticated operator identity, persistent backend audit records, physical command acknowledgments, and bench/field effectiveness are not implemented or validated.
