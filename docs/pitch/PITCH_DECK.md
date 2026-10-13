# BloomShield v4 — Pitch Deck Plan & Hostile Q&A
## Slide-by-slide, with the source of every number

**Date:** Oct 10, 2026 · **Status:** v4.1 (own content) · **Doc-set revision:** v4.8 (Oct 13, 2026) · **Format:** 3-minute pitch + live demo + Q&A
**Hard rule:** any slide number that is not in `../research/EVIDENCE_LEDGER.md` is deleted or
tagged **SIMULATED** before rehearsal.

---

## 1. Deck structure (the render is 17 slides / 3 minutes)

> **v4.8 note:** the deck rendered by `build_deck.py` (`BloomShield_Pitch.pptx`) is now **17
> slides**. Slide 15 adds the **fisher-intake channel** — the fisher angle on the detection
> layer: a fishing crew photographs discoloured water at sea and reports it to the plant
> (Telegram bot primary, WhatsApp Business, SMS/MMS fallback, offline capture queue uploaded on
> return, VHF relayed by a shore station); position and time are coarse **by design** (a privacy
> decision, stated as one); reports are stamped **UNVALIDATED** and pass a corroboration gate —
> a lone uncorroborated photo can only bias a cheap reversible action, never a throttle or
> shutdown; verification ladder T0 raw photo → T1 second independent vessel → T2 matched
> satellite/buoy observation → T3 plant-sample confirmation. **The honest split: fishers are
> validated at where and when, not at what** (Puerto Rico ciguatera-LEK study — 35-fold more
> toxin-producing dinoflagellate cells in the hotspots they named; Blake et al., *Marine Policy*
> 2022; Chile 2016) — but no study validates taxon ID from a fisher's field photograph, and
> citizen-science programmes report duckweed routinely mistaken for cyanobacteria. The channel
> is not novel: EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app,
> PICES-MAFF FishGIS (Indonesia) — all freshwater-cyanobacteria or red-tide public-health
> reporting with human expert verification, none feeds a desalination intake's pretreatment
> decision; the integration is a domain transfer, grade D. **Status: design proposal, NOT
> built; no fishers enrolled; no app published; no accuracy figure of ours.**

> **v4.7 note:** the deck rendered by `build_deck.py` (`BloomShield_Pitch.pptx`) was **16
> slides**. This index adds the **detection layer** — photo-based bloom identification — as
> row 11, in its argument position: after the product/menu slides and before validation. It is a
> **design proposal, not built**; we hold **no accuracy figure of our own**, the integration
> reasoning is grade **D**, and it does not replace the plant's toxin monitoring. Prior art is
> graded in `../research/IMAGE_DETECTION_PRIOR_ART.md`.

> **v4.1 reframe:** the deck is built around a **forecast-aware adaptive pretreatment controller**.
> The arc: *prediction is already a commodity in the Gulf* → *but a raw forecast gives an operator no
> way to decide* → *we add the decision layer that weighs false-alarm cost against shutdown cost and
> says act or wait* → *delivered through the industry's own no-lysis response menu*. Slides 5–10
> carry the new logic; slide 9 is the money slide.

| # | Slide | Content | Source / tag |
|---|---|---|---|
| 1 | **Title** | BloomShield — the forecast-aware adaptive pretreatment controller for SWRO intakes | — |
| 2 | **The shock** | **Shuqaiq, Red Sea, Saudi Arabia, Aug 2021:** bloom at the intake; **RO production suspended**; **~28%** of total daily production lost; pumping to Asir/Jazan cut **30%** | *Desal. Water Treat.* 252 (2022) (A) — E28 |
| 3 | **What it actually cost** | Not membranes: the recorded cause was **pretreatment clogging + unacceptable feedwater quality (high SDI)**; the loss was production, chemicals and pretreatment overload | *Desal. Water Treat.* 252 (2022) (A) — E28 |
| 4 | **It happens here too** | **2008–09 Arabian Gulf** *C. polykrikoides* (weeks–months of shutdowns, >650 t fish), attributed to TEP/pretreatment clogging | Richlen 2010 (A/B) — E5; Li et al. 2016 (A) — E4 |
| 5 | **Why it happens** | A bloom's damage is done by the organic matter (AOM/TEP) released when cells are **lysed** — not by intact cells, which pretreat easily. The industry's own guide says so: "broken cells will release AOM … the AOM is more important … than the intact cells" | IOC/UNESCO–IDA Guide No. 78 Ch. 9 §9.11 p. 307 (B, E30); Meng et al. 2020 (A); full-scale 300,000 m³/d study (A, E2) |
| 6 | **Day-level prediction is already a commodity** | **35 smart buoys** over ~3,500 km — **NCEC environmental monitoring, not plant-intake ops**; a satellite→drone→buoy→lab stack; and **SWCC, ACWA Power and TAQA run their own AI intake models 24–72 h ahead**. Concede it: **we do not forecast** | Arab News/NCEC (B); aiinarabia (C) |
| 7 | **But a raw forecast gives no way to decide** | "A bloom is coming" is not a decision, and we do **not** claim no one else helps decide: **SEAWATCH® (Fugro)** already sells desalination intake forecasts with pre-event DAF/dosing activation, and **Spectromarine** sells "predictive biofouling control" (vendor material, C) | SEAWATCH/Spectromarine (C); prior art: Luhede et al. 2025 (A) — surviving claim is a domain transfer (D), **not a moat** |
| 8 | **The product — a forecast-aware adaptive controller** | (1) a **forecast alert**: lead time + probability + confidence; (2) a **risk-and-cost decision layer**: act or wait; (3) a **no-lysis response menu**. Advisory; the plant's own levers, no hardware | this repo |
| 9 | **The decision rule (the money slide)** | Act when the hit is more likely than the false-alarm/hit ratio: **p\* = 1/(1+R)**, **R = (C_hit − C_mit)/C_fa**. Worked default: 250,000 / 25,000 SAR ⇒ **R = 10, p\* ≈ 9%** (holds while R ≥ 9) — avoiding the hit saves far more than a false alarm costs, so even a fairly unlikely forecast justifies pre-dosing | our model (**ESTIMATED**); `../feasibility/FEASIBILITY.md` §4.3 |
| 10 | **The menu is the industry's own five** | avoid (subsurface intake) · separate gently (coag + DAF) · separate conventionally (coag + GMF) · polish (coag + UF) · contain (throttle + suspend chlorination + DBNPA + CIP). The guide's no-lysis rule rules out oxidant; we add no device. *Suspending chlorination is paired with the plant's toxin barrier and monitoring — never a substitute for them (ledger #11)* | IOC/UNESCO–IDA Guide No. 78 Ch. 9 (B, E30–E35); `../research/RESPONSE_OPTIONS.md` |
| 11 | **Detection layer — photo-based bloom identification** | A fisher, boat crew or intake operator photographs discoloured water on a phone; an image classifier returns a **taxon call** (bloom vs none; among blooms a buoyant dinoflagellate, diatom or cyanobacteria) that feeds **species-aware response selection** and supplies labelled events to the risk layer. **Design proposal, NOT built; no accuracy figure of our own; integration reasoning grade D** — not a lab confirmation, and it does not replace the plant's toxin monitoring | `../research/IMAGE_DETECTION_PRIOR_ART.md` (prior art, graded) |
| 11b | **Fisher-intake channel (slide 15 in the render)** | A fishing crew photographs discoloured water **at sea** and reports it to the plant — **Telegram bot primary**, WhatsApp Business, SMS/MMS fallback, an offline capture queue uploaded on return, VHF relayed by a shore station. Position and time are coarse **by design** (a privacy decision, stated as one). The report is stamped **UNVALIDATED** and passes a corroboration gate — a lone uncorroborated photo can only bias a **cheap reversible action**, never a throttle or shutdown. Verification ladder: **T0** raw photo → **T1** second independent vessel → **T2** matched satellite/buoy observation → **T3** plant-sample confirmation. **The honest split — fishers are validated at where and when, not at what:** fishers' local ecological knowledge identified ciguatera hotspots with **35-fold more toxin-producing dinoflagellate cells** than the areas they called cold (Puerto Rico, 21 commercial fishers, with cell counts and fish toxicity testing); fishermen's LEK reconstructs historical red-tide severity (Blake et al., *Marine Policy* 2022); in the Chile 2016 crisis fishing communities recognised anomalies before official confirmation. But **no study validates taxon ID from a fisher's field photograph**, and existing citizen-science programmes warn that duckweed is routinely mistaken for cyanobacteria — the classifier makes the provisional call and the plant confirms. The channel is **not novel** — name the occupants: **EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app, PICES-MAFF FishGIS (Indonesia)** — all freshwater-cyanobacteria or red-tide public-health reporting, all relying on human expert verification, none feeding a desalination intake's pretreatment decision; the integration is a domain transfer, **grade D**. **Status: design proposal, NOT built; no fishers enrolled; no app published; no accuracy figure of ours** | Puerto Rico ciguatera LEK study (peer-reviewed); Blake et al. 2022; Chile 2016 crisis reporting; prior art graded in `../research/IMAGE_DETECTION_PRIOR_ART.md` |
| 12 | **How we prove it** | Pre-registered tests (T1–T8) on one plant's records; we beat the naive baseline or report the null; the decision threshold is calibrated from the plant's own false-alarm vs hit costs | `../feasibility/FEASIBILITY.md` §3; `../feasibility/RETROSPECTIVE_PROTOCOL.md` §4b |
| 13 | **Business** | P0 retrospective (SAR 60–120k) → P1 Copilot (SAR 15–35k/plant/month) → P2 control integration; share-of-savings alternative; honest niche ceiling | `../business/BUSINESS_MODEL.md` |
| 14 | **The ask** | One plant's records under NDA + a mentor introduction. That is the whole ask. | — |

**Backup slides:** FCI equations; controller state machine + species→method table; the decision rule's
sensitivity to `C_fa` and `C_hit`; evidence ledger excerpt; risk register top-5; "what we will not
claim" list.

---

## 2. Delivery notes
- Slide 3 is the differentiator: most teams will pitch blooms as membrane apocalypse. We pitch
  the *verified* plant-level loss on our own coast and the *documented* cause — pretreatment
  clogging, not membrane death. Precision reads as competence.
- **Slide 6 is the credibility slide.** Concede that Saudi already monitors and forecasts. Teams
  that claim to "predict blooms" in this market will be caught; teams that say "you already
  predict — we decide what to do about it" read as people who did the homework.
- **Slide 9 is the money slide.** The threshold is low (**p\* ≈ 9%**, and **only while R ≥ 9**)
  because the asymmetry is large: the avoided hit is ~10× a false alarm in the default. Say the
  ratio, not just the number — `p\* = 1/(1+R)` with `R = (C_hit − C_mit)/C_fa`. Because R is a
  **ratio**, an equal error in both costs cancels; what matters is whether the ratio holds. At
  **R = 2.5 the same rule says WAIT on a 10% signal (p\* = 28.6%)**. Label it ESTIMATED until a
  plant calibrates it.
- Say "prediction" as ours at the RISK/seasonal layer, never at the day-level event layer. We predict the site's risk; we consume any event forecast; then we **decide** (act or wait) and
  **select the method**, then price it.
- Never say "no TEP" or "TEP sensor". Say "TEP surrogates" and "we do not claim direct TEP
  measurement". The alert rides on chl-a/turbidity/UV254/fluorescence — never a TEP sensor.
- **Never propose a physical treatment device.** The method set is the plant's own levers
  (depth draw, coag + DAF, coag + GMF, UF, throttle). We sell a decision layer, not hardware.
- Demo must run offline from a replayed dataset — no live API dependency on stage.

---

## 3. The 60-second demo script
1. **The alert:** a bloom is **~8 h** from the intake; **P = 62%**; lead time and provenance shown.
2. **The decision:** the layer computes the threshold (**p\* ≈ 9%** at `R = 10`; valid only while
   R ≥ 9) and recommends **pre-dose now** — "the forecast is only 62%, but avoiding the hit is worth ~10× a false alarm."
3. **The slider:** drag **P down through the threshold** and watch the recommendation flip from
   **pre-dose** to **wait**. The decision is a rule, not a mood — and the flip point is shown.
4. **The menu:** the recommendation names the method from the industry's own five (depth bias →
   coag + DAF → UF in-line → throttle), oxidant flat, and offers no device.
5. **The report:** FCI as one number + range + provenance tag; what happened, what it cost, what
   was recommended, and what the plant's staff corrected in our assumptions.

---

## 4. Hostile Q&A — prepared answers (update only with verified sources)

| Question | Answer |
|---|---|
| *"Saudi already predicts blooms with buoys and AI — what's new?"* | "Correct, and we say so on the slide. SWCC, ACWA and TAQA run their own 24–72 h intake forecasts; the state's 35 smart buoys are NCEC environmental monitoring, not plant-intake ops. We predict this site's own risk from 28.8 years of measured record, and we take your event forecast — then answer the next question: **which of your levers do you pull for this species, and what does each cost?**" |
| *"Forecasting already exists — what's new?"* | "Forecasting exists and is free. We are downstream of it: the forecast says *a bloom is coming*; we say *it's a dinoflagellate, so skip the depth bias and go straight to capture — here's the price of each option, and here's whether it's worth acting now or waiting*." |
| *"A raw forecast already tells me a bloom is coming — what do you add?"* | "A lead time, a probability, and a **rule**: act when the hit is more likely than the false-alarm/hit ratio (`p\* = 1/(1+R)`). The forecast gives a colour; we give a number to threshold against your own costs — and we log it so it is auditable." |
| *"How accurate is your forecast?"* | "Our seasonal risk model is measured from 28.8 years at this intake and is reproducible; we hold **no day-level event-forecast skill figure** — so we never quote one. The alert carries a confidence tag and provenance; the decision is built to be robust to an imperfect p, because the asymmetry is large." |
| *"A ~9% threshold (while R ≥ 9) sounds reckless — you'll cry wolf."* | "The threshold is low because the stakes are lopsided, not because we trust the forecast: in the default, an avoided hit is ~10× a false alarm. It isn't fixed — `R` is calibrated from *your* records, and a false alarm is logged and bounded (`C_fa`), while the hit is not." |
| *"What if the bloom never arrives?"* | "Then it's a false alarm — bounded, logged, and cheap relative to the hit. That asymmetry is exactly why the rule says pre-dose at a modest probability, and the logged false-alarm rate is what recalibrates the threshold." |
| *"What if the species is one method doesn't suit?"* | "Then the selector doesn't pick it. That is the entire product: a diatom bloom and a buoyant dinoflagellate bloom do not take the same sequence, so a fixed train wastes money." |
| *"Has any plant used this?"* | "No. We have no plant validation yet; that is why our ask is a dataset and an introduction, not money. The measurement protocol is pre-registered so the result can't be cherry-picked." |
| *"Membranes are the real cost, not uptime."* | "The plant-level record says otherwise. At Shuqaiq 2021 the RO system was suspended and ~28% of daily production was lost, and the recorded cause was pretreatment clogging and feedwater quality — not membrane failure. The 2008–09 Gulf shutdowns were attributed the same way. It is a production event, not a membrane event." |
| *"Can four students build this?"* | "It's ingestion, an arithmetic cost model, a species→method selector with tests, and a dashboard we've already built. No lab, no hardware, ~$150–600 of compute. The hard part isn't the build; it's the data." |
| *"What's your IP?"* | "Software and a metric: the FCI model plus species-aware response selection. We deliberately avoid patented physics — we don't touch patented treatment methods at all, which is why we propose no device." |
| *"Why is your market so small?"* | "Because we're telling the truth: a handful of Gulf plants at SAR 15–35k per month per plant. It's a fundable niche, not a unicorn, and we'd rather be believed." |
| *"What if the plant's records show no bloom cost?"* | "Then we report the null result and stop selling avoided cost. That test is written into our kill criteria as K2, and we can run it in weeks." |
| *"Aren't you just adding another dashboard?"* | "A dashboard trends data. Ours converts a bloom into a cost with an error band and a **ranked list of methods for the species in the water**, and it logs the decision so it can be audited after an event." |

---

## 5. Never say (rehearsal checklist)
1. No forecast-accuracy percentages.
2. No "zero TEP" / "removes all TEP" / "TEP sensor".
3. No membrane-replacement claim as a certainty.
4. No physical treatment device claims of any kind — the product is a decision layer over the
   plant's own levers, and we add nothing to the treatment path. (Sensing hardware is a separate
   offering — P3 — for plants with no monitoring coverage.)
5. No savings figure from a plant that hasn't given us data.
6. No market size without a graded source.
7. No implied endorsement by SWCC, SWA, or any university.
8. No number that isn't in the evidence ledger.
9. **No claim that we forecast, or that prediction is the gap** — Saudi already does it (E25–E27).
10. Never present the default threshold (`R = 10`, `p\* ≈ 9%` — valid only while R ≥ 9) as
    measured — it is **ESTIMATED** until a plant's records calibrate it ("literature-default and modelled").
11. Never describe the alert as a TEP measurement — it rides on surrogates (chl-a, turbidity, UV254,
    fluorescence); there is no online TEP sensor.
