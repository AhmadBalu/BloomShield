# BloomShield v4 — Feasibility Study
## Can four CS students build and prove a bloom-response control layer?

**Date:** Oct 10, 2026 · **Status:** v4 · **Author:** Ahmd + Hermes
**Purpose:** answer honestly, with kill criteria, whether this is buildable — and what
would prove us wrong.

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
| Modelling — forecasting | ✅ but not the product | Data-driven bloom forecasting is feasible and already commercial (see §4). We consume forecasts; we do not sell them |
| Control logic | 🟡 | State machine, setpoints, hysteresis and guardrails are pure CS and testable in simulation. Whether a plant *lets* us write to its setpoints is a commercial question, not a technical one |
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

**K2 and K3 are the ones we can test soonest and cheapest.** Run them first.

---

## 4. What is already proven versus what we must build

**Already exists in the world (verified):**
- TEP is a primary RO biofoulant, and lysis releases more of it (Meng et al. 2020 *Water Research* 181:115930).
- Conventional pretreatment removes ~90% of chlorophyll/SDI but only ~30% of TEP at full scale
  (Adom plant, 300,000 m³/d).
- DAF is the standard algal-water pretreatment; Ghallilah (RAK, 68 Ml/d) was designed with DAF
  for red tides; DAF beats conventional gravity settling on algal-laden water (*Desal. Water
  Treat.* 245 (2022) 45).
- UF with in-line coagulation is a proven bloom-mode pretreatment (Evides Oosterschelde, three
  years of campaign data; the 2010 buffer-tank dosing was unstable at 1–4 mg Fe/L and the fix
  was moving coagulation in-line).
- Open HAB forecast products exist (CMEMS and national programmes). Forecasting is commodity.
- Data-driven bloom forecasting works but with limited skill — demonstrated on a well-monitored
  **freshwater** lake (Lin, Pierson & Mesman 2023, *GMD* 16:35–53). We have **no verified
  marine-HAB skill figure**; do not quote one.

**We must build (all software):**
1. The FCI model and its calibration (`../architecture/FCI_MODEL.md`).
2. The ingestion + replay engine (public bloom data + plant records).
3. The response controller and its guardrails (`../architecture/CONTROLLER_SPEC.md`).
4. The retrospective report generator (the P0 product).
5. The dashboard/demo that a judge or plant manager can watch on a real event.

---

## 5. Cost to build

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

## 6. Residual unknowns that a judge will attack
1. *"Forecasters already exist."* → True. We are not a forecaster; we price the bloom and
   sequence the response. The forecast is an input we buy for free.
2. *"Do you have any plant validation?"* → Not yet; that is gate G1, and it is why we ask for
   an introduction, not for a cheque.
3. *"Is it a real product or a school project?"* → A software-only product with a defined buyer,
   price and pilot path; the honest ceiling is single-digit-$M ARR.
4. *"Why hasn't someone done this?"* → We have found no one selling it, which we grade D/X:
   unproven novelty. Possible explanations include "not worth it" — we treat that as a live risk,
   not a compliment.

---

## 7. Verdict

> **CONDITIONALLY FEASIBLE — with a cheaper failure mode than v3.**
> The build is trivial to fund and fully within a CS team's capability. The proof is not:
> it needs one plant's records (K1/K2/K3). Because the product can be demonstrated on
> simulated and public data with honest labels, failing the gate costs us credibility only
> if we hide it. **The next action is not more documentation — it is getting the data.**
