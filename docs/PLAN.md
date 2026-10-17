# BloomShield v4 — Plan
## What we build, in what order, with what gate, by when

**Date:** Oct 10, 2026 · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Owner:** Ahmd (lead) · **Horizon:** MiyahThon prototype phase → final (Dec 14–16) → senior project semester

> **Version note.** `v1.0` in this file is the **frozen model/demo artefact** version (the Nov 30 freeze), not this document's revision — the doc set as a whole is **v4.4 (Oct 12, 2026)**.
>
> **Current state (2026-10-15).** The working model and every measured number live in
> **`../machine learning/`** (source of truth); the product is **public** at **bloom-shield.com**
> (`/` landing, `/Live` plant panel — `../webapp/DEPLOY.md`). The measured champion is
> HistGradientBoosting on ONE pier's daily chlorophyll + temperature (572-day unseen holdout:
> **73.9% precision @ 61.5% recall, ROC-AUC 0.899, PR-AUC 0.703**; 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, first
> warning median 10 days, range 2–30). The workstreams below are the software plan
> *on top of* that model.

---

## 0. The plan in one paragraph

BloomShield v4 is **software**: a **forecast-aware adaptive pretreatment controller**. It consumes
the bloom risk it predicts from the site's own measured record, plus any incoming forecast, and decides **which** pretreatment response to
run, **when**, and **at what confidence**, using a fouling-cost (FCI) model plus a risk-and-cost
decision rule. Three workstreams run in parallel — **DATA (get one plant's records)**, **MODEL
(forecast alert + decision layer + FCI, built and validated in simulation on public data first)**,
**MARKET (a business case an operator or judge believes)**. Gates are pass/fail: if the DATA gate
fails we ship the simulation-only product and say so; if the MODEL gate fails on the
retrospective, the thesis is falsified and we say that instead.

---

## 1. Workstreams

### W1 — DATA (the gate)
**Objective:** obtain one real SWRO plant's records: bloom/diatom & chlorophyll observations,
CIP (clean-in-place) log, chemical dosing log, SDI/TMP trends, production/uptime, membrane
replacement history, tariff/COGS.

| Step | Action | Output | Due |
|---|---|---|---|
| W1.1 | Mentor/SWCC intro — ask for a named operations contact at one Gulf SWRO plant | contact + meeting | Oct 20 |
| W1.2 | Send the **data request sheet** (see `../feasibility/RETROSPECTIVE_PROTOCOL.md` §2) — minimal viable fields, aggregated, NDA-first | signed NDA + first data drop | Nov 3 |
| W1.3 | Confirm the correlation exists: bloom exposure vs CIP/chemical/production cost | corr. plot + verdict | Nov 15 |
| W1.4 | If no plant responds: fall back to public-data-only FCI and label every number SIMULATED | fallback build | Nov 15 |

**Gate G1 (kill/continue):** by Nov 15 we hold (a) a signed NDA + at least 12 months of
records from one plant, or (b) an explicit written "no" from our top 3 targets. A written
no is a result: it tells us to pitch the simulation product and keep hunting.

### W2 — MODEL (the product)
**Objective:** a working forecast-aware controller (alert + decision rule) + FCI model, validated
on whatever real data exists and demonstrated end-to-end on the public-data simulation.

| Step | Action | Output | Due |
|---|---|---|---|
| W2.1 | Implement FCI v0 with **literature-default coefficients** (§`../architecture/FCI_MODEL.md`) | running model, SIMULATED label | Oct 24 |
| W2.2 | Build the data pipeline: CMEMS/satellite chlorophyll + Copernicus + plant record ingestion | replay engine | Oct 31 |
| W2.3 | Implement the controller state machine (IDLE/MONITOR/WATCH/WARN/CRITICAL) + "no oxidant" guardrail | controller + unit tests | Nov 7 |
| W2.3b | Implement the **forecast alert** (lead time + probability) and the **risk-and-cost decision rule** (act when p > p* = 1/(1+R); default R = 10 → **p* ≈ 9%**) | alert + decision layer + unit tests | Nov 7 |
| W2.3c | Encode the **industry-standard five** response set (subsurface / DAF / GMF / UF / containment) from `../research/RESPONSE_OPTIONS.md` as the controller's option menu | response menu + no-oxidant guardrail | Nov 10 |
| W2.4 | Retrospective replay: last bloom → "this is what it cost, this is what the accelerations would have saved" | M2 demo | Nov 15 |
| W2.5 | Calibrate FCI coefficients and the C_hit / C_mit / C_fa decision constants on plant data (if G1 passes) | calibrated model + ±error band | Nov 22 |
| W2.6 | Freeze model version for the hackathon; publish the residual error honestly on the demo page | frozen v1.0-frozen | Nov 30 |

**Decision-threshold condition (W2.3b).** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal error in both costs cancels — what matters is whether the ratio holds. The 'act at ~10%' headline therefore holds **only while R ≥ 9**; at R = 2.5 the same rule says **WAIT** on a 10% signal (p* = 28.6%). Both figures are **MODELLED** (grade D, SIMULATED), not measured — the project has no plant data to calibrate `R`. The layer is **advisory**, human-in-the-loop, and does not control the fouling load.

**Gate G2:** the retrospective must show the model reproduces at least one real bloom's cost
direction and magnitude within the stated error band, or it is not shown to a judge as proof.
The decision constants stay labelled SIMULATED until G1 passes.

### W3 — MARKET (business model + pitch)
**Objective:** a business case that survives a domain expert asking "who pays, how much, why you".

| Step | Action | Output | Due |
|---|---|---|---|
| W3.1 | Finalise pricing + unit economics | `../business/BUSINESS_MODEL.md`, `FINANCIALS.xlsx` | Oct 20 |
| W3.2 | 10 operator conversations (SWCC, ACWA, Veolia Arabia, Doosan, Metito, MEDRC) — ask cost questions, not pitch questions | quote sheet of real pain language | Nov 23 |
| W3.3 | One pilot LOI (intent, not revenue) | LOI PDF | Nov 30 |
| W3.4 | Deck + 90-second backup video, tested twice | deck + video | Dec 7 |
| W3.5 | Rehearse the 5 hostile questions in `../pitch/PITCH_DECK.md` §6 | dry run done | Dec 10 |

### W4 — ASSURANCE (cross-cutting)
Evidence ledger kept current (**now running E1–E38**, including the response-options entries
E30–E37 in `../research/RESPONSE_OPTIONS.md`); every number in the deck traced to a grade A/B
source or labelled SIMULATED; forbidden-claims list enforced at every review. No exceptions.

---

## 2. Nine-week schedule (Oct 10 → Dec 16)

| Week | W1 DATA | W2 MODEL | W3 MARKET |
|---|---|---|---|
| Oct 10–16 | mentor intros; data request drafted | FCI v0 equations + defaults | pricing draft |
| Oct 17–23 | Rabigh bootcamp (Oct 13–15) follow-ups; data request sent | pipeline skeleton (CMEMS ingest) | operator outreach starts |
| Oct 24–30 | NDA negotiation | replay engine on 2008/2026 events | 4 operator calls |
| Oct 31–Nov 6 | first data drop expected | controller state machine + tests | 3 operator calls |
| Nov 7–13 | clean + label the record set | retrospective run #1 | unit economics signed off |
| Nov 14–20 | **G1 read-out (Nov 15)** | retrospective run #2 / calibration | LOI drafted |
| Nov 21–27 | calibration data (if G1 passes) | error band published | LOI chased |
| Nov 28–Dec 4 | fallback labelling if G1 failed | **freeze v1.0 (Nov 30)** | deck built |
| Dec 5–13 | — | demo hardening, backup video | rehearse ×3 |
| **Dec 14–16** | — | live demo | pitch |

---

## 3. Definition of done (per deliverable)

| Deliverable | Done means |
|---|---|
| FCI model | Runs on a replay of at least one historical event; every input sourced; every default labelled; error band stated |
| Controller | State machine implemented with unit tests; mode switches are logged and reversible; oxidant path blocked by an explicit guardrail + test |
| Retrospective (M2) | Produces "$X cost, $Y avoidable" from real or explicitly-simulated records; assumptions listed on the same page |
| Business model | Buyer named, price named, payback arithmetic reproducible in `FINANCIALS.xlsx`, ceiling stated honestly |
| Deck | Every quantitative claim carries a source or a SIMULATED tag; 5 hostile questions answered; backup video tested twice |
| Evidence ledger | No claim in the deck that is not graded in the ledger |

---

## 4. Roles (4-person team)

| Person | Owns | Secondary |
|---|---|---|
| Ahmad Balubaid | Lead, architecture, FCI model | Plant/partner conversations |
| Ahmad Hakeem | Data pipeline, ML/forecast ingestion, replay engine | Controller tests |
| Mohammed Foad | Controller spec, sensor/integration realism, pilot measurement plan | Bench-free validation design |
| Faisal alKhalili | Business model, financials, operator calls, LOI, deck | Evidence ledger upkeep |

---

## 5. Risks to the plan (and the trigger to act)

| Risk | Trigger to act |
|---|---|
| G1 fails — no plant data | Nov 15: switch to simulation-only narrative; still pitch; keep the ask for data as the funding ask |
| Bloom correlation absent in plant data | Immediately reframe from "fouling-$ avoided" to "pretreatment-response latency" — do not hide it |
| Judge discounts a software-only entry in the desalination track | Lead with verified 2026 evidence + working demo, never with ambition |
| Team bandwidth (university load) | Cut W2.6 scope, never cut W1 or the evidence discipline |

---

## 6. What we deliberately do NOT do in v4
- No wet-lab bench (v2's Chamber Gate is dead — physics wall documented in v3).
- No physical device claims; we orchestrate published unit processes.
- **No third-party forecast-accuracy claim** — forecasting is a commodity the Gulf already has
  (E25–E27). We *do* predict the site's own onset risk from the measured champion model
  (HistGradientBoosting; 572-day unseen holdout: 73.9% precision @ 61.5% recall, ROC-AUC 0.899;
  10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium, first warning median **10 days** (range 2–30), one missed; `../machine learning/`) and sell the
  *decision* on top. The forecast alert re-expresses the plant's own signal (or our onset model's
  `p`) as a lead time + probability; for a *consumed* forecast we claim no skill.
- No membrane-replacement-profit claim from the Sept 2026 event; the observed loss was
  downtime and pretreatment overload (see `README.md` §3, item 1).
- No channel-lock on the response set: we encode the industry-standard five
  (`../research/RESPONSE_OPTIONS.md`), we do not invent a sixth treatment.

### 6a. Four ideas we tested and falsified ourselves (2026-10-16/17) — do not re-propose

Every one of these is a *natural* question a judge, a mentor or a new teammate will raise. Each was
tested against real data with a persistence null, and each failed. The measured answers are the
asset; the ideas are not. Ledger entries **E55–E61**; full write-up in
`../machine learning/case_studies/GLOBAL_INSITU_FEASIBILITY.md`.

| Idea | Measured result | What we say instead |
|---|---|---|
| **Pool public in-situ data across continents into one model** | Works *within* a region (Europe, 85 held-out stations: **AUC 0.829** v a 0.728 null) but **loses to the null across continents** (Europe→N. America **0.683 v 0.710**) | The site's own record is the load-bearing input. That is the ask, not a nice-to-have. |
| **Detect blooms with satellite only** | At Tampa Bay, same-day, no forecast required: **AUC 0.651** (PR-AUC 0.197), decaying to **0.584** at 7 days, against the in-situ model's **0.941**. Only **21%** of box pixels are valid on an average day | Satellite is a **context layer**, never the detection claim. |
| **Predict the bloom's direction of travel** | Arrival order tracks distance from the Gulf mouth (r = +0.56) but **permutation p = 0.109**; wind/current "signal" is **seasonal** (4/8 months within-month) and the current anomaly is **1.2 cm/s ≈ 7.5 km/week** | Not a product. A direction claim would need a Lagrangian drift model with assimilated currents — a different build, and one we would scope before promising. |
| **Add wind as a feature** | Paired leave-one-station-out, same stations: **+0.018 AUC, 95% CI [−0.006, +0.041] — includes zero**; helped on 8/14 stations | Wind stays out of the feature set. Consistent with the earlier California (wind degraded the model) and Gulf (rejected) results. |

**Why this section exists.** Two failure modes are worse than being wrong: re-litigating a settled
question, and letting a judge discover a falsified claim we never mentioned. This table closes both.