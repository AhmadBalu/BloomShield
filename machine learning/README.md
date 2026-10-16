# machine learning/ — Directory Index

**Start with:** [`planning/ML_PLAN.md`](planning/ML_PLAN.md) — the master plan: roadmap, priorities, budgets, falsification ledger, honest limits.

```
machine learning/
├── README.md            ← this index
├── MODEL_CARD.md        ← spec sheet of the working model
├── planning/            ← where we're going
│   ├── ML_PLAN.md                       master plan: roadmap, priorities, budgets, rules
│   ├── SENSOR_BUDGET_TWO_VERSIONS.md    what to buy: good-enough vs best, costs + expected %
│   └── PRESENTATION_TALK_TRACK.md       how to say the numbers to plant managers
├── case_studies/        ← proof on real waters
│   ├── CASE_STUDY_CALIFORNIA.md         the complete CA POC story (all measured numbers)
│   └── CASE_STUDY_SAUDI_GULF.md         v1 done: honest NO-SKILL result + root cause + paths forward
├── data_sources/        ← where the data comes from
│   └── DATA_SOURCES.md                  every source: free/price, access, traps, validation anchors
├── sensing/             ← the hardware layer
│   ├── SAUDI_SENSING_STACK.md           Saudi-specific: free/budget/ideal tiers
│   └── IDEAL_SENSOR_SATELLITE_STACK.md  full weakness-coverage matrix
├── methods/             ← how the method works
│   └── HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md  4 sub-problems, 6 traps we fixed
└── bloom-onset-poc/     ← THE WORKING MODEL (code + data + dashboard)
    ├── POC_REPORT.md    every measured number v1→v2.5 incl. nulls
    ├── dashboard_app.py 5-tab dashboard (4 technical + Tab 5 plant view)
    ├── demo/algae_panel.html  animated control-room replay
    └── data/            (gitignored) station CSVs + trained pipeline
```

## Quick nav by question

- **"What is this project?"** → planning/ML_PLAN.md (§1)
- **"What's the model and its numbers?"** → MODEL_CARD.md + bloom-onset-poc/POC_REPORT.md
- **"What did you actually build?"** → case_studies/CASE_STUDY_CALIFORNIA.md
- **"Where does the data come from? Is it free?"** → data_sources/DATA_SOURCES.md
- **"What sensors, how much?"** → planning/SENSOR_BUDGET_TWO_VERSIONS.md + sensing/
- **"How does it work?"** → methods/HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md
- **"Show me the dashboard/demo"** → bloom-onset-poc/dashboard_app.py · demo/algae_panel.html
- **"How do you present it?"** → planning/PRESENTATION_TALK_TRACK.md

## One-paragraph status

Champion: HistGradientBoosting on one pier's daily chlorophyll + temperature — **69.4% precision, 55.8% recall, AUC 0.887, 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, median 12-day first-warning lead (range 2–30), dispatch 73%** — all on a 572-day unseen holdout. Every "obvious" improvement attempt (more channels, deeper models, satellite merges, physics, offshore-transport features) was tested and honestly rejected. Saudi satellite-only replication: DONE — honest no-skill result (data-quality finding: satellite daily chl is noise-dominated; in-situ is load-bearing). The free-input sweep is also CLOSED (wind rejected on a 4-pier replication; precipitation, radiation, waves, Kd490, SPM and SMOS salinity all measured negatives — ML_PLAN.md §5). Next: Copernicus reanalysis test + event-composite transport retry.
