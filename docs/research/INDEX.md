# BloomShield v4 — Research Index & Change Log

**Date:** Oct 11, 2026 · **Purpose:** navigate the doc set at **v4.9 (Oct 13, 2026)**, record every place research forced a change,
and keep the open-questions list honest.

> **v4.9 note (2026-10-13) — photo-based bloom identification REMOVED.** By founder decision,
> the **photo-based bloom identification / fisher-reporting feature is removed from the project**.
> Deleted: `../architecture/DETECTION_LAYER.md`, `../architecture/FISHER_INTAKE.md`,
> `IMAGE_DETECTION_PRIOR_ART.md`, `FISHER_REPORTING_PRIOR_ART.md` (git history preserves them).
> Product tier **P5** deleted — the ladder returns to **P0–P4**. Ledger entries **E53/E54 struck**
> as **RETRACTED/RETIRED v4.9** (entry numbers kept so cross-references resolve); forbidden
> claims **#16/#17 remain in force**. The v4.7/v4.8 change-log sections below (2c, 2d) are kept
> as a dated record of what was added and then removed; their artefacts no longer exist.

---

## 1. Document map

```
v4/
├── README.md                            ← index + v3→v4 change log
├── PLAN.md                              ← workstreams W1–W4, gates G1–G2, 9-week schedule
├── problem/PROBLEM_STATEMENT.md         ← latency framing, Shuqaiq 2021 evidence, FCI metric
├── business/BUSINESS_MODEL.md           ← P0–P4 ladder, pricing, unit economics, ceiling
├── business/GTM.md                      ← funnel, target segments, collateral, channel
├── feasibility/FEASIBILITY.md           ← dimension verdicts, K1–K9 kill criteria, decision rule
├── feasibility/RETROSPECTIVE_PROTOCOL.md← the M2/P0 measurement protocol + pre-registered tests (T1–T8)
├── lit/LITERATURE_REVIEW.md             ← re-verified evidence base (+ IOC/IDA Guide No. 78 & IDRA 2024)
├── research/EVIDENCE_LEDGER.md          ← E1–E54 grades (E53/E54 struck v4.9) + forbidden-claims list
├── research/RESPONSE_OPTIONS.md         ← the industry-standard five, mined from the IOC/IDA guide
├── research/DECISION_LAYER_PRIOR_ART.md ← prior art for the act/wait decision rule
├── research/CURRENT_DECISION_LAYER_SAUDI.md ← how the plant side decides today (who/data/actions, graded, 2026-10-13)
├── research/CURRENT_DECISION_LAYER_GLOBAL.md ← how bloom decisions are made worldwide (WHO/alert levels/SWRO matrices, graded, 2026-10-13)
├── research/INDEX.md                    ← (this file)
├── research/HAB_EVENTS_MIDDLE_EAST.md   ← sourced Gulf/Red Sea HAB-event dataset + trend verdict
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
├── pitch/PROMPT_INVESTOR.md             ← AI prompt: investor deck ("the bet sheet")
├── pitch/PROMPT_JUDGES.md               ← AI prompt: judge deck ("claim · evidence · falsifier")
└── competition/MIYAHTHON_PLAN.md        ← track, schedule, deliverables, judge framing
```

---

## 2. What research changed in v4 (each correction with its evidence)

| # | Trigger | Change | Evidence |
|---|---|---|---|
| C1 | Plant-level events (Shuqaiq 2021; 2008–09 Gulf) record production/pretreatment losses, not membrane failure | Headline cost shifts from membrane replacement → **lost production + pretreatment overload**; membrane risk demoted | E28, E5 |
| C2 | Lin 2023 is a freshwater-lake ML study; no TPR figure in it | Forecast-accuracy claim **retracted**; forecasting treated as a commodity input | E13, E23 |
| C3 | Full-scale 300,000 m³/d study (site generic): 90% chlorophyll/SDI removal but only **30% TEP** | FCI/TEP-control becomes the core justification — the plant's own pretreatment is measurably bad at TEP | E2 |
| C4 | Red Sea SWRO pilot + Jeddah subsurface-intake study | v3's "Gulf TEP evidence thin" **closed**; intake choice reframed as a proven fouling lever | E4, E12 |
| C5 | Evides 2010 dosing unstable at 1–4 mg Fe/L, fixed by in-line coagulation | v3's "0.4–0.8 mg Fe/L" **retracted**; mode-switch story strengthened | E11, E22 |
| C6 | 2008–09 Gulf shutdowns attributed to TEP/pretreatment clogging, not membrane death | Strengthens the latency framing — the loss is load and uptime, not membranes | E4 |
| C7 | Product cannot be proven without plant data | Added a **fallback path**: simulation/public-data product with labels, so G1 failure degrades rather than kills | K1 |
| C8 | Judges punish unhedged numbers | Pre-registered tests + correction ledger + forbidden-claims list made mandatory before any rehearsal | whole ledger |

---

## 2b. What v4.1 changed (Oct 11) — the forecast-aware reframe

A second research session forced the product framing to sharpen.

| # | Trigger | Change | Evidence |
|---|---|---|---|
| C9 | A raw forecast gives no act/wait decision, and Saudi prediction is already commodity | Reframed the product as a **forecast-aware adaptive pretreatment controller**: a **forecast alert** (lead time + probability + confidence) plus a **risk-and-cost decision layer** (act or wait) | E25–E27; `../research/RESPONSE_OPTIONS.md`. **Scope note (v4.3):** E25/E27 are NCEC *environmental* monitoring and an unverified 24–72 h claim — see `EVIDENCE_LEDGER.md` §4 / C15. "Prediction is not ours to sell" survives; "operators already receive intake forecasts" does **not** |
| C10 | Mined the industry's own reference text directly | Added the **industry-standard five response options** and the guide's own no-lysis statement as first-party evidence — the guide states that broken cells release AOM and **AOM matters more than intact cells** | IOC/UNESCO–IDA Guide No. 78 Ch. 9 (E30–E35); Neumann et al. IDRA WC 2024 (E34, E37); `../research/RESPONSE_OPTIONS.md` |
| C11 | Acting on a probability needs a rule, not a mood | Added the expected-value decision rule **`p\* = 1/(1+R)`, `R = (C_hit − C_mit)/C_fa`**; default `R = 10`, `p\* ≈ 9%` — modelled (ESTIMATED), valid **only while R ≥ 9** (a *ratio*, so an equal error in both costs cancels; at R = 2.5 the same rule says **WAIT** on a 10% signal, p\* = 28.6%) | our model (D) — the layer is **advisory** (human-in-the-loop) and does not control the fouling load; `../feasibility/FEASIBILITY.md` §4.3 |
| C12 | A pre-emptive recommendation must survive scrutiny | Added decision-layer acceptance tests (D1–D3), forecast/decision risks (R18–R22), the retrospective's false-alarm side (T7–T8), and the regulatory "justify a pre-emptive action" angle | `../feasibility/`, `../test_plan/`, `../risk/`, `../regulatory/` |

---

## 2c–2d. v4.7 (photo-based bloom identification) and v4.8 (fisher intake channel) — REMOVED v4.9

> **v4.9 note (2026-10-13).** The photo-based bloom identification / fisher-reporting feature
> added in v4.7–v4.8 (rows C13–C18) was **removed from the project** by founder decision
> (2026-10-13). The specs, the prior-art files (`IMAGE_DETECTION_PRIOR_ART.md`,
> `FISHER_REPORTING_PRIOR_ART.md`) and the figures were deleted; ledger **E53/E54** are struck as
> **RETRACTED/RETIRED v4.9**; forbidden claims **#16/#17** remain in force. The species gap these
> rows addressed is now stated as an **open gap** filled by the plant's own lab sample
> (`../problem/PROBLEM_STATEMENT.md` §3). Git history preserves the removed rows.

---

## 3. What did NOT change from v3
- Tier-2 layered mitigation: depth selection → gentle coagulation + DAF → UF in-line backup.
- The design rule: **no oxidant, no added lysis**; low-shear.
- Software/control-only positioning; IP-clean orchestration of published unit processes.
- The forecast-aware framing does not touch this: prediction stays an **input**, and the no-lysis rule is now double-anchored (our thesis **and** the industry guide's own words, E30).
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
| Q5 | Published effect data for oxidant/algicide use during a bloom | watchdog/regulatory sources | No — narrative value only |
| Q6 | Plant-level cost per bloom event in a Gulf plant | Q1 | No (Q1 subsumes it) |
| Q7 | Does a plant's record contain the **false-alarm side** (`C_fa`) at all — the input needed to calibrate `p\*`? | Q1 (extended retrospective §4b, test T7) | No (Q1 subsumes it; K8 if absent) |

---

## 5. Next build order (unchanged in spirit, sharpened in v4)
1. **Get the data** (W1/G1) — no more documents until a contact is in motion.
2. **FCI v0 with literature defaults** (W2.1) so the demo exists even if G1 fails.
3. **Retrospective on a public event** (2008–09 or Shuqaiq 2021) to prove the pipeline and the report.
4. **Controller + guardrails with tests** (W2.3), **including the decision layer and its acceptance
   tests D1–D3** (threshold monotonicity, no churn, reproducibility).
5. **Operator conversations** (W3.2) — the falsification test for the entire premise (K4), which is
   also where the probability-framing trust risk (R19/K9) is measured.

---

## 6. Change log (dated lines)

- **2026-10-13** — Added `CURRENT_DECISION_LAYER_GLOBAL.md`: operational survey of how bloom decisions
  are actually made worldwide (desal/water intakes, sensor→alarm→action chains, shellfish closures,
  commercial products). Verdict: all deployed decision layers run on concentration/statute/judgement;
  the cost-priced act/wait layer remains unoccupied — confirms, does not upgrade, `DECISION_LAYER_PRIOR_ART.md`.
