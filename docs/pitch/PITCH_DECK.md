# BloomShield v4 — Pitch Deck Plan & Hostile Q&A
## Slide-by-slide, with the source of every number

**Date:** Oct 10, 2026 · **Status:** v4 · **Format:** 3-minute pitch + live demo + Q&A
**Hard rule:** any slide number that is not in `../research/EVIDENCE_LEDGER.md` is deleted or
tagged **SIMULATED** before rehearsal.

---

## 1. Deck structure (12 slides / 3 minutes)

> **v4.1 correction:** slide 6 ("The gap") was wrong — it implied prediction was missing.
> Saudi Arabia already predicts. Slides 5–8 are rewritten around the real gap: **method
> selection by species**.

| # | Slide | Content | Source / tag |
|---|---|---|---|
| 1 | **Title** | BloomShield — the bloom-cost control layer for SWRO intakes | — |
| 2 | **The shock** | Sept 2026: 100 × 7 km bloom; **5 of 6** Israeli coastal plants down; six supply >60% of national drinking water | CNN/BBC, Sep 2026 (B) |
| 3 | **What it actually cost** | Not membranes: the ~$15M membrane stockpile went unused — "no such deterioration observed"; the loss was production, chemicals, pretreatment overload; the emergency answer was an unpublished copper algicide spray | Calcalist Oct 2026 (B) |
| 4 | **It happens here too** | 2008–09 Gulf *C. polykrikoides* (weeks–months of shutdowns, >650 t fish); **Shuqaiq Aug 2021 — RO suspended, ~28% of daily production lost** | Richlen 2010 (A/B); *DWT* 252 (2022) (A) |
| 5 | **Why it happens** | TEP — not the cells — is a primary RO biofoulant; the plant's own pretreatment removes ~90% of chlorophyll/SDI but only **~30% of TEP** | Meng et al. 2020 (A); Adom full-scale study (A) |
| 6 | **What they already have** | **35 smart buoys** over 3,400 km; satellite→drone→buoy→lab stack; **SWCC, ACWA Power and TAQA already run AI forecasts 24–72 h ahead**. Prediction is solved. Say so. | Arab News/NCEC (B); aiinarabia (C) |
| 7 | **The real gap** | Everybody forecasts (E27) or runs one fixed train (E9–E11). **Nobody was found picking the method by species.** A *Cochlodinium* bloom and a diatom bloom are not the same problem at the same chlorophyll | our search, no competitor found (D/X — state it) |
| 8 | **The product** | FCI number → **species-aware method selection** (depth → coag+DAF → UF in-line → **ultrasonic on the buoy line** → throttle) → auditable log. Oxidant flagged against | this repo |
| 9 | **Cost *and* risk** | Two axes: (1) match method to taxon so you stop paying for the wrong lever; (2) **prefer non-lytic methods** — low-power ultrasonic and depth bias don't rupture cells, so they don't dump TEP precursors into your feed. Oxidants do. "Don't pop the algae." | E34; LG Sonic/AWWA (A/B); E10, E12, E30 |
| 9b | **The buoy retrofit** | Saudi already runs **35 moored, powered, telemetered buoys**. Mounting a low-power transducer is a **retrofit, not new infrastructure** — and a moored buoy is a *fixed point*, so it is not the "flowing intake" that rules ultrasound out. Open-coast efficacy is **unproven → pilot** | E25/E35/E36 (our reasoning — label it) |
| 10 | **How we prove it** | Pre-registered tests on one plant's records; we beat the naive baseline or we report the null. Kill criteria written down | `../feasibility/FEASIBILITY.md` §3 |
| 11 | **Business** | P0 retrospective (SAR 60–120k) → P1 Copilot (SAR 15–35k/plant/month) → P2 control integration; share-of-savings alternative; honest niche ceiling | `../business/BUSINESS_MODEL.md` |
| 12 | **The ask** | One plant's records under NDA + mentor introduction. That is the whole ask. | — |

**Backup slides:** FCI equations; controller state machine + method-selection table; evidence
ledger excerpt; risk register top-5; "what we will not claim" list.

---

## 2. Delivery notes
- Slide 3 is the differentiator: most teams will pitch blooms as membrane apocalypse. We pitch
  the *verified* loss and the *unpublished* emergency response. Precision reads as competence.
- **Slide 6 is the credibility slide.** Concede that Saudi already monitors and forecasts. Teams
  that claim to "predict blooms" in this market will be caught; teams that say "you already
  predict — we choose the response" read as people who did the homework.
- Never say "prediction" as *our* feature. We consume forecasts; we **select the method** and
  price it.
- Never say "no TEP" or "TEP sensor". Say "TEP surrogates" and "we do not claim direct TEP
  measurement".
- On ultrasonic: say **"species-selected ultrasonic program in an enclosed pre-intake basin."**
  Never "ultrasound kills algae"; never imply it works in flowing open-sea intake.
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
| *"Saudi already predicts blooms with buoys and AI — what's new?"* | "Correct, and we say so on the slide. SWCC, ACWA and TAQA run 24–72 h forecasts; there are 35 smart buoys on the coast. We don't forecast. We take your forecast and answer the next question: **which of your levers do you pull for this species, and what does each cost?**" |
| *"Forecasting already exists — what's new?"* | "Forecasting exists and is free. We are downstream of it: the forecast says *a bloom is coming*; we say *it's a dinoflagellate, so skip the depth bias and go straight to capture — here's the price of each option*." |
| *"Isn't ultrasonic a dead end? You said so yourself."* | "Acoustophoresis — acoustic trapping in flowing water — is a dead end, and we still say that. Ultrasonic algae control is a different mechanism: it disrupts buoyancy regulation, not flow. And we put it on a **moored buoy**, which is a fixed point, not a flowing intake." |
| *"Where would the transducers even go?"* | "On the buoys you already have. Saudi runs 35 moored, powered, telemetered monitoring buoys — that's the platform, the power and the comms already paid for. It's a retrofit, not a new build, and the buoys already sit between the open bloom and the coast." |
| *"Does ultrasound kill the algae?"* | "No — and that's the point. **Low power disrupts buoyancy, it doesn't rupture the cell.** Killing cells is what releases the organic matter that fouls your membrane. High-power ultrasound *would* lyse them, which is why we specify low power and test for it. We're trying not to pop the algae." |
| *"What if the species is one ultrasonic doesn't work on?"* | "Then the selector doesn't pick it. That is the entire product: efficacy is species- and program-specific, so a fixed train wastes money. A diatom has no gas vesicles to disrupt — running ultrasound on it is just energy burned." |
| *"Has any plant used this?"* | "No. We have no plant validation yet; that is why our ask is a dataset and an introduction, not money. The measurement protocol is pre-registered so the result can't be cherry-picked." |
| *"Membranes are the real cost, not uptime."* | "Publicly, the opposite is better documented. In Sept 2026 Israel bought ~$15M of membranes that turned out not to be needed. Shuqaiq 2021 is the closest Saudi case: RO suspended, ~28% of daily production lost — a production event, not a membrane event." |
| *"Can four students build this?"* | "It's ingestion, an arithmetic cost model, a species→method selector with tests, and a dashboard we've already built. No lab, no hardware, ~$150–600 of compute. The hard part isn't the build; it's the data." |
| *"What's your IP?"* | "Software and a metric: the FCI model plus species-aware response selection. We deliberately avoid patented physics — modified clay and acoustic trapping are patented and we don't touch them." |
| *"Why is your market so small?"* | "Because we're telling the truth: a handful of Gulf plants at SAR 15–35k per month per plant. It's a fundable niche, not a unicorn, and we'd rather be believed." |
| *"What if the plant's records show no bloom cost?"* | "Then we report the null result and stop selling avoided cost. That test is written into our kill criteria as K2, and we can run it in weeks." |
| *"Aren't you just adding another dashboard?"* | "A dashboard trends data. Ours converts a bloom into a cost with an error band and a **ranked list of methods for the species in the water**, and it logs the decision so it can be audited after an event." |

---

## 5. Never say (rehearsal checklist)
1. No forecast-accuracy percentages.
2. No "zero TEP" / "removes all TEP" / "TEP sensor".
3. No membrane-replacement claim as a certainty.
4. No plant-scale acoustic claim **in flowing water** — acoustophoresis is dead. Ultrasonic is
   allowed **only** as a species-selected program in an **enclosed pre-intake basin**.
5. No savings figure from a plant that hasn't given us data.
6. No market size without a graded source.
7. No implied endorsement by SWCC, SWA, or any university.
8. No number that isn't in the evidence ledger.
9. **No claim that we forecast, or that prediction is the gap** — Saudi already does it (E25–E27).
