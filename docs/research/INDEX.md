# BloomShield v4 — Research Index & Change Log

**Date:** Oct 11, 2026 · **Purpose:** navigate the doc set at **v4.7 (Oct 13, 2026)**, record every place research forced a change,
and keep the open-questions list honest.

> **v4.7 note (photo-based bloom identification).** A first-class component is added —
> **photo-based bloom identification (community / fisher reporting + image classification)**:
> `../architecture/DETECTION_LAYER.md`, figure `../figures/fig09_detection_layer.svg`, product
> tier **P5** (`../business/BUSINESS_MODEL.md` §2.3), evidence entry **E53** and forbidden claim
> **#16** (`EVIDENCE_LEDGER.md`). **Design proposal, NOT built** (grade **D**); no accuracy figure
> of ours. Prior-art and any published classifier performance: `IMAGE_DETECTION_PRIOR_ART.md`.

---

## 1. Document map

```
v4/
├── README.md                            ← index + v3→v4 change log
├── PLAN.md                              ← workstreams W1–W4, gates G1–G2, 9-week schedule
├── problem/PROBLEM_STATEMENT.md         ← latency framing, Shuqaiq 2021 evidence, FCI metric
├── business/BUSINESS_MODEL.md           ← P0–P5 ladder, pricing, unit economics, ceiling
├── business/GTM.md                      ← funnel, target segments, collateral, channel
├── feasibility/FEASIBILITY.md           ← dimension verdicts, K1–K9 kill criteria, decision rule
├── feasibility/RETROSPECTIVE_PROTOCOL.md← the M2/P0 measurement protocol + pre-registered tests (T1–T8)
├── lit/LITERATURE_REVIEW.md             ← re-verified evidence base (+ IOC/IDA Guide No. 78 & IDRA 2024)
├── research/EVIDENCE_LEDGER.md          ← E1–E53 grades + forbidden-claims list
├── research/RESPONSE_OPTIONS.md         ← the industry-standard five, mined from the IOC/IDA guide
├── research/DECISION_LAYER_PRIOR_ART.md ← prior art for the act/wait decision rule
├── research/IMAGE_DETECTION_PRIOR_ART.md← prior art + grading for photo taxon classification
├── research/INDEX.md                    ← (this file)
├── architecture/SYSTEM_ARCHITECTURE.md  ← three-tier system, data flow, build/buy boundary
├── architecture/DETECTION_LAYER.md      ← photo-based bloom identification (proposal; NOT built; E53)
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
| C9 | A raw forecast gives no act/wait decision, and Saudi prediction is already commodity | Reframed the product as a **forecast-aware adaptive pretreatment controller**: a **forecast alert** (lead time + probability + confidence) plus a **risk-and-cost decision layer** (act or wait) | E25–E27; `../research/RESPONSE_OPTIONS.md` |
| C10 | Mined the industry's own reference text directly | Added the **industry-standard five response options** and the guide's own no-lysis statement as first-party evidence — the guide states that broken cells release AOM and **AOM matters more than intact cells** | IOC/UNESCO–IDA Guide No. 78 Ch. 9 (E30–E35); Neumann et al. IDRA WC 2024 (E34, E37); `../research/RESPONSE_OPTIONS.md` |
| C11 | Acting on a probability needs a rule, not a mood | Added the expected-value decision rule **`p\* = 1/(1+R)`, `R = (C_hit − C_mit)/C_fa`**; default `R = 10`, `p\* ≈ 9%` — modelled (ESTIMATED), valid **only while R ≥ 9** (a *ratio*, so an equal error in both costs cancels; at R = 2.5 the same rule says **WAIT** on a 10% signal, p\* = 28.6%) | our model (D) — the layer is **advisory** (human-in-the-loop) and does not control the fouling load; `../feasibility/FEASIBILITY.md` §4.3 |
| C12 | A pre-emptive recommendation must survive scrutiny | Added decision-layer acceptance tests (D1–D3), forecast/decision risks (R18–R22), the retrospective's false-alarm side (T7–T8), and the regulatory "justify a pre-emptive action" angle | `../feasibility/`, `../test_plan/`, `../risk/`, `../regulatory/` |

---

## 2c. What v4.7 changed (Oct 13) — photo-based bloom identification

The project's concentration signals name no **species**, and the species is what decides which of
the five responses is right. A first-class component is added to close that specific gap.

| # | Trigger | Change | Evidence |
|---|---|---|---|
| C13 | Satellites give chlorophyll concentration but no taxon; a buoy gives one point, not spatial extent; the plant's lab sample names the organism but is late | Added **photo-based bloom identification (community / fisher reporting + image classification)**: a phone photo → image classifier → taxon call `{bloom / no-bloom; buoyant dinoflagellate, diatom, cyanobacteria}`, tagged `UNVALIDATED`, feeding species-aware response selection and labelling bloom events for the risk layer | our design (D) — **E53**; prior art in `IMAGE_DETECTION_PRIOR_ART.md` |
| C14 | A taxon call from an uncontrolled photo cannot be trusted like a measurement | Added a **corroboration gate** (second photo / plant lab sample / satellite anomaly), a **human-in-the-loop** rule, failure modes, and a **validation plan with a pre-registered accuracy floor** below which the call is discarded for selection | `../architecture/DETECTION_LAYER.md` |
| C15 | A "we have a classifier" claim would be unearned | Documented as a **design proposal, NOT built** — no classifier, no labelled set, no accuracy figure of ours. Added as product tier **P5**, evidence entry **E53**, forbidden claim **#16** | `../business/BUSINESS_MODEL.md` §2.3; `EVIDENCE_LEDGER.md` E53 / #16; `../figures/fig09_detection_layer.svg` |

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
| Q8 | A **labelled image set** for the P5 photo classifier, and a held-out per-class accuracy figure | collect/curate consented field photos; train + validate; grade the publisher's result | No — but no classifier call is trustworthy without it (E53, `../architecture/DETECTION_LAYER.md` §10) |
| Q9 | Whether cyanobacteria can be separated from eukaryotic algae in a field photo at all | appears in the labelled set's per-class confusion, especially the cyanobacteria row | No — but if it cannot, the class must be dropped or forced to "unknown" (E53) |

---

## 5. Next build order (unchanged in spirit, sharpened in v4)
1. **Get the data** (W1/G1) — no more documents until a contact is in motion.
2. **FCI v0 with literature defaults** (W2.1) so the demo exists even if G1 fails.
3. **Retrospective on a public event** (2008–09 or Shuqaiq 2021) to prove the pipeline and the report.
4. **Controller + guardrails with tests** (W2.3), **including the decision layer and its acceptance
   tests D1–D3** (threshold monotonicity, no churn, reproducibility).
5. **Operator conversations** (W3.2) — the falsification test for the entire premise (K4), which is
   also where the probability-framing trust risk (R19/K9) is measured.
