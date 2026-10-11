# BloomShield v4 — Pitch Deck Plan & Hostile Q&A
## Slide-by-slide, with the source of every number

**Date:** Oct 10, 2026 · **Status:** v4 · **Format:** 3-minute pitch + live demo + Q&A
**Hard rule:** any slide number that is not in `../research/EVIDENCE_LEDGER.md` is deleted or
tagged **SIMULATED** before rehearsal.

---

## 1. Deck structure (12 slides / 3 minutes)

| # | Slide | Content | Source / tag |
|---|---|---|---|
| 1 | **Title** | BloomShield — the bloom-cost control layer for SWRO intakes | — |
| 2 | **The shock** | Sept 2026: 100 × 7 km bloom; **5 of 6** Israeli coastal plants down; six supply >60% of national drinking water | CNN/BBC, Sep 2026 (B) |
| 3 | **What it actually cost** | Not membranes: the ~$15M membrane stockpile went unused — "no such deterioration observed"; the loss was production, chemicals, pretreatment overload; the emergency answer was an unpublished copper algicide spray | Calcalist Oct 2026 (B) |
| 4 | **The regional precedent** | 2008–09 Gulf *C. polykrikoides*: weeks–months of desalination shutdowns; >650 t fish deaths; authors called for technology to prevent plant closures | Richlen et al. 2010 (A/B) |
| 5 | **Why it happens** | TEP — not the cells — is a primary RO biofoulant; the plant's own pretreatment removes ~90% of chlorophyll/SDI but only **~30% of TEP** | Meng et al. 2020 (A); Adom full-scale study (A) |
| 6 | **The gap** | Forecasts exist and are free. Nobody sells *what this bloom will cost you and what to do first* | CMEMS/IEO/ASIMUTH (B); no competitor found (X — state it) |
| 7 | **The product** | Three parts: FCI number → response sequence (depth → gentle coag + DAF → UF in-line) → auditable evidence log | this repo |
| 8 | **The design rule** | No oxidant: lysing cells adds the foulant. DAF is the standard for algal water (Ghallilah, RAK, built for red tides); UF in-line coagulation is the proven bloom-mode fix (Evides) | (A/B) |
| 9 | **The demo** | Live: a historical event replayed → FCI with error band → recommended sequence → post-event report. Numbers tagged SIMULATED where defaults are used | tag on slide |
| 10 | **How we prove it** | Pre-registered tests on one plant's records; we beat the naive baseline or we report the null. Kill criteria are written down | `../feasibility/FEASIBILITY.md` §3 |
| 11 | **Business** | P0 retrospective (SAR 60–120k) → P1 Copilot (SAR 15–35k/plant/month) → P2 control integration; share-of-savings alternative; honest niche ceiling | `../business/BUSINESS_MODEL.md` |
| 12 | **The ask** | One plant's records under NDA + mentor introduction. That is the whole ask. | — |

**Backup slides:** FCI equations; controller state machine; evidence ledger excerpt; risk register
top-5; "what we will not claim" list.

---

## 2. Delivery notes
- Slide 3 is the differentiator: most teams will pitch blooms as membrane apocalypse. We pitch
  the *verified* loss and the *unpublished* emergency response. Precision reads as competence.
- Never say "prediction". We consume forecasts; we price blooms and sequence responses.
- Never say "no TEP" or "TEP sensor". Say "TEP surrogates" and "we do not claim direct TEP
  measurement".
- Demo must run offline from a replayed dataset — no live API dependency on stage.

---

## 3. The 60-second demo script
1. Show the event timeline: bloom detected offshore → plant observation dates → what the record says.
2. Show the FCI: one number, a range, a provenance tag, the three dominant uncertain terms.
3. Show the recommendation with its rationale: depth bias (if stratified) → gentle coagulation +
   DAF → UF in-line backup, oxidant flat.
4. Show the post-event report: what happened, what it cost, what was recommended, and what
   the plant's staff corrected in our assumptions.

---

## 4. Hostile Q&A — prepared answers (update only with verified sources)

| Question | Answer |
|---|---|
| *"Forecasting already exists — what's new?"* | "Correct, and it is free. We don't forecast. We price the bloom against this plant's cost structure and sequence the response — the forecast is a free input." |
| *"Has any plant used this?"* | "No. We have no plant validation yet; that is why our ask is a dataset and an introduction, not money. The measurement protocol is pre-registered so the result can't be cherry-picked." |
| *"Membranes are the real cost, not uptime."* | "Publicly, the opposite is better documented. In Sept 2026 Israel bought ~$15M of membranes that turned out not to be needed — the demonstrated loss was production and pretreatment overload. Where membrane damage does occur (2008–09), it's a severe case, and we model it as a second-order, explicitly uncertain term." |
| *"Can four students build this?"* | "It's ingestion, an arithmetic cost model, a deterministic state machine with tests, and a dashboard we've already built. No lab, no hardware, ~$150–600 of compute. The hard part isn't the build; it's the data." |
| *"What's your IP?"* | "Software and a metric: the FCI model plus response sequencing. We deliberately avoid patented physics — modified clay and ultrasonic algae control are patented and we don't touch them." |
| *"Why is your market so small?"* | "Because we're telling the truth: a handful of Gulf plants at SAR 15–35k per month per plant. It's a fundable niche, not a unicorn, and we'd rather be believed." |
| *"What if the plant's records show no bloom cost?"* | "Then we report the null result and stop selling avoided cost. That test is written into our kill criteria as K2, and we can run it in weeks." |
| *"Aren't you just adding another dashboard?"* | "A dashboard trends data. Ours converts a bloom into a cost with an error band and a sequence of actions, and it logs the decision so it can be audited after an event." |

---

## 5. Never say (rehearsal checklist)
1. No forecast-accuracy percentages.
2. No "zero TEP" / "removes all TEP" / "TEP sensor".
3. No membrane-replacement claim as a certainty.
4. No plant-scale physical treatment claims (ultrasound, bubble curtains, light).
5. No savings figure from a plant that hasn't given us data.
6. No market size without a graded source.
7. No implied endorsement by SWCC, SWA, or any university.
8. No number that isn't in the evidence ledger.
