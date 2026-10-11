# Prompt: generate the BloomShield pitch deck with an AI

Copy everything below the line into Gamma / Copilot / ChatGPT / any deck generator.

---

You are generating a **13-slide investor/competition pitch deck** for a project called
**BloomShield**. Output a complete deck, one slide at a time, with a headline and 3–6 short
bullets per slide. Write it as slides — not as an essay.

## What BloomShield is (get this exactly right)

BloomShield is a **software decision layer** for seawater reverse-osmosis (SWRO) desalination
plants. It sits **on top of** bloom forecasting that the plant already has, and answers the
question the forecast does not: **which treatment method should we use, for the species of
algae that is actually blooming, at the lowest cost and lowest fouling risk?**

- It is **not** a forecasting product. Forecasting already exists and is free.
- It is **not** a treatment hardware product. The plant already owns the hardware.
- It is **software only** — no devices, no chemicals, no sensors of its own.

**The core idea:** a *Cochlodinium* bloom and a diatom bloom are not the same problem even at
the same chlorophyll reading. Different algae respond to different methods. Every operator today
either forecasts, or runs one fixed treatment train regardless of what is blooming. Nobody
selects the method by the species present. That selection is the product.

## Audience

Desalination plant managers, an operator's innovation team, and competition judges at a
university water-technology hackathon in Saudi Arabia. They are technically literate and
**hostile to hype**. Precision reads as competence; exaggeration reads as inexperience.

## The 13 slides

1. **Title** — BloomShield. Subtitle: *The bloom-cost control layer for SWRO intakes. Forecasts
   say a bloom is coming. We say which response, for this species.*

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

5. **Why it happens: it is not the cells** — TEP (transparent exopolymer particles) is a
   primary RO biofoulant. At the Adom plant (Ashkelon, 300,000 m³/day) conventional
   pretreatment removed ~90% of chlorophyll and SDI — but only ~30% of TEP. And lysing cells
   *releases more TEP*, so the instinct to "kill the bloom" can make things worse.

6. **What Saudi Arabia already has** — 35 smart monitoring buoys across ~3,400 km of Red Sea
   and Arabian Gulf coastline. A full stack: satellite detection → drone verification → smart
   buoys → mobile labs. SWCC, ACWA Power and TAQA already run AI intake models forecasting
   blooms 24–72 h ahead. And the hardware exists: DAF designed for red tides, UF in-line
   coagulation proven as a bloom-mode fix. **Conclusion: prediction is solved, hardware is
   solved. We do not pitch either.**

7. **The real gap** — Every incumbent either forecasts, or runs one fixed treatment train. But
   the methods are not interchangeable: DAF captures buoyant cells and particulate TEP but
   misses the dissolved fraction; depth-selective draw is void in well-mixed water; UF catches
   the dissolved TEP residual only with in-line coagulation. A *Cochlodinium* bloom and a
   diatom bloom are not the same problem at the same chlorophyll reading. We found nobody
   selecting the method by the species present.

8. **The product** — (1) Identify what is blooming, from the signal the plant already has.
   (2) Select the method for that species and price every option. (3) Return an **FCI** — a
   Fouling-Cost Impact number in riyals, with an error band. (4) Log an auditable record of
   what happened, what it cost, what was recommended. The method set is the plant's own levers:
   depth-selective draw → coagulation + DAF → UF in-line → controlled throttle. **We add no
   hardware.** Oxidant is always flagged against.

9. **The method set** — Five **operational** levers, every one already in the plant: depth draw
   (no chemical, no lysis) · coagulation + DAF (buoyant cells, particulate TEP) · UF in-line
   (dissolved TEP residual) · throttle (last resort, direct production loss) · oxidant (**flagged
   against** — lysis adds foulant). Then one **structural** option in a different horizon:
   **subsurface intake** — wells or beach/seabed galleries that draw seawater through sand and
   alluvial material. Missimer et al. 2013 (KAUST, *Desalination* 322:37–51): SDI **−75–90%**,
   **nearly all algae** removed, biopolymers and polysaccharides that foul membranes **virtually
   eliminated**, SWRO opex **−5–30%** — filtered, not lysed. State the catch: it is a **capital
   project** with a 10–30 year case and site-specific feasibility, so we price it as a retrofit
   case, not a lever.

10. **Two things improve at once: cost AND risk** — COST: a fixed train spends on the wrong
    lever; matching method to taxon stops the waste. RISK: "don't pop the algae" — lysis releases
    the organic matter that fouls the membrane. Depth-selective intake never touches the cell at
    all, and gentle coagulation + DAF is low-shear. Oxidants rupture cells and are the highest
    lysis risk in the set. So the selector prefers non-lytic methods wherever they are adequate.

11. **How we prove it — or kill it** — Pre-registered tests on one plant's own records. We beat
    the naive baseline, or we report the null. Kill criteria are written down *before* we see
    any data (K2: if the records show no bloom cost, we report the null and stop selling avoided
    cost). What is NOT proven: that our selector improves outcomes — that needs a pilot, and we
    say so.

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
  35 buoys), show it large as a stat card rather than burying it in a sentence.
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

## Tone

Plain, direct, unhurried. Short sentences. No marketing adjectives ("revolutionary",
"game-changing", "cutting-edge", "seamless"). Conceding what we do not know is a feature of
this deck, not a weakness — the audience trusts the team that says "this part is unproven".

Deliver all 13 slides.
