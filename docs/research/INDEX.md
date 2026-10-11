# BloomShield v4 — Research Index & Change Log

**Date:** Oct 10, 2026 · **Purpose:** navigate v4, record every place research forced a change,
and keep the open-questions list honest.

---

## 1. Document map

```
v4/
├── README.md                            ← index + v3→v4 change log
├── PLAN.md                              ← workstreams W1–W4, gates G1–G2, 9-week schedule
├── problem/PROBLEM_STATEMENT.md         ← latency framing, Sept 2026 evidence, FCI metric
├── business/BUSINESS_MODEL.md           ← P0–P3 ladder, pricing, unit economics, ceiling
├── business/GTM.md                      ← funnel, target segments, collateral, channel
├── feasibility/FEASIBILITY.md           ← dimension verdicts, K1–K5 kill criteria
├── feasibility/RETROSPECTIVE_PROTOCOL.md← the M2/P0 measurement protocol + pre-registered tests
├── lit/LITERATURE_REVIEW.md             ← re-verified evidence base (2 corrections applied)
├── research/EVIDENCE_LEDGER.md          ← E1–E24 grades + forbidden-claims list
├── research/INDEX.md                    ← (this file)
├── architecture/SYSTEM_ARCHITECTURE.md  ← three-tier system, data flow, build/buy boundary
├── architecture/FCI_MODEL.md            ← FCI equations, defaults, calibration, error bands
├── architecture/CONTROLLER_SPEC.md      ← states, setpoints, interlocks, guardrails, tests
├── architecture/MITIGATION_REDESIGN.md  ← carried from v3 (divert → capture → polish)
├── architecture/TIER2_LAYERED_DESIGN.md ← carried from v3 (Tier-2 lineage)
├── regulatory/REGULATORY.md             ← KSA permitting, data governance, discharge rules
├── risk/RISK_REGISTER.md                ← rescored risks, triggers, owners
├── test_plan/TEST_PLAN.md               ← bench-free validation plan and acceptance criteria
├── pitch/EXECUTIVE_SUMMARY.md           ← one page for a plant manager or a judge
├── pitch/PITCH_DECK.md                  ← slide-by-slide plan + hostile Q&A
└── competition/MIYAHTHON_PLAN.md        ← track, schedule, deliverables, judge framing
```

---

## 2. What research changed in v4 (each correction with its evidence)

| # | Trigger | Change | Evidence |
|---|---|---|---|
| C1 | Calcalist Oct 2026: membranes bought, deterioration **not** observed | Headline cost shifts from membrane replacement → **lost production + pretreatment overload**; membrane risk demoted | E7 |
| C2 | Lin 2023 is a freshwater-lake ML study; no TPR figure in it | Forecast-accuracy claim **retracted**; forecasting treated as a commodity input | E13, E23 |
| C3 | Adom full-scale data: 90% chlorophyll/SDI removal but only **30% TEP** | FCI/TEP-control becomes the core justification — the plant's own pretreatment is measurably bad at TEP | E2 |
| C4 | Red Sea SWRO pilot + Jeddah subsurface-intake study | v3's "Gulf TEP evidence thin" **closed**; intake choice reframed as a proven fouling lever | E4, E12 |
| C5 | Evides 2010 dosing unstable at 1–4 mg Fe/L, fixed by in-line coagulation | v3's "0.4–0.8 mg Fe/L" **retracted**; mode-switch story strengthened | E11, E22 |
| C6 | Israel used copper algicide spraying as the emergency answer | Added to the narrative as the paradigm we reject; also a regulatory hook | E8 |
| C7 | Product cannot be proven without plant data | Added a **fallback path**: simulation/public-data product with labels, so G1 failure degrades rather than kills | K1 |
| C8 | Judges punish unhedged numbers | Pre-registered tests + correction ledger + forbidden-claims list made mandatory before any rehearsal | whole ledger |

---

## 3. What did NOT change from v3
- Tier-2 layered mitigation: depth selection → gentle coagulation + DAF → UF in-line backup.
- The design rule: **no oxidant, no added lysis**; low-shear.
- Software/control-only positioning; IP-clean orchestration of published unit processes.
- The one hard dependency: **one real plant's records** (M1/G1).
- Honest market ceiling: niche B2B, single-digit-$M ARR.

---

## 4. Open questions (v4 to-verify)

| # | Question | How to close it | Blocking? |
|---|---|---|---|
| Q1 | One Saudi/Gulf plant's bloom + CIP + chemical + production records | Mentor/SWCC intro; NDA; RETROSPECTIVE_PROTOCOL §2 | **YES — G1** |
| Q2 | Does any GCC operator already run bloom-linked dosing rule-chains? | 10 operator conversations (GTM) | Yes — determines whether we compete with an SOP |
| Q3 | Marine-HAB forecast skill figure | literature search; else keep qualitative | No |
| Q4 | A citable in-line coagulation dose for bloom mode | locate the Evides 2011 detail | No |
| Q5 | Published effect data for copper-algicide spraying (Sept 2026) | watchdog/regulatory sources | No — narrative value only |
| Q6 | Plant-level cost per bloom event in a Gulf plant | Q1 | No (Q1 subsumes it) |

---

## 5. Next build order (unchanged in spirit, sharpened in v4)
1. **Get the data** (W1/G1) — no more documents until a contact is in motion.
2. **FCI v0 with literature defaults** (W2.1) so the demo exists even if G1 fails.
3. **Retrospective on a public event** (2008–09 or Sept 2026) to prove the pipeline and the report.
4. **Controller + guardrails with tests** (W2.3).
5. **Operator conversations** (W3.2) — the falsification test for the entire premise (K4).
