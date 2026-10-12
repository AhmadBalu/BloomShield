# Prompt: generate the BloomShield pitch deck with an AI

Copy everything below the line into Gamma / Copilot / ChatGPT / any deck generator.

---

You are generating a **13-slide investor/competition pitch deck** for a project called
**BloomShield**. Output a complete deck, one slide at a time, with a headline and 3–6 short
bullets per slide. Write it as slides — not as an essay.

## What BloomShield is (get this exactly right)

BloomShield is a **forecast-aware adaptive pretreatment controller** — a **software decision
layer** for seawater reverse-osmosis (SWRO) desalination plants. It sits **on top of** bloom
forecasting the plant already has, and answers the two questions the forecast does not:

1. **Act or wait?** — a **risk-and-cost decision layer** that weighs the cost of a false alarm
   against the cost of being hit, and thresholds the forecast probability against them.
2. **Which method, for which species?** — a **no-lysis response menu** drawn from the industry's
   own standard practice, priced for the taxon that is actually blooming.

- It is **not** a forecasting product. Forecasting already exists and is free in this market.
- It is **not** a treatment hardware product. The plant already owns the hardware.
- It is **software only** — no devices, no chemicals, no sensors of its own.

**The core idea:** a raw forecast says *a bloom is coming* — that is not a decision. Every operator
today either forecasts, or runs one fixed treatment train regardless of what is blooming. Nobody
was found choosing **whether to act now or wait**, and **which treatment for which species**, from a
probabilistic forecast. That choice is the product. And because a bloom's damage is done by the
organic matter released when cells are **lysed** — the industry's own guide states this in its own
words — the response menu avoids lysis ("don't pop the algae").

## Audience

Desalination plant managers, an operator's innovation team, and competition judges at a
university water-technology hackathon in Saudi Arabia. They are technically literate and
**hostile to hype**. Precision reads as competence; exaggeration reads as inexperience.

## The 13 slides

1. **Title** — BloomShield. Subtitle: *The forecast-aware adaptive pretreatment controller for SWRO
   intakes. Forecasts say a bloom is coming. We decide whether to act, and which response, for this
   species.*

2. **The shock** — In September 2026 a microalgae carpet 100 km × 7 km reached the Israeli
   coast. Five of six coastal desalination plants were taken offline; those six supply more than
   60% of the country's drinking water. Weeks later, three were still at reduced capacity.

3. **What it actually cost** — The state bought ~$15M of replacement membranes as insurance.
   The feared membrane damage never materialised — "no such deterioration observed". The real
   loss was uptime, chemicals and pretreatment overload. The emergency answer was an aerial
   copper algicide spray whose results were never published.

4. **It happens here too** — 2008–09 Gulf: *Cochlodinium polykrikoides*, weeks to months of
   shutdowns, >650 t of fish deaths. Shuqaiq, Red Sea, Aug 2021: RO production suspended,
   ~28% of total daily production lost, pumping to Asir and Jazan cut 30%. Cause was
   pretreatment clogging and unacceptable feedwater quality — not dead membranes.

5. **Why it happens: it is not the cells** — A bloom's damage is done by the organic matter
   (AOM/TEP) released when cells are **lysed**, not by intact cells, which pretreat easily. The
   industry's own guide says so: "chlorination will destroy HAB cells, [and] broken cells will
   release AOM … the AOM is more important in terms of negative impacts than the intact cells."
   At the Adom plant (Ashkelon, 300,000 m³/day) conventional pretreatment removed ~90% of
   chlorophyll and SDI — but only ~30% of TEP. So "kill the bloom" can make things worse.

6. **What Saudi Arabia already has** — 35 smart monitoring buoys across ~3,400 km of Red Sea and
   Arabian Gulf coastline. A full stack: satellite detection → drone verification → smart buoys →
   mobile labs. SWCC, ACWA Power and TAQA already run AI intake models forecasting blooms 24–72 h
   ahead. **Conclusion: prediction is solved. We do not pitch it, and we do not forecast.**

7. **The gap: a raw forecast gives no way to decide** — "A bloom is coming" is not a decision.
   Every incumbent either forecasts, or runs one fixed treatment train regardless of what is
   blooming. The methods are not interchangeable: DAF captures buoyant cells and particulate TEP
   but misses the dissolved fraction; depth-selective draw is void in well-mixed water; UF catches
   the dissolved residual only with in-line coagulation. Nobody was found choosing **act-versus-wait**
   or **method-by-species** from a probabilistic forecast.

8. **The product — a forecast-aware adaptive controller** — (1) A **forecast alert**: a bloom is
   *N* hours away, with a **probability** and a **confidence/provenance** tag. (2) A **risk-and-cost
   decision layer**: **act or wait**. (3) A **no-lysis response menu** priced for the species. It
   returns an **FCI** (Fouling-Cost Impact, in riyals, with an error band) and logs an auditable
   decision. The method set is the plant's own levers; **we add no hardware**; oxidant is always
   flagged against.

9. **The decision rule** — Decide by expected value, not by instinct: **ACT when `p > p\*`**, where
   **`p\* = 1/(1+R)`** and **`R = (C_hit − C_mit) / C_fa`**. Show the worked example boldly: with an
   avoided-hit cost of 250,000 SAR and a false-alarm cost of 25,000 SAR, **R = 10** and the threshold
   is **p\* ≈ 9%** — because avoiding the hit saves far more than a false alarm costs, even a fairly
   unlikely forecast justifies pre-dosing. Mark it **ESTIMATED** (modelled default; calibrated from a
   plant's own records).

10. **The menu is the industry's own five** — The practitioners' reference defines five responses:
    **① avoid** (subsurface intake) · **② separate gently** (coagulation + DAF) · **③ separate
    conventionally** (coagulation + granular media filtration — the most widely installed SWRO
    pretreatment in the world) · **④ polish** (coagulation + UF) · **⑤ contain** (throttle/pause +
    suspend chlorination + DBNPA + CIP). The guide's own rule — broken cells release AOM, and the AOM
    matters more than the intact cells — is why the menu avoids lysis. No device; oxidant flagged
    against.

11. **How we prove it — or kill it** — Pre-registered tests (T1–T8) on one plant's own records. We
    beat the naive baseline, or we report the null. Kill criteria are written down *before* we see any
    data (K2: if the records show no bloom cost, we report the null and stop selling avoided cost).
    The decision threshold is calibrated from the plant's own false-alarm vs hit costs. What is NOT
    proven: that our selector improves outcomes — that needs a pilot, and we say so.

12. **Business** — P0 Retrospective: SAR 60–120k per plant (what did your last bloom actually
    cost? delivered under NDA, free first). P1 Copilot: SAR 15–35k per plant per month.
    P2 Control integration, with a share-of-savings alternative. Honest ceiling: a handful of
    Gulf plants — a single-digit-$M ARR business. Real, fundable, and small.

13. **The ask** — One plant. One dataset. 12–24 months of production, dosing, CIP and turbidity
    records under NDA. We return a retrospective on what the last bloom actually cost — free.
    Only then do we discuss a paid pilot. Money asked at this stage: prize/grant funding for
    ~$150–600 of compute and team travel — not a product sale.

## Design direction

- **Dark, technical, restrained.** Deep navy background (near-black, e.g. #04121f → #0a2233
  gradient), white/light-grey body text, one cyan accent (e.g. #5fd4ff) used sparingly.
- **Big numbers as visual anchors.** Where a slide has a statistic ($15M, 28%, 90% vs 30%,
  35 buoys, **R = 10 / p\* ≈ 9%**), show it large as a stat card rather than burying it in a sentence.
- **Show the decision rule as a visual (slide 9).** A horizontal probability axis with the threshold
  `p\*` marked (~9%) and the recommendation flipping across it — amber ("wait") on the low side,
  cyan ("pre-dose") on the high side.
- **Amber** for caveats and "what is not proven". **Red** only for genuine danger (lysis,
  oxidant). Never more than three colours plus neutrals.
- Generous whitespace. No clip-art, no stock photos of water, no 3D bevels, no drop shadows,
  no emoji. Sans-serif throughout.
- One idea per slide. If a bullet needs two sentences, cut it.

## Hard rules — do not violate

1. **Never claim we forecast, or that prediction is the missing piece.** Saudi Arabia already
   does it. Slide 6 exists to concede this.
2. **Never propose a physical treatment device** (ultrasonic/ultrasound transducers, acoustic
   treatment, bubble curtains, UV, light). Our method set is the plant's own levers only. We
   sell a decision layer, not hardware.
3. **Never claim "zero TEP" or "removes all TEP",** and never claim a TEP sensor. TEP is
   measured by surrogates; say so if asked.
4. **Never claim membrane replacement will happen because of a bloom.** The best-documented
   modern event showed the feared deterioration did not appear.
5. **No forecast-accuracy percentage** we cannot cite.
6. **No savings figure from a plant that has not given us data.** Label anything modelled as
   SIMULATED or ESTIMATED.
7. **No market size without a source**, and no implied endorsement by SWCC, SWA, or any
   university — we have introductions, not approvals.
8. **Do not say "algae killer" or "kill the bloom"** as our approach. Lysis is the thing we
   avoid.
9. Every number on a slide must be traceable to a named source or explicitly marked as our own
   estimate.
10. **Never present the default decision threshold as measured.** `R = 10` and `p\* ≈ 9%` are a
   modelled default — mark them ESTIMATED; they are calibrated only by a plant's own records.
11. **Never call the alert a TEP measurement.** It rides on surrogates (chlorophyll-a, turbidity,
   UV254, fluorescence); there is no online TEP sensor.

## Tone

Plain, direct, unhurried. Short sentences. No marketing adjectives ("revolutionary",
"game-changing", "cutting-edge", "seamless"). Conceding what we do not know is a feature of
this deck, not a weakness — the audience trusts the team that says "this part is unproven".

Deliver all 13 slides.
