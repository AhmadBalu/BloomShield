# machine learning/ — Directory Index

**Start with:** [`ML_PLAN.md`](ML_PLAN.md) — the master plan: roadmap, priorities, budgets, falsification ledger, honest limits.

## Documents

| File | What it answers |
|---|---|
| [`ML_PLAN.md`](ML_PLAN.md) | What are we building, what's done, what's next, in what order |
| [`MODEL_CARD.md`](MODEL_CARD.md) | Full spec sheet of the working model (features, label, metrics, limits) |
| [`SENSOR_BUDGET_TWO_VERSIONS.md`](SENSOR_BUDGET_TWO_VERSIONS.md) | What to buy — "good enough" (~$10–19k) vs "best" (~$45–120k) — with expected precision/recall per version |
| [`IDEAL_SENSOR_SATELLITE_STACK.md`](IDEAL_SENSOR_SATELLITE_STACK.md) | Full sensor/satellite weakness-coverage matrix, ranked by value per riyal |
| [`SAUDI_SENSING_STACK.md`](SAUDI_SENSING_STACK.md) | Saudi-specific tiers: free / ~$15–30k / ideal; SAKMEO radar, TEP/MFI-UF, Brewin correction |
| [`HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md`](HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md) | Methods deep-dive: the 4 sub-problems, what works at each, 6 traps we hit and fixed |
| [`PRESENTATION_TALK_TRACK.md`](PRESENTATION_TALK_TRACK.md) | How to present the numbers to plant managers (calm, honest, defensible) |
| [`CASE_STUDY_CALIFORNIA.md`](CASE_STUDY_CALIFORNIA.md) | The complete California story: why this site, the data, all measured numbers, all dead ends |

## Working code — `bloom-onset-poc/`

| File | Role |
|---|---|
| `POC_REPORT.md` | Every measured number v1→v2.5, including corrections and null results |
| `bloomshield_poc_v2.ipynb` | Training notebook (stale vs v2.3 — re-execute before reuse) |
| `dashboard_app.py` | 5-tab dashboard: 4 technical + Tab 5 plant view (client-facing) |
| `demo/algae_panel.html` | Self-contained animated control-room replay of a real episode |
| `data/` (gitignored) | Station CSVs + trained pipeline (`bloomshield_pipeline.joblib`) |

## One-paragraph status

Champion: HistGradientBoosting on one pier's daily chlorophyll + temperature — **69.4% precision, 55.8% recall, AUC 0.887, 8/8 majors caught, ~7–12-day first-warning lead, dispatch 73%** — all on a 572-day unseen holdout. Every "obvious" improvement attempt (more channels, deeper models, satellite merges, physics) was tested and honestly rejected. The next two experiments: Saudi Gulf satellite-only replication (running) and the plant-SCADA relabel audit (free, highest value).
