# Prompt: the BloomShield **competition / judges** deck

Self-contained. Copy everything below the line into Claude / ChatGPT / Gamma / any deck
generator. Produces a 12-slide defence for a technical hackathon panel — deliberately a
*different deck* from the investor version (`PROMPT_INVESTOR.md`), not a reskin.

---

You are writing a **12-slide competition deck** for **BloomShield**, entered in a national
water-technology hackathon in Saudi Arabia (MiyahThon, Jeddah, December 2026). Write slides —
headline plus 3–5 short bullets each. Not an essay.

## The audience — write for them specifically

You are in front of a **technical and commercial judging panel**: desalination engineers,
utility innovation leads, water-sector academics, and program officials. Their psychology:

- They are **domain experts and hostile to hype.** A wrong number loses the room instantly;
  a conceded unknown earns it back.
- They have seen many student teams pitch "AI for water" dashboards built on nothing.
- They score on **"technical and commercial viability"** — budget roughly **50% technology
  and evidence, 50% business model and delivery**.
- They have sat through a hundred decks. **The thing that makes a team memorable is not
  ambition — it is a team that volunteers what would prove it wrong.**

So this deck is not a sales pitch. It is an **engineering defence**.

## What BloomShield is (get this exactly right)

BloomShield is a **forecast-aware adaptive pretreatment controller** — a **software decision
layer** for seawater reverse-osmosis (SWRO) desalination plants. It sits **on top of** bloom
forecasting the plant already has, and answers the two questions the forecast does not:

1. **Act or wait?** A risk-and-cost decision layer that weighs the cost of a false alarm against
   the cost of being hit, and thresholds the forecast probability against them.
2. **Which method, for which species?** A no-lysis response menu drawn from the industry's own
   standard practice, priced for the taxon actually blooming.

- **Not** a forecasting product — prediction already exists and is free in this market.
- **Not** hardware — the plant already owns every piece of equipment.
- **Software only.** No devices, no chemicals, no proprietary sensors.

**The technical core:** a bloom's damage is done by the organic matter (AOM/TEP) released when
cells are **lysed**, not by the intact cells, which pretreat easily. The industry's own reference
manual states this in its own words — *"chlorination will destroy HAB cells, [and] broken cells
will release AOM … the AOM is more important in terms of negative impacts than the intact cells."*
Therefore the correct response is usually **not** to kill the bloom, and the decision of *when*
to act is an expected-value problem, not a judgement call.

## The unique narrative mechanism — use this structure

Build the deck as **"the claim, the evidence, the falsifier."** Every substantive slide carries
three things, visually distinct:

- **CLAIM** — one sentence, no hedging.
- **EVIDENCE** — the source and its **grade** (A peer-reviewed/primary verified · B credible
  institutional · C industry estimate · D our own reasoning · X unverified).
- **WHAT WOULD PROVE US WRONG** — the falsifier, stated in one line.

This is the mechanism that wins the room. A team that pre-states its kill criteria cannot be
ambushed, and a domain judge can immediately see the difference between a claim and a hope.
Carry a small grade chip on every number in the deck.

## The 12 slides

1. **Title / the claim.** BloomShield — a forecast-aware adaptive pretreatment controller.
   Subtitle: *Forecasts already say a bloom is coming. We decide whether to act, and which of
   the industry's five responses, for this species.* One line under it: *claim grade of this
   entire deck: everything is sourced or explicitly labelled ours.*

2. **The event that set the problem (CLAIM + EVIDENCE).** Sept 2026: a 100 km × 7 km microalgae
   carpet reached the Israeli coast; **five of six coastal SWRO plants went offline**; those six
   supply >60% of national drinking water. **Falsifier:** if the shutdowns were caused by
   something other than bloom-driven pretreatment failure, this framing is wrong.

3. **What it actually cost — and the correction.** The state bought **~$15M** of replacement
   membranes as insurance; the feared membrane deterioration **never materialised** — *"no such
   deterioration observed"*. The real loss was **uptime, chemicals and pretreatment overload**.
   The emergency answer was an aerial copper algicide spray whose results were never published.
   **This slide exists to show we follow the evidence, not the drama** — the popular version of
   this story is wrong and we corrected our own earlier version of it.

4. **It happens here.** 2008–09 Arabian Gulf, *Cochlodinium polykrikoides*: **weeks to months**
   of shutdowns, >650 t of fish deaths. **Shuqaiq, Red Sea, Aug 2021: ~28% of total daily
   production lost**, pumping to Asir and Jazan cut 30% — cause was pretreatment clogging and
   unacceptable feedwater quality, not dead membranes. **Falsifier:** if Gulf bloom events do not
   impose production loss, the market does not exist here.

5. **Why it happens — it is not the cells (the founding claim).** Damage is done by AOM/TEP
   released when cells **lyse**. The industry's own guide says it: *"the AOM is more important in
   terms of negative impacts than the intact cells."* And the evidence that conventional practice
   misses it: at the Adom plant (Ashkelon, 300,000 m³/day) pretreatment removed **~90% of
   chlorophyll and SDI — but only ~30% of TEP.** So "kill the bloom" can make it worse.
   **Falsifier:** if intact cells, not dissolved AOM, drive the fouling, the no-lysis rule is
   wrong and the entire product framing collapses. We state that plainly.

6. **What Saudi Arabia already has — the concession slide.** **35 smart monitoring buoys** across
   ~3,400 km of coastline; a full stack of satellite detection → drone verification → buoys →
   mobile labs. **SWCC, ACWA Power and TAQA already run AI intake models forecasting blooms
   24–72 h ahead.** **Conclusion: prediction is solved. We do not pitch it and we do not
   forecast.** This slide exists to prove we know the market we are entering.

7. **The gap: a raw forecast gives no way to decide.** *"A bloom is coming"* is not a decision.
   Every incumbent either forecasts, or runs **one fixed treatment train** regardless of what is
   blooming. The methods are not interchangeable: DAF captures buoyant cells and particulate TEP
   but misses the dissolved fraction; depth-selective draw is void in well-mixed water; UF catches
   the dissolved residual only with in-line coagulation. **Falsifier:** if operators already
   select method by species and confidence, there is no gap and no product. We searched and did
   not find it — but we name it as the thing that would void our claim.

8. **The product — the controller.** Three parts: (1) a **forecast alert** — *"bloom at intake
   in ~8 h, P = 62%, confidence 71%"*; (2) the **risk-and-cost decision layer** — act or wait;
   (3) the **no-lysis response menu**, priced for the species. It returns a cost index in riyals
   with an error band, and **logs an auditable decision** — which is also what makes a
   pre-emptive action defensible to a regulator.

9. **The decision rule — the hero slide.** **ACT when p > p\*, where p\* = 1/(1+R) and
   R = (C_hit − C_mit)/C_fa.** Show it as a picture: a horizontal probability axis, threshold
   marked at ~9%, amber "wait" below, cyan "pre-dose" above. Worked default: avoided hit
   **250,000 SAR**, false alarm **25,000 SAR** → **R = 10 → p\* ≈ 9%**. Because the payoff is
   asymmetric, **a forecast with only a ~1-in-11 chance already justifies acting** — and a raw
   forecast gives no operator that number. Mark it **ESTIMATED — modelled default, calibrated
   only from a plant's own records.** Note the threshold is **per action**: a cheap reversible
   coagulant top-up trips at a low p; an expensive, hard-to-reverse throttle demands a high one.

10. **The menu is the industry's own five.** The practitioners' reference manual defines five
    responses: **① avoid** (subsurface / beach-well intake) · **② separate gently** (coagulation
    + DAF) · **③ separate conventionally** (coagulation + granular media filtration — *the most
    commonly used SWRO pretreatment in the world*) · **④ polish** (coagulation + UF) · **⑤ contain**
    (throttle/pause, suspend chlorination, non-oxidizing biocide, CIP after). We add no device and
    flag oxidant **against**. Quote the manual's own rule as the justification for no-lysis.
    **Honest limits stay on the slide:** seawater DAF practical removal is only 40–50% versus
    freshwater 90–99%; UF needs in-line coagulation at 0.5–1.5 mg Fe/L to hold; shear can
    *release* AOM.

11. **How we prove it — or kill it.** Pre-registered tests **T1–T8** on one plant's own records,
    plus decision-layer acceptance tests **D1–D3**: the threshold must move correctly with the
    cost pair, the controller must not churn on noisy probability updates (hysteresis), and
    **every modelled figure must be reproducible from stated inputs.** Kill criteria **K1–K9**
    written down *before* seeing any data. What is **NOT** proven: that our selector improves
    outcomes — that needs a pilot, and we say so on the slide.

12. **The live demo, then the impact.** The demo is the close: the forecast alert firing at
    **~8 h / P = 62%**, then dragging the **probability slider** and watching the recommendation
    flip from **WAIT to PRE-DOSE at the threshold** — live, not a screenshot. Then the national
    framing: water security as a declared national priority, this being a national program, and
    a **no-lysis, software-only** contribution that a Saudi utility can adopt without new
    construction. End on the promise: **if the plant's records show no bloom cost, we will report
    the null result.** Close with the ask: one plant's records, under NDA, and a free
    retrospective in return.

## Design direction

- **Dark, technical, restrained.** Deep navy near-black (#04121f → #0a2233). Light-grey body
  text. One cyan accent (#5fd4ff). **Amber for every caveat and every "not proven"**. Red only
  for genuine danger (lysis, oxidant). Never more than three colours plus neutrals.
- **The grade chip is a design element.** A small A/B/C/D/X badge on every figure. It should be
  visible from the back of the room — it is the deck's signature.
- **The falsifier line is typographically distinct** — set it apart and smaller, in amber, with
  a leading arrow. It must never look like a normal bullet.
- **Slide 9 is the hero.** The threshold axis should be the most striking graphic in the deck.
- **Slide 12 must be legible as a demo, not described as one** — show the alert and the slider.
- No stock photos of water, no clip art, no 3D bevels, no emoji. Sans-serif. Generous whitespace.

## Hard rules — do not violate

1. **Never claim we forecast, or that prediction is the missing piece.** Saudi Arabia already
   does it. Slide 6 exists to concede this.
2. **Never propose a physical treatment device.** Ultrasonic/ultrasound transducers, acoustic
   treatment, bubble curtains, UV, light — all out. A domain judge will ask about plant-scale
   throughput, and acoustic treatment of bloom water is a documented dead end (of order
   ~1 L/min per channel, needing ~1,000 channels for a 1% slipstream). If asked, say that.
3. **Never claim "zero TEP", "removes all TEP", or a TEP sensor.** TEP is tracked by surrogates
   (chlorophyll-a, turbidity, UV254, fluorescence) — say so if asked.
4. **Never claim membrane replacement will happen because of a bloom.** The best-documented
   modern event showed the feared deterioration did not appear.
5. **No forecast-accuracy percentage** we cannot cite. We hold no verified marine-HAB skill
   figure, and we say that out loud.
6. **No savings figure from a plant that has not given us data.** Label every modelled number
   SIMULATED or ESTIMATED.
7. **Never imply endorsement** by SWCC, the Saudi Water Authority, MEWA, or any university. We
   have introductions and alignment, not approvals.
8. **Never present R = 10 / p\* ≈ 9% as measured.** They are a modelled default.
9. Every number on a slide must be traceable to a named source **or** explicitly marked as ours.
10. Do not use "revolutionary", "game-changing", "cutting-edge", "seamless". Precision reads as
    competence; exaggeration reads as inexperience.

## Vision 2030 handling — for a national judging panel

Frame this as **mission fit**, which is what a publicly-funded program is scoring for:
- Water security is a declared national priority under **Vision 2030** and the **National Water
  Strategy 2030**; desalination is the load-bearing pillar of that security.
- The hackathon itself is part of the national water programme — **this entry was built inside
  the program it addresses.**
- The problem is **local**: the Gulf 2008–09 event and the Shuqaiq 2021 event are Saudi and
  regional, not imported case studies. The demo runs on the **Gulf of Oman / Fujairah** scenario.
- The contribution is **adoptable without new construction** — a software decision layer a Saudi
  utility can put on an existing plant, which is what a national program can actually deploy at
  speed.
- It builds **local technical capacity**: a Saudi team, citable evidence, an auditable method.
- **Any Vision 2030 statistic must be re-verified against a primary source before it appears on
  a slide.** If it cannot be verified, describe the priority qualitatively and move on.

## Tone

Plain, direct, unhurried. Short sentences. Write like an engineer defending a design to a
review board. The prevailing emotion should be **discipline**, not excitement: every claim
carries its evidence and its falsifier. Conceding an unknown is the strongest move available —
use it deliberately on slides 3, 6, 7 and 11.

Deliver all 12 slides.
