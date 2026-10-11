# BloomShield — v4

Consolidated, organized v4 project. Everything BloomShield **v4** in one place.

> **This is a copy.** The originals still live in `/root/BloomShield/BloomShield/`
> (`docs/v4/`, `FrontEnd v4/`, `data/`). Nothing was deleted.

---

## Layout

```
bloomshield/
├── README.md          ← this file
├── docs/              ← v4 planning + design docs (22 files)
├── frontend/          ← the v4 Next.js app (52 files)
└── data/              ← HAB dataset + fetch scripts (15 files, 182 MB)
```

### `docs/` — v4 design

The full v4 documentation set. Start with `PLAN.md`, then `README.md`.

| folder | contents |
|---|---|
| `architecture/` | **CONTROLLER_SPEC.md** (the mitigation-response chooser), SYSTEM_ARCHITECTURE, FCI_MODEL, TIER2_LAYERED_DESIGN, MITIGATION_REDESIGN |
| `business/` | BUSINESS_MODEL, GTM, FINANCIALS.xlsx |
| `feasibility/` | FEASIBILITY, RETROSPECTIVE_PROTOCOL |
| `competition/` | MIYAHTHON_PLAN |
| `lit/` | LITERATURE_REVIEW |
| `pitch/` | EXECUTIVE_SUMMARY, PITCH_DECK |
| `problem/` | PROBLEM_STATEMENT |
| `regulatory/` | REGULATORY |
| `research/` | EVIDENCE_LEDGER, INDEX |
| `risk/` | RISK_REGISTER |
| `test_plan/` | TEST_PLAN |

**The key v4 doc is `architecture/CONTROLLER_SPEC.md`** — the Response Controller
Specification. It turns a bloom load index `L(d)` + the FCI model into a
*recommendation*: which response mode, at what intensity, starting when, and with
what rationale. Six states (`IDLE → MONITOR → WATCH → WARNING → CRITICAL →
THROTTLE`), hysteresis (`T_up` 6 h / `T_down` 24 h), and a decision table.

### `frontend/` — the v4 app

Next.js app. The mitigation-choosing logic lives in:

- `src/lib/treatment-response.ts` — maps replay state → the response frame
- `src/hooks/use-operations.ts` — the operations state machine
- `src/data/scenario.ts` — `recommendationStage` / `treatmentStage` / `finalStage`
- `src/components/fci.tsx` — the FCI cost strip
- `src/components/mitigation-panel.tsx`, `response-demo.tsx`, `response-panel.tsx`
- `src/services/providers.ts`, `src/types/operations.ts`

```bash
cd frontend
npm install
npm run dev      # demo at /demo
npm run build
```

### `data/` — HAB dataset

The supervised-data work for the bloom-prediction model. **Not part of the
frontend build.**

```
data/
├── HAB_MODEL_LITERATURE.md          ← how others build coastal HAB models
├── raw/
│   ├── gulf_oman/                   ← the real target: Fujairah box, 1998–2026
│   │   ├── oc_4km_multi.nc          133 MB · CHL + DINO/DIATO/HAPTO (functional types)
│   │   ├── phy_glorys.nc             13 MB · SST, salinity, currents, SSH, MLD
│   │   ├── bgc_025.nc               2 MB · gap-free chl, no3, po4, o2, si
│   │   └── wind_0125.nc              34 MB · hourly wind, 2007–2026
│   ├── nerrs/                       ← Florida PoC sensor data (WQP)
│   ├── satellite/                   ← Florida PoC CMEMS OLCI
│   └── station.json
└── scripts/
    ├── cmems_env.sh                 ← loads Copernicus credentials (env-var route)
    └── fetch_gulf_oman_cmems.sh     ← re-runnable download
```

Reproduce the Gulf of Oman download:

```bash
cd data/scripts
bash fetch_gulf_oman_cmems.sh 1998-01-01 2026-10-11
```

See `data/raw/gulf_oman/README.md` for coverage, quality numbers, and the two
traps (credentials-file bug, and the 0.25° wind product ending in 2009).

---

## Status

- **FrontEnd v4** — restored from git (`8f210bb`), byte-identical, complete
- **data/** — Gulf of Oman matrix complete (4 sources, all checksums verified)
- **Next:** Phase 2 feature engineering — chlorophyll anomaly vs day-of-year
  climatology, 8-day composites, lags
