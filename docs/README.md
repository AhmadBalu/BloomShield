# BloomShield v4 — The Bloom-Fouling Avoidance Platform
## Version index & what changed from v3

**Date:** Oct 10, 2026 · **Status:** v4.9 (Oct 13, 2026) · **Author:** Ahmd + Hermes
**Team:** 4-person Effat University CS team · **Target:** MiyahThon 3 (Jeddah, Dec 2026)

> **v4.9 note (2026-10-13) — photo-based bloom identification REMOVED.** By founder decision, the
> **photo-based bloom identification / fisher-reporting feature is removed from the project** —
> it is no longer part of any product surface (P5 deleted; the ladder returns to P0–P4), and
> `architecture/DETECTION_LAYER.md`, `architecture/FISHER_INTAKE.md`,
> `research/IMAGE_DETECTION_PRIOR_ART.md` and `research/FISHER_REPORTING_PRIOR_ART.md` were
> deleted (git history preserves them). Ledger entries **E53/E54 are struck** as
> **RETRACTED/RETIRED v4.9**; forbidden claims **#16/#17 remain in force**.

> **Current state (2026-10-15) — read this before quoting any number.** The working model, the live
> website and every measured figure now live **outside this doc set**:
> - **`machine learning/`** is the **source of truth** for every ML number (champion, holdout
>   metrics, nulls, closed sensor sweep). Start at `machine learning/planning/ML_PLAN.md` and
>   `machine learning/MODEL_CARD.md`.
> - The product is **public**: **bloom-shield.com** serves the landing page at `/` and the
>   operational plant panel at **/Live** (overview / map with a 2019–2026 history slider / bloom
>   history / plant view). Operations in `../webapp/DEPLOY.md`.
> - **Measured champion:** HistGradientBoosting on ONE pier's daily chlorophyll + temperature —
>   **73.9% precision @ 61.5% recall, ROC-AUC 0.899, PR-AUC 0.703** on a **572-day unseen
>   holdout**; 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, first warning median **10 days** (range 2–30), DISPATCH 73%, one sudden-onset major
>   missed; no threshold beats 73.9% precision at ≥61.5% recall (the earlier ~79% ceiling assumed a 17% base rate — superseded; measured onset rate 13.6%).
> - **Saudi/Gulf:** the satellite-only replication is an honest **no-skill** result (land-masked
>   holdout AUC **0.545**; persistence 0.614 beats it; 31% of the box is land). The **intake
>   fluorometer** — not any satellite product — is the load-bearing sensor. **Nothing is validated
>   on Saudi water yet.**

> **Revision note.** This index is at **v4.4 (Oct 12, 2026)**. The `v4.1`/`v4.2` labels below are historical change-log markers (when each change landed), kept as a record.
>
> **v4.5 sweep (de-foreignisation).** Foreign, single-country material was removed from every
> project material and the problem evidence re-anchored on the **regional** record — **Shuqaiq,
> Red Sea, Saudi Arabia (Aug 2021)** as the lead case (E28), supported by the **2008–09 Arabian
> Gulf** (E5). No finding was deleted; the full-scale 300,000 m³/d TEP result (E2) is kept with a
> generic site descriptor. Ledger entries E6/E7/E8 are retired (see `research/EVIDENCE_LEDGER.md`
> §8 C19).

---

## 1. What v4 is

**BloomShield is a predict-then-decide system.** It predicts this site's seasonal bloom risk from its own measured record, consumes the bloom
forecast a plant already receives — it does **not** forecast — and decides **which** pretreatment
response to run, **when**, and **at what confidence**. Forecasting is an input, not our claim:
Saudi Arabia already runs smart buoys and AI intake models 24–72 h ahead (E25–E27).

v3 pivoted from physics (a device that kills algae) to economics (**a control layer that
tells an operator what a bloom will cost and how to avoid the cost**). v4 is the version
that turns that pivot into a **defensible, evidence-graded, buildable product plan** —
and it is the first version whose central claims were re-verified against primary sources
before being written down.

Three things define v4:

1. **Evidence hardening.** Every load-bearing citation was re-checked this round. Two v3
   claims failed verification or were mis-attributed and are corrected below.
2. **Sharpened problem statement.** The Shuqaiq event (Saudi Red Sea, Aug 2021) and the
   regional record are now documented well enough to say precisely what the loss was — and,
   honestly, what it was *not*.
3. **A build plan with numbers.** The FCI model, the controller state machine, the
   retrospective protocol and the pilot measurement plan are now specified, not gestured at.

**v4.2 adds the product framing above** and two controller capabilities: a **forecast alert**
(lead time + probability) and a **risk-and-cost decision layer** (act when p exceeds
p* = 1/(1+R); default R = 10 → p* ≈ 9%). The response menu is now the **industry-standard five**.
§3b logs the change.

The act/wait headline is condition-dependent: `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal
error in both costs cancels, and 'act at ~10%' holds **only while R ≥ 9** (at R = 2.5 the same rule
says **WAIT** on a 10% signal, p* = 28.6%). `p* ≈ 9%` is **MODELLED** (grade D, SIMULATED), not
measured — no plant data exists to calibrate `R`. The layer is **advisory**, human-in-the-loop, and
does not control the fouling load.

---

## 2. Document map

```
v4/
├── README.md                      ← (this file) index + v3→v4 change log
├── PLAN.md                        ← the v4 work plan: workstreams, gates, 9-week plan
├── problem/PROBLEM_STATEMENT.md   ← problem as money; Shuqaiq 2021 evidence; FCI metric
├── business/
│   ├── BUSINESS_MODEL.md          ← segments, pricing, unit economics, ceiling
│   ├── GTM.md                     ← go-to-market, pilot LOI path, channel partners
│   └── FINANCIALS.xlsx            ← 3-year model, pricing sheet, scenario table
├── feasibility/
│   ├── FEASIBILITY.md             ← honest dimension-by-dimension verdict + kill criteria
│   └── RETROSPECTIVE_PROTOCOL.md  ← M2: how to prove fouling-$ on one plant's records
├── lit/LITERATURE_REVIEW.md       ← re-verified evidence base, gaps stated plainly
├── research/
│   ├── EVIDENCE_LEDGER.md         ← every claim → source → grade → forbidden claims (E1–E54)
│   ├── RESPONSE_OPTIONS.md        ← the industry-standard five, mined from the IOC/IDA guide (E30–E37)
│   ├── DECISION_LAYER_PRIOR_ART.md← prior-art check for the act/wait decision rule
│   └── INDEX.md                   ← change log (v3→v4) and open to-verify list
├── architecture/
│   ├── SYSTEM_ARCHITECTURE.md     ← 3-tier system, data flow, what we build vs buy
│   ├── FCI_MODEL.md               ← the Fouling-Cost Impact model, equations + calibration
│   ├── CONTROLLER_SPEC.md         ← control states, setpoints, interlocks, fail-safes
│   ├── MITIGATION_REDESIGN.md     ← carried from v3 (divert → capture → polish)
│   └── TIER2_LAYERED_DESIGN.md    ← carried from v3 (lineage of the Tier-2 decision)
├── regulatory/REGULATORY.md       ← KSA permits, data-sharing, chemical & discharge rules
├── risk/RISK_REGISTER.md          ← rescored risks with owners + triggers
├── test_plan/TEST_PLAN.md         ← bench-free validation: simulation + pilot protocol
├── figures/                       ← generated SVG figures (fig01–fig14 + intake-types.svg); see figures/README.md
├── pitch/
│   ├── EXECUTIVE_SUMMARY.md       ← one-page, for a plant manager or a judge
│   ├── PITCH_DECK.md              ← slide-by-slide deck plan + judge Q&A
│   ├── AI_DECK_PROMPT.md          ← single combined AI prompt (13 slides, both audiences)
│   ├── PROMPT_INVESTOR.md         ← AI prompt: 11-slide investor deck ("the bet sheet")
│   └── PROMPT_JUDGES.md           ← AI prompt: 12-slide judge deck ("claim · evidence · falsifier")
└── competition/MIYAHTHON_PLAN.md  ← track choice, schedule, deliverables, Q&A
```

**Outside this `docs/` tree:** **`machine learning/`** holds the working model and is the **source
of truth for every number** (this doc set points to it rather than keeping a second copy); the
**`webapp/`** folder holds the **live** Next.js site at bloom-shield.com (`webapp/DEPLOY.md`).

---

## 3. v3 → v4 change log (what research changed, and what we corrected)

| # | v3 statement | v4 status | Detail |
|---|---|---|---|
| 1 | Membrane replacement pitched as the flagship bloom cost | **CORRECTED** | The documented plant-level events (Shuqaiq, E28; 2008–09 Gulf, E5) show the loss was **production, chemicals and pretreatment overload**, with pretreatment clogging — not membrane failure — the recorded cause. v4 demotes membrane replacement to a second-order risk. *(v4.5: the foreign event and the membrane-stockpile figure that first drove this correction were removed from every material — no claim depended on them.)* |
| 2 | "ML forecast onset accuracy TPR 45–60% (Lin 2023)" | **CORRECTED — mis-attributed** | Lin, Pierson & Mesman 2023 (GMD 16:35–53) exists and does show data-driven bloom forecasting — in a **well-monitored freshwater mesotrophic lake**, not marine/coastal HABs, and the 45–60% figure is not in it. v4 cites it as "forecasting is feasible but skill-limited" and states plainly that **we have no verified marine-HAB TPR figure**. |
| 3 | "TEP dominance in Gulf SWRO is unproven" | **CLOSED** | Verified Gulf/Red-Sea evidence found: Red Sea SWRO pilot study links TEP in RO feed to fouling (Li et al., *Desalination* 383, 2016, KAUST); 2008 Gulf shutdowns attributed to TEP/pretreatment clogging; a full-scale **300,000 m³/d Mediterranean SWRO plant** (peer-reviewed) shows conventional pretreatment cut chlorophyll/SDI ~90% but TEP only **~30%**. |
| 4 | "UF + in-line coagulation at 0.4–0.8 mg Fe/L (Evides)" | **DOWNGRADED** | Evides Oosterschelde (3 years of UF-as-SWRO-pretreatment during algal blooms) is real; the **verified** figure is that buffer-tank dosing was **unstable at 1–4 mg Fe/L** in 2010 and the fix was **moving coagulation in-line** for the 2011 bloom. The 0.4–0.8 figure was not verified → do not cite it. |
| 5 | "DAF is the industry standard for algal water" | **CONFIRMED + strengthened** | Ghallilah (RAK, 68 Ml/d, FEWA/Aquatech) DAF for red tide — confirmed. DAF > conventional gravity settling for algal-laden water — confirmed (*Desal. Water Treat.* 245 (2022) 45). |
| 6 | "Intake depth switching avoids the bloom" | **STRENGTHENED, with a caveat** | Saudi-specific evidence: subsurface (well) intakes at three Jeddah SWRO plants removed ~all algae, up to 99% of bacteria, 84–100% of biopolymer NOM and a high share of TEP. Caveat: that is a **capex intake-design** result, not a moving-tap result — it proves intake choice is a fouling lever, not that our controller works. |
| 7 | Tier-2 stack (depth-select → gentle coag + DAF → UF + in-line coag) | **KEPT in v4, then REPLACED in v4.2** | No research overturned it *in v4*; only the Fe/L figure moved. v4.2 replaced the menu with the industry-standard five (§3b, row 11). |
| 8 | "No oxidant → no added lysis" | **KEPT** | The rule is the guide's own consensus (E30) and carries a public-health justification (E39): oxidative lysis releases AOM, and the guide states AOM matters more than the intact cells. *(v4.5 removed the foreign algicide illustration; the rule stands on the guide, not on that example.)* |
| 9 | Software/control-only, IP-clean | **KEPT** | Still orchestrating published unit processes; no device patents claimed. |

### 3b. v4.1 → v4.2 change log (product framing)

| # | v4.1 | v4.2 status | Detail |
|---|---|---|---|
| 10 | Product described as a "decision layer" (which method by species) | **REFINED** | Now a **forecast-aware adaptive pretreatment controller**: it consumes the forecast and decides *which* response, *when*, and *at what confidence*. Forecasting is explicitly an **input**, not our claim (E25–E27). |
| 11 | Response menu was depth-selection / DAF / UF / throttle / oxidant | **REPLACED** | With the industry-standard five from the IOC/UNESCO–IDA guide: subsurface intake (*avoid*) → coagulation + DAF (*separate gently*) → coagulation + GMF (*separate conventionally*; the most-used SWRO pretreatment today) → coagulation + UF/MF (*polish*) → containment (throttle/stop + DBNPA + CIP). Oxidative lysis is the rejected counterfactual. Page-cited in `research/RESPONSE_OPTIONS.md` (E30–E37). |
| 12 | No explicit act/wait rule | **ADDED** | Risk-and-cost decision layer: act when p > p* = C_fa/(C_fa + (C_hit − C_mit)) = 1/(1+R). Default R = 10 → **p* ≈ 9%** (*SIMULATED*); because the payoff is asymmetric, a ~10% bloom risk already justifies pre-dosing. |
| 13 | No forecast alert | **ADDED** | The controller raises a lead-time + probability alert ("bloom at intake in ~8 h, P = 62%") so the plant can top up chemicals, prepare storage, staff the shift and pre-position DAF/UF. Latency, not membrane destruction, is the dominant verified cost (E20). |

---

## 4. The one-line v4 thesis

> **BloomShield is a predict-then-decide system — it predicts the site's risk, consumes any bloom
> forecast the plant receives and decides which response, when, and at what confidence.**
>
> A bloom does not have to kill your membranes to cost you money. It costs you when the
> response is **wrong for the species** — or arrives after the load. Saudi Arabia already runs
> regional bloom monitoring (E25/E26), and at the documented plants the bloom-relevant
> pretreatment is built (E41/E42). We sell the
> **decision**: which method, for *this* species, at what confidence and what cost — priced in
> fouling-$, not in cells removed.

---

## 5. Honest status (do not dress this up)

| Claim | Status |
|---|---|
| Problem is real and evidenced | **A/B** — verified news + peer-reviewed chemistry; no plant-level $ breakdown in public |
| The onset model works on California | **MEASURED** — 73.9% precision @ 61.5% recall, ROC-AUC 0.899, PR-AUC 0.703 on a 572-day unseen holdout; 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, first warning median **10 days** (range 2–30), DISPATCH 73%; no threshold beats 73.9% at ≥61.5% recall (the earlier ~79% assumed a 17% base rate) |
| Saudi/Gulf satellite-only onset | **NO SKILL (measured)** — land-masked holdout AUC 0.545; persistence 0.614 beats it; 31% of the box was land. The in-situ intake sensor is load-bearing; **nothing validated on Saudi water yet** |
| The product is live | **PUBLIC** — bloom-shield.com (`/` landing, `/Live` plant panel); systemd unit `bloomshield` |
| TEP survives conventional pretreatment | **A** — full-scale data |
| Saudi already monitors + forecasts | **B/C** — 35 smart buoys (NCEC); SWCC/ACWA/TAQA AI forecasts 24–72 h (E25–E27). **Do not pitch prediction.** |
| The industry-standard five responses | **B** — IOC/UNESCO–IDA Guide No. 78, page-cited per option (E30–E37). Consensus manual → B, not A (regraded v4.2) |
| No-lysis also protects the toxin barrier | **B** — Guide Ch. 6 §6.2/§6.6, Ch. 8 §8.3; toxins stay intracellular and are removed in pretreatment (E39). Limit at E40 |
| Forecast alert (lead time + probability) | **D** — our construction on top of the plant's existing forecast (E25–E27); a translation of their signal, not a prediction |
| Act/wait decision rule (p* ≈ 9%; valid only while R ≥ 9) | **D** — our reasoning; C_hit, C_mit, C_fa stay **SIMULATED** until one plant's records (M1/G1) |
| **Method-by-species selection + cost-loss threshold** is a *domain transfer*, not a moat | **D** — the adjacent space is **occupied** (SEAWATCH®/Fugro sells desalination intake forecasts with pre-event DAF/dosing activation; Spectromarine sells "predictive biofouling control"; Luhede et al. 2025 applies the same threshold to a fishery). Surviving claim: applying cost-loss decision theory at an SWRO intake with a no-lysis menu — an incumbent can add it in a sprint (E21 **RETRACTED**, C18) |
| ~~Photo-based bloom identification (P5) + fisher intake channel~~ | **REMOVED v4.9** — feature deleted from the project by founder decision (2026-10-13); no longer part of any product surface. Ledger E53/E54 struck as **RETRACTED/RETIRED v4.9**; forbidden claims #16/#17 remain in force |
| Our controller improves outcomes | **UNPROVEN** — simulation + one plant pilot required; this is the whole bet |
| Market | niche B2B, **single-digit-$M ARR** ceiling; wins MiyahThon, not a unicorn |

**The gate has not moved: one real plant's bloom + CIP/chemical/production records (M1).**
Everything else in v4 is buildable without it; the product is not provable without it.
