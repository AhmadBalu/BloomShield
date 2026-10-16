# BloomShield v5 — Go-To-Market
## How a 4-person student team gets one plant to say yes

**Date:** Oct 10, 2026 · **Status:** v5 (Oct 16, 2026)

---

## 1. The GTM problem, stated honestly

**What we are selling:** BloomShield is a **forecast-aware adaptive pretreatment controller** —
it consumes the forecast the plant already gets and decides **which** response, **when**, and at
**what confidence**. We are a prediction-and-decision layer: we predict the site's seasonal bloom risk and consume the event forecast the Gulf already produces 24–72 h ahead
(E25–E27), so we sell the decision *downstream* of that forecast, not the forecast itself.

**What backs it (measured, and its boundary):** the onset model is measured at **69.4% precision
@ 55.8% recall, ROC-AUC 0.887**, 6 of 8 major blooms caught at the never-miss tier (7 of 8 with the ramp tier), on a 572-day unseen holdout
(`../machine learning/bloom-onset-poc/POC_REPORT.md`); DISPATCH (CUSUM) episode precision 73%.
It is **not** validated on Saudi water yet — the satellite-only Gulf replication returned
**NO-SKILL** — so the honest test is a station's own **12–24 months** of records.

We are four CS students. We have no product reference, no installed base, no sales team, and
no right to ask for raw operational data. Every realistic path starts with **a human
introduction** and a **cheap, checkable first deliverable**.

---

## 2. The funnel

```
   40 named targets            →  12 conversations        →  3 data conversations
   (plants + corporates)           (30-min, pain-focused)     (NDA + records)
                                                                      │
   1 free P0 audit  ←  1 pilot LOI  ←  1 retrospective draft  ←───────┘
   (Bloom-Cost Retrospective)                    (from public data, on us)
```

| Stage | Ask | Deliverable we bring | Success test |
|---|---|---|---|
| 1. Intro | 15 minutes | One-pager + the Shuqaiq / 2008–09 timeline (verified sources only) | They name their own bloom pain |
| 2. Discovery | 30 minutes, cost questions only | Nothing — listen | We learn their real currency: uptime, chemicals, or compliance |
| 3. Data talk | NDA + aggregated, 12–24 months | Data request sheet (`../feasibility/RETROSPECTIVE_PROTOCOL.md` §2) | Records land |
| 4. Retrospective | Signed off internally | Bloom-cost report with assumptions on page 1 | They dispute a coefficient, not the premise |
| 5. Pilot | LOI → paid P1 | Forecast-aware decision layer on one plant | Verified avoided cost |

**Rule:** never pitch the product before stage 2. Operators are asked about benefit claims
constantly; the way in is asking what a bloom *cost them last time* and writing down their words.

---

## 3. Target list structure (to be filled with names + status in one sheet)

| Segment | Examples | Why they are on the list |
|---|---|---|
| KSA national | SWCC-operated plants; SWCC R&D/innovation arm; MEDRC-type centres | Owner of the biggest capacity; Vision 2030 mandate |
| KSA private/PPP | ACWA Power, Marafiq, Jubail/Shuaibah SPVs | Commercial decision speed, OPEX accountability |
| Regional IOCs | Veolia Arabia, Doosan Enerbility, Metito, Fisia Italimpianti (built Ghallilah with DAF) | Build/operate contracts; already treated blooms as a design case |
| Proof-rich neighbours | UAE plants (2008–09 veterans, Ghallilah/RAK) | Veterans of the best-documented regional bloom event, with proven DAF-for-red-tide design |
| Channel | Pretreatment EPCs, coagulant suppliers, membrane distributors | Distribution without a sales team |

**Rabigh / Riyadh bootcamp contacts are the highest-value assets of the next two weeks** —
collect names and roles, not brochures.

---

## 4. Pricing presentation (how to say it out loud)

- **Show the decision, not the forecast:** the demo alert reads *"bloom expected to reach the
  intake in ~8 hours, P = 62%"*. The point to land is the next line: with our default
  cost asymmetry (hit costs ten times a false alarm), a probability as low as **~10% already
  justifies pre-dosing** — a call a raw forecast never makes. *SIMULATED until a plant gives
  records (M1/G1); say so.*
- **Anchor on their number, not ours:** "You lost X hours of production; our P0 tells you what
  that cost and what the next one will." Then price against a sliver of that, not against
  software benchmarks.
- **Never lead with the subscription.** Lead with the retrospective. The subscription is the
  consequence of them believing the number.
- **Offer the success fee (P4) whenever procurement says "no budget."** It converts a budget
  objection into a measurement problem — which is our strength. The ladder above the free audit
  is **Monitor subscription (P1) → success fee per validated catch (P4) → fleet licence**;
  sensing (P3) is only ever the customer's own optional capital decision.
- Say the ceiling out loud to judges; say nothing about ceiling to plant managers (they do not
  care how big our business can get — only what the plant saves this season).

---

## 5. Collateral required before Dec 14

| Asset | Owner | Done means |
|---|---|---|
| One-pager (AR + EN) | Faisal | Verified sources only; no unhedged claim |
| Shuqaiq / 2008–09 timeline slide with citations | Ahmd | Every fact traceable |
| Data request sheet + NDA template outline | Mohammed | Legal-reviewed by university mentor if possible |
| Retrospective report template | Ahmad Hakeem | Assumptions on page 1, numbers on page 2 |
| 90-second backup demo video | Team | Tested twice on the actual venue laptop |
| Pilot LOI template (2 pages) | Faisal | Intent, scope, no revenue commitment |

---

## 6. Channel partnerships (medium term)

A pretreatment EPC or coagulant vendor has the relationship we lack. Two viable models:
1. **Attach:** our Copilot as the decision layer on kit they already sell → we get distribution,
   they get a differentiator.
2. **Co-sell with a chemical supplier:** reduced chemical spend is their volume fear — so the
   honest partner is a company selling *reliability*, not volume, or one with a per-m³ service
   contract. Do not partner with a vendor whose revenue rises with over-dosing.

---

## 7. What would make us walk away from the GTM assumption

If, after 10 discovery conversations, **no operator can name a cost they attribute to a bloom
season**, then the pain is not owned by operations — it is either invisible or already
internalised in design margins. That would falsify the product thesis, not just the pitch, and
we must report it as such (`../feasibility/FEASIBILITY.md` kill criterion 3).
