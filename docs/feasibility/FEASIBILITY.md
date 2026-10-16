# BloomShield v5 — Feasibility Study
## Can four CS students build and prove a bloom-response control layer?

**Date:** Oct 10, 2026 · **Status:** v5 (Oct 16, 2026) · **Author:** Ahmd + Hermes
**Purpose:** answer honestly, with kill criteria, whether this is buildable — and what
would prove us wrong.

> **v5 note (2026-10-16).** Reconciled to the measured ML set (`../machine learning/`): the
> California onset model is **measured** (69.4% precision @ 55.8% recall, ROC-AUC 0.887, 6 of 8 major blooms at the never-miss tier
> major blooms caught, 572-day unseen holdout); **no model is validated on Saudi water yet**
> (satellite-only Gulf replication = **NO-SKILL**). The sensing hardware is the customer's
> **optional capital decision**, not the product; the product is the decision layer, sold
> **free audit → Monitor subscription → success fee per validated catch → fleet licence**.

---

## 1. The question, made falsifiable

Can a 4-person CS team, within the MiyahThon prototype window (Oct 25 – Nov 30) and one
semester thereafter, build software that:

1. Converts a bloom signal (public satellite/CMEMS data + a plant's own records) into a
   **Fouling-Cost Impact (FCI)** number an operator recognises as theirs;
2. Recommends and sequences a **response** (depth selection → gentle coagulation + DAF →
   UF in-line coagulation, with a hard no-oxidant guardrail) that reduces response latency;
3. **Demonstrates** the value on a replayed historical event, with every assumption on the page?

---

## 2. Feasibility by dimension

| Dimension | Verdict | Why |
|---|---|---|
| Data availability (bloom side) | ✅ | Copernicus/CMEMS chlorophyll, SST and operational HAB products are open and free; no gatekeeper |
| Data availability (plant side) | ❌→🟡 | Everything hinges on **one plant's records**. Not obtainable online. This is the single hard dependency (G1) |
| Modelling — FCI | 🟡 | The equation is ordinary engineering; the **coefficients** need plant data. Shippable with literature defaults, clearly labelled SIMULATED |
| Modelling — onset prediction | ✅ **measured**, but not the event-forecast product | Our California onset model is **measured and reproducible** (69.4% precision @ 55.8% recall, ROC-AUC 0.887, 6 of 8 majors at the never-miss tier, 7 of 8 with the ramp tier, on a 572-day unseen holdout). It is an early-warning *risk* layer with a ≤7-day window — not a day-level event forecast — and we still consume the plant's existing event forecast |
| Control logic | 🟡 | State machine, hysteresis and guardrails are pure CS and testable in simulation. Whether a plant *acts* on the recommendation is a commercial question, not a technical one — the layer is advisory and has **no write path to plant control** |
| Forecast/onset alert (lead time + probability + confidence) | ✅ | The alert is a mapping plus a provenance tag — pure software. Backed by the **measured California onset model** (§5); we hold **no verified figure for Gulf/Red-Sea water** and never claim one (§4.1) |
| Decision layer (expected-value rule) | 🟡 | The arithmetic is ordinary; the **costs** `C_fa`, `C_hit`, `C_mit` need one plant's records to calibrate. Shippable with literature defaults, labelled ESTIMATED (§4.3) |
| Domain knowledge (RO/TEP chemistry) | 🟡→🟢 | We do not invent chemistry: TEP-fouling, coagulation and DAF are published, verified unit processes. We translate them into cost and sequence |
| Wet lab / hardware | 🟢 avoided | v4 requires **no bench**. There is no physical claim to validate — which is the main reason a CS team can complete this |
| Regulatory | 🟢 for P0/P1; 🟡 for P2 | A model and a dashboard need no permit; controlling plant dosing/intake needs the plant's own engineering sign-off (`../regulatory/REGULATORY.md`) |
| Team | 🟢 | Pipeline, model, controller, dashboard, business case — all CS or documentation work |
| Time | 🟡 | Nine weeks to a frozen demo is tight but sufficient **if** scope stays at P0+P1 and simulation-first |

**Overall: CONDITIONALLY FEASIBLE.** The software is buildable on open data, with zero lab
cost. The whole thing is gated on one plant's records — the same gate as v3. What v4 adds is a
**fallback**: the product can be demonstrated on simulated + public data with honest labels, so
G1 failing degrades the pitch rather than killing the project.

---

## 3. Kill criteria

If **any** of these triggers, the thesis as stated is falsified and we say so:

| # | Criterion | Test | Fallback if triggered |
|---|---|---|---|
| K1 | No plant records and no written engagement path after 3 serious attempts | By Nov 15 | Pitch simulation-only; reframe the ask as "funded pilot access" rather than "we have results" |
| K2 | **Bloom months are indistinguishable from baseline months** in a real plant's CIP/chemical/production records | Retrospective protocol §4, on real data | The pain is not operative → stop selling avoided cost; report the null result |
| K3 | FCI cannot beat a naive baseline ("average bloom month cost") on held-out events | Backtest, ≥2 events | The model is decoration → do not ship it as proof; publish the failure |
| K4 | 5+ operator conversations reject the premise that a bloom season is a cost they own | GTM stage 2, 10 conversations | No buyer → no business, regardless of model quality |
| K5 | The lysis-avoiding sequence is shown to leave a *higher* TEP load than the oxidant route | Partner plant or published counter-evidence | The design rule flips → v4's Tier-2 sequencing must be rewritten, not defended |
| K6 | **The decision threshold does not move with the costs** — the layer is not responsive | Monotonicity test D1 on `C_fa`/`C_hit` (§4.3) | The decision layer is broken → do not ship it as an aid; fall back to the plain method selector |
| K7 | **The controller churns** — it flips act/wait repeatedly under a noisy probability series | Hysteresis test D2 (§4.3) | Add damping; if no setting stabilises it, narrow the alert to confirmed events only |
| K8 | **`R` cannot be estimated even with plant records** — false-alarm cost is invisible in the data | Extended retrospective §4b (`RETROSPECTIVE_PROTOCOL.md`) | Fall back to a conservative fixed threshold, explicitly labelled as uncalibrated |
| K9 | **Operators will not act on a probabilistic alert** (trust failure) | 5+ operator conversations (companion to K4) | Redesign the output as a deterministic rule, or drop the alert layer |

**K2 and K3 are the ones we can test soonest and cheapest.** Run them first. **K6 and K7 are the
cheapest decision-layer tests** — they run in simulation, before any plant data exists.

---

## 4. The forecast-aware adaptive controller — what must be true

The product is now framed precisely: a **forecast-aware adaptive pretreatment controller**. It has
two capabilities beyond a raw forecast, each with a falsifiable buildability condition and an
acceptance test.

### 4.1 The forecast alert (lead time + probability + confidence)

A raw forecast says "a bloom is coming." The alert must convert it into three things an operator
can act on:

| Must be true | Why | How we satisfy it with no wet lab |
|---|---|---|
| Every alert carries a **lead time** (hours to expected intake arrival) | The plant needs time to top up chemicals and prepare storage; a probability with no clock is unusable | Lead time from the forecast product's own horizon (24–72 h) plus a drift estimate; stated as a range, never a single number |
| Every alert carries a **probability** p (bloom reaches *this* intake within the lead time) | The decision layer needs a number to threshold, not a colour | p is a *calibrated* mapping of the incoming forecast/anomaly to site relevance; producing p is a modelling choice, shown as such |
| Every alert carries a **confidence / provenance** tag | The operator must know how much to trust it | Tag source and freshness (satellite / buoy / plant observation); refuse to alert on stale data (guardrail G-c) |
| The alert is **advisory** | No write path to control exists in v4 | Same guardrail set as the controller (G-f) |

**Honesty constraint — what is measured, and what is not.** We *do* hold a measured figure for
the onset model, on **California** water: 69.4% precision @ 55.8% recall, ROC-AUC 0.887, 6 of 8 major blooms at the never-miss tier
major blooms caught, on a 572-day unseen holdout (`../machine learning/bloom-onset-poc/POC_REPORT.md`);
DISPATCH (CUSUM) episode precision 73%; cross-site transfer 57.8% after recalibration, with
1–3 months of unlabeled intake data restoring full skill. We hold **no verified figure for
Gulf/Red-Sea water** — the satellite-only Gulf replication returned **NO-SKILL** (land-masked
AUC 0.545; a persistence baseline scores 0.614 and beats it) — and we never quote one. On a
customer's own water the alert's probability is therefore presented as a **modelled** quantity
whose calibration is a deliverable of the retrospective (`RETROSPECTIVE_PROTOCOL.md`), not a
claim. (Third-party marine-HAB figures we looked at remain unusable: E23 retracted; E13 is a
freshwater-lake study.)

### 4.2 The surrogate inputs (never a TEP sensor)

In-event evidence is built from **surrogates only**: chlorophyll-a (with the IDRA I–IV banding,
E37), turbidity, UV254, and fluorescence/EEM. **There is no online TEP sensor** — direct TEP
measurement is unreliable in seawater (salinity corrupts staining), and we say so in every artefact
(`../research/EVIDENCE_LEDGER.md` §2, forbidden-claims list). TEP enters the model only as a
*modelled* fouling load driven by these surrogates — never as a measured input.

### 4.3 The risk-and-cost decision layer (the expected-value rule)

This is the piece a raw forecast does not provide. Given the alert (p, lead time), decide **act now
or wait**, weighing the cost of a false alarm against the cost of being hit. Use this exact math:

> **p\* = C_fa / (C_fa + (C_hit − C_mit))**  ·  equivalently **p\* = 1 / (1 + R)** with
> **R = (C_hit − C_mit) / C_fa**.  **ACT when p > p\*.**

where `C_fa` = cost of acting and being wrong (wasted pre-dosing or unnecessary throttle);
`C_hit` = cost if the bloom hits while you waited (production loss + extra chemicals + CIP +
membrane amortisation); `C_mit` = residual cost if it hits but you had prepared.

**Worked default (ESTIMATED):** `C_hit − C_mit = 250,000 SAR`, `C_fa = 25,000 SAR` ⇒ **R = 10**,
**p\* ≈ 9%**. Because avoiding the hit saves far more than a false alarm costs, even a fairly
unlikely forecast justifies pre-dosing — the threshold is low *because the asymmetry is large*, not
because the forecast is trusted.

**Validity condition.** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal error in both costs
cancels — the threshold follows whether the ratio holds, not the absolute magnitudes. The 'act at
~10%' headline therefore holds **only while R ≥ 9**; at R = 2.5 the same rule says **WAIT** on a 10%
signal (p\* = 28.6%). Every figure here is **MODELLED** (ESTIMATED), never measured — no plant data
exists to calibrate `R` (§4.4). The layer is **advisory** (human-in-the-loop) and does not control
the fouling load.

**What must be true for this to be defensible:**

| Requirement | Test / condition |
|---|---|
| The costs are **stated, sourced and adjustable** by the operator | Every threshold traceable to its inputs; the operator can edit `C_fa`/`C_hit`/`C_mit` |
| The threshold **moves correctly with the inputs** | Monotonicity: raising `C_fa` raises `p\*`; raising `C_hit` lowers `p\*` — acceptance test **D1** |
| The rule **does not churn on noisy probability updates** | Hysteresis: state changes ≤ 1 per 12 h under a noisy synthetic p-series — acceptance test **D2** |
| Every modelled figure is **reproducible from stated inputs** | Same inputs ⇒ byte-identical decision — acceptance test **D3** (cf. controller P5 and replay R5) |
| The recommendation is **auditable** | Each decision logged with p, the costs used, the rule, and the outcome, so the threshold can be recalibrated after the event |

### 4.4 The calibrated-threshold dependency (the one thing software cannot supply)

`p\*` is only as good as `R`, and `R` comes from **one real plant's records**: the cost of its false
alarms versus the cost of its hits. Until that data exists, **R = 10 and p\* ≈ 9% are
literature-default and modelled (ESTIMATED)** — not calibrated. This is the same gate as G1/K1, and
it is measured by the extended retrospective (`RETROSPECTIVE_PROTOCOL.md` §4b).

---

## 5. What is already proven versus what we must build

**Already exists in the world (verified):**
- TEP is a primary RO biofoulant, and lysis releases more of it (Meng et al. 2020 *Water Research* 181:115930).
- Conventional pretreatment removes ~90% of chlorophyll/SDI but only ~30% of TEP at full scale
  (a 300,000 m³/d SWRO plant — Berman et al., *Desal. Water Treat.*, peer-reviewed).
- DAF is the standard algal-water pretreatment; Ghallilah (RAK, 68 Ml/d) was designed with DAF
  for red tides; DAF beats conventional gravity settling on algal-laden water (*Desal. Water
  Treat.* 245 (2022) 45).
- UF with in-line coagulation is a proven bloom-mode pretreatment (Evides Oosterschelde, three
  years of campaign data; the 2010 buffer-tank dosing was unstable at 1–4 mg Fe/L and the fix
  was moving coagulation in-line).
- Open HAB forecast products exist (CMEMS and national programmes). Forecasting is commodity.
- Data-driven bloom forecasting works but with limited skill in the literature — e.g. on a
  well-monitored **freshwater** lake (Lin, Pierson & Mesman 2023, *GMD* 16:35–53). **Our own
  measured onset model is separate and better documented for California** (§4.1); we hold **no
  verified figure for Gulf/Red-Sea water** and do not quote one.

**We must build (all software):**
1. The FCI model and its calibration (`../architecture/FCI_MODEL.md`).
2. The ingestion + replay engine (public bloom data + plant records).
3. The response controller and its guardrails (`../architecture/CONTROLLER_SPEC.md`).
4. The retrospective report generator (the P0 product).
5. The dashboard/demo that a judge or plant manager can watch on a real event.
6. The **forecast alert** — lead time + probability + provenance/confidence, on surrogates only, no
   TEP sensor (§4.1–4.2).
7. The **risk-and-cost decision layer** — the expected-value rule, its threshold, its hysteresis,
   and an auditable decision log (§4.3–4.4).

---

## 6. Cost to build

| Item | Cost |
|---|---|
| Cloud compute + storage | $50–200/month |
| Copernicus/CMEMS data | $0 |
| Dashboard/visualisation tooling | $0 (open source) |
| Developer time | 4 students, in kind |
| Travel (bootcamp/pitch) | already incurred by the team |
| **Total near-term** | **$150–600** |

Compare with v2's ~$1.8k bench rig and a $172k plant pilot: v4's feasibility relies on the fact
that **nothing physical has to be true**.

---

## 7. Residual unknowns that a judge will attack
1. *"Forecasters already exist."* → True — at the day level. We are not an event forecaster; we predict the site's risk and price the bloom and
   sequence the response. The forecast is an input we buy for free.
2. *"Do you have any plant validation?"* → "On our own water, yes: a **measured California onset
   model** (69.4% precision / AUC 0.887, 572-day unseen holdout, 6 of 8 majors at the never-miss tier; 7 of 8 with the ramp tier). On a plant's
   water, **not yet** — that is gate G1, and the satellite-only Gulf test proved satellites alone
   do not carry the signal (NO-SKILL). That is why we ask for an introduction, not a cheque."
3. *"Is it a real product or a school project?"* → A software-only product with a defined buyer,
   price and pilot path; the honest ceiling is about **$1M ARR** (10 plants ≈ SAR 1.8M, 20 plants
   ≈ SAR 3.6M — stated before anyone asks).
4. *"Why hasn't someone done this?"* → We have found no one selling it, which we grade D/X:
   unproven novelty. Possible explanations include "not worth it" — we treat that as a live risk,
   not a compliment.
5. *"A raw forecast already tells me a bloom is coming — what do you add?"* → A lead time, a
   probability, and a **rule** for acting on it: the expected-value threshold (§4.3). The forecast
   gives the operator a colour; we give them a number to threshold against their own costs, and we
   say honestly that the default threshold (p\* ≈ 9%) is modelled until a plant calibrates it.

---

## 8. Verdict

> **CONDITIONALLY FEASIBLE — with a cheaper failure mode than v3.**
> The build is trivial to fund and fully within a CS team's capability. The proof is not:
> it needs one plant's records (K1/K2/K3). Because the product can be demonstrated on
> simulated and public data with honest labels, failing the gate costs us credibility only
> if we hide it. **The next action is not more documentation — it is getting the data.**
