# BloomShield

An early-warning decision layer for algal blooms at desalination intakes: **predict** the site's
onset risk from the water it already measures, **decide** whether and when to pre-position the
plant's existing pretreatment — **advisory only**, no control write-path, no treatment hardware.

**Live and public:** **bloom-shield.com** — landing page at `/`, operational plant panel at
**/Live** (overview / map with a 2019–2026 history slider / bloom history / plant view).

---

## What is measured (the honest headline)

The working model is a `HistGradientBoostingClassifier` on **ONE pier's daily chlorophyll +
temperature** (California, SCCOOS Newport Beach Pier). On a **572-day unseen holdout**:

| Metric | Value |
|---|---|
| Precision @ recall | **73.9% @ 61.5%** (operating point 9%) |
| ROC-AUC / PR-AUC | **0.899 / 0.703** |
| Major blooms caught | **10 of 10**, median first-warning lead **10 days** (range 2–30) |
| DISPATCH (CUSUM) episode precision | **73%**, lead 2–6 days on the biggest events |
| Precision ceiling (measured) | **no threshold beats 73.9% at ≥61.5% recall** on this holdout (the earlier ~79% assumed a 17% base rate; the measured onset rate is 13.6%) |

Cost rule: act when `p > p* ≈ 9%`, valid **only while the cost ratio `R ≥ 9`** (worked default
`R = 10`). Every number here — and every null — is maintained in **`machine learning/`**, the
**source of truth** for all figures.

**Saudi / Gulf status:** the satellite-only replication is an honest **no-skill** result
(land-masked holdout AUC **0.545**; persistence 0.614 beats it; 31% of the box was land). The
**intake fluorometer** — not any satellite product — is the load-bearing sensor. **Nothing is
validated on Saudi water yet.**

---

## Where to start

| If you want… | Read |
|---|---|
| the numbers and the model spec | **`machine learning/`** — start at `machine learning/planning/ML_PLAN.md` and `machine learning/MODEL_CARD.md` |
| the design set (problem, architecture, risk, tests) | **`docs/README.md`** then `docs/PLAN.md` |
| the live site and how it is wired | `webapp/DEPLOY.md` |
| a plain-language tour of the website | `WEBSITE_EXPLAINED.md` |

---

## Layout

```
bloomshield Latest/
├── README.md          ← this file
├── machine learning/  ← THE WORKING MODEL + source of truth for every number
├── docs/              ← design docs: problem, architecture, feasibility, risk, test plan, pitch
├── webapp/            ← the LIVE Next.js site (bloom-shield.com); model runs in-app, no Python service
├── frontend/          ← earlier v4 Next.js app (treatment-response chooser) — lineage, not the live site
└── data/              ← early Gulf-of-Oman HAB dataset + fetch scripts (superseded by machine learning/)
```

### `machine learning/`

The source of truth. Champion model, every measured number v1→v2.5, the documented nulls, the
California case study, the honest no-skill Saudi/Gulf case study, the data-source reference, and
the sensor budget. See `machine learning/README.md`.

### `docs/`

The v4 design set (still current for architecture, problem statement, risk register and test
plan): the forecast-aware controller, the FCI (Fouling-Cost Impact) model, the industry-standard
five responses, the retrospective protocol, the evidence ledger and the pitch material. **Numbers
in `docs/` point to `machine learning/` — that directory wins any disagreement.** See `docs/README.md`.

### `webapp/`

The public site. Next.js, bound to loopback behind Apache (systemd unit `bloomshield`); the
gradient-boosting model is exported to JSON and runs **inside the app**. Deployment and operations:
`webapp/DEPLOY.md`.

### `frontend/`, `data/`

Earlier artefacts kept for lineage — `frontend/` is the v4 response-chooser app; `data/` is the
Gulf-of-Oman HAB matrix and a first notebook. Neither is the live product.

---

## Scope and safety

- **Advisory only.** No write path into plant control exists anywhere in the code; the system
  fences and times a response, it does not operate equipment.
- **No fouling-control claim.** The decision layer times a response and selects one to reduce
  avoided production loss; it makes no claim that it controls or reduces the fouling load.
- **No novelty claim.** The response menu is the industry's own; the adjacent space is occupied
  (see `docs/research/DECISION_LAYER_PRIOR_ART.md`).
- **Every figure carries its basis** (MODELLED / ESTIMATED / measured). This is explicitly a
  research prototype, not a control system.
