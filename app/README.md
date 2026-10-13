# BloomShield — تطبيق الصيادين (نموذج أولي)

Fisher-facing reporting app. **Web prototype only** — Next.js (App Router, plain JS),
Arabic-first RTL. Built for MiyahThon 2026.

## What it does
- **Take a photo** of discoloured water (`capture="environment"` — opens the camera on phones).
- **Attach a coarse position** (browser geolocation, rounded to ~10 km — deliberately coarse, stated as a privacy choice).
- Sea-state chips + optional free-text note (annotation only, never treated as a datum).
- **Submit** → receipt with a report ID and what happens next (screening, satellite match, no action before confirmation).
- **Community feed**: your reports (localStorage on this device) + seeded example reports, each with its verification status.

## Honest status (prototype)
- No backend. Nothing is sent anywhere — reports stay in the device's localStorage.
- The seeded feed items are display examples, labelled as such in the UI.
- A photo is not a laboratory confirmation; the plant confirms by sampling. That
  sentence is in the UI itself.
- No classifier runs here: the report is position + time + photo, which is what the
  evidence (`docs/research/FISHER_REPORTING_PRIOR_ART.md`) says fishers are validated for.

## Run
    cd app
    npm install
    npm run dev   # http://localhost:3600

## Relation to the main project
Companion to `frontend/` (the operator cockpit). The fisher channel spec lives in
`docs/architecture/FISHER_INTAKE.md`; the graded prior art is
`docs/research/FISHER_REPORTING_PRIOR_ART.md`.
