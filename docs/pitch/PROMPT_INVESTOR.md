# Prompt: the BloomShield **investor** deck

Self-contained. Copy everything below the line into Claude / ChatGPT / Gamma / any deck
generator. Produces an 11-slide investment case — deliberately a *different deck* from the
competition version (`PROMPT_JUDGES.md`), not a reskin.

---

You are writing an **11-slide investor deck** for **BloomShield**, a seed-stage company being
formed in Saudi Arabia. Write slides — headline plus 3–5 short bullets each. Not an essay.

## The audience — write for them specifically

You are presenting to **early-stage water/climate-tech investors and government-linked
incubation funds in the Gulf**: angel syndicates, corporate venture arms attached to
industrial groups, and national SME/innovation funds. Their psychology:

- They see twenty "AI for water" decks a year. Most are a dashboard with no buyer.
- They have been burned by hardware and by pilots that never converted to a contract.
- They respond to **an asymmetric bet stated plainly**, a **wedge that converts**, and a
  founder who tells them the size of the opportunity honestly — including when it is small.
- They need to see a **path to a first paying customer**, not a TAM.

So the spine of this deck is not "the problem is huge." It is: **here is a small, precise,
under-contested wedge, an order-of-magnitude asymmetry that makes it cheap to act, a
wedge that converts to recurring software, and an honest ceiling with a real exit path.**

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
- **Software only.** No devices, no chemicals, no proprietary sensors. 85–90% gross margin.

**The core asymmetry — the investment thesis in one line:** a bloom's damage is done by the
organic matter (AOM/TEP) released when cells are **lysed**, not by the intact cells, which
pretreat easily. The industry's own reference says this in its own words. So the correct move is
usually *not* to kill the bloom — and because avoiding the damage saves far more than a false
alarm costs, the decision threshold is far lower than intuition suggests. **BloomShield sells
that threshold.** The number that carries the deck: with an avoided-hit cost of 250,000 SAR and
a false-alarm cost of 25,000 SAR, the ratio **R = 10** and the act-threshold is **p\* ≈ 9%**.
Even a 1-in-11 forecast justifies acting. Nobody currently gives an operator that number.

## The unique narrative mechanism — use this structure

Build the deck as **"the bet sheet."** Every slide should feel like it is filling in one line of
a wager: *what we are betting on, what it costs to be wrong, and what it pays if we are right.*
The visual motif is a running ledger of the bet on the right edge of most slides.

## The 11 slides

1. **Title / the bet, stated in one sentence.** BloomShield. *We sell the decision a bloom
   forecast leaves out: act now, or wait — and if we act, which of the industry's five responses.*
   Footer: one line of the wager — *max downside per decision ≈ 25,000 SAR; typical protected
   value ≈ 250,000 SAR.*

2. **Why now — the window.** September 2026: a microalgae carpet 100 km × 7 km reached the
   Israeli coast; five of six coastal desalination plants went offline; those six supply >60% of
   the country's drinking water; weeks later three were still at reduced capacity. The state
   stockpiled ~$15M of replacement membranes as insurance — and the feared membrane damage
   **never materialised**: "no such deterioration observed." The real loss was uptime,
   chemicals and pretreatment overload. **The market just learned the wrong lesson at great
   expense. That is the window.**

3. **The wedge — sell the retrospective, not the software.** P0 is a **Bloom-Cost
   Retrospective**: what did your last bloom actually cost *this* plant — CIP, chemicals, uptime,
   membrane amortisation — with every assumption listed. **SAR 60–120k, one-off, delivered on
   the plant's own records under NDA.** It requires no integration, no hardware, no behaviour
   change. It is checkable by the buyer. It converts — because the report *is* the product demo:
   if the numbers are real, the recurring layer sells itself. **This is the sharpest wedge in the
   deck: the first sale is an audit, not a subscription.**

4. **The product it converts into.** P1 **Fouling-$ Copilot** — the forecast-aware decision layer:
   lead-time alert ("bloom at intake in ~8 h, P = 62%"), live cost index in riyals with an error
   band, the act/wait recommendation governed by the rule, an event log, and a post-event savings
   report. **SAR 15–35k per plant per month, recurring.** The engine of the business.

5. **The decision rule — show it as a picture, not a paragraph.** A horizontal probability axis
   with the threshold marked at ~9%: amber "wait" on the low side, cyan "pre-dose" on the high
   side. Under it: **ACT when p > p\*; p\* = 1/(1+R); R = (C_hit − C_mit)/C_fa.** Mark the
   defaults **ESTIMATED — calibrated from the plant's own records.** This slide is the reason a
   blind Excel model cannot copy us: the threshold is *per action*, because a cheap reversible
   coagulant top-up and an expensive, hard-to-reverse throttle deserve different confidence bars.

6. **The moat — and be honest about what it is.** Not a patent on the physics; the physics is
   published. The moat is (a) **the calibrated cost pair** — C_fa and C_hit measured on a real
   plant, which a competitor cannot obtain without the same relationship; (b) **the response
   taxonomy priced per species**, which is operational knowledge, not public data; (c) **the
   audit trail** — a logged, defensible decision record a regulated operator can show a
   regulator. State plainly what is *not* defensible: anyone can build a dashboard.

7. **Unit economics.** ACV per plant (P1, mid-capacity) **≈ SAR 300k (~$80k)**. Gross margin
   **85–90%**, software-only. CAC **SAR 150–400k** P0-led and high-touch — one plant per quarter
   realistically. Payback inside year one on P0+P1. Show the P0→P1 conversion as the core
   operating metric of the company.

8. **The ceiling — say it before they ask.** 10–20 plants in the Gulf over 5 years ≈
   **single-digit-$M ARR.** This is a real, fundable business that is *small*. Then show the
   expansion axis that is honest: **do not widen to "all water" — add adjacent hazards on the
   same rails** (turbidity events, oil, brine intrusion, seasonal organic load). Same plant, same
   decision layer, more decisions. That is how a niche becomes a platform.

9. **Why this is buildable by this team, cheaply.** Software-only, no wet lab, no fabrication.
   The controller, the alert and the decision layer run on **public and replayed data** today —
   the demo already exists. The only missing input is one plant's records, and access costs
   nothing but a conversation. **Cash required to first revenue is small; that is the point.**

10. **Vision 2030 tailwind — the structural reason the timing works.** Frame this as alignment
    with stated national priorities, never as endorsement. Water security is a declared national
    priority under Saudi Vision 2030 and the National Water Strategy 2030; the Kingdom is one of
    the world's largest producers of desalinated water; the sector is regulated and
    government-anchored (MEWA, the Saudi Water Authority, SWCC), which means **one reference
    plant is a doorway to the rest of the sector**, not a one-off sale. The national funding
    ladder — Monsha'at, KAUST Innovation, Wa'ed-type corporate venture, national technology
    development programs — is non-dilutive capital available to a company with this profile.
    **The Kingdom's own hackathon program is where this project came from.**

11. **The ask — and the terms in plain language.** What we want now: a **SAFE of SAR 600k–1.5M
    (~$160–400k)** to fund one plant integration and two hires, *or* a non-dilutive equivalent
    from the national ladder. What the money buys: convert one retrospective into one paid copilot
    and one reference plant. What we promise to report: **if the plant's records show no bloom
    cost, we will report the null result and return the capital conversation honestly.** Milestones
    for the next round are stated as falsifiable events, not ambitions.

## Design direction

- **Dark, technical, restrained.** Deep navy near-black (#04121f → #0a2233). Light-grey body
  text. One cyan accent (#5fd4ff) used sparingly. Amber for caveats. Red only for genuine danger
  (lysis, oxidant). Never more than three colours plus neutrals.
- **The bet-ledger motif.** A thin right-edge rail on slides 2–8 accumulating the wager
  (downside / upside / confidence). It should look like a position being built, not decoration.
- **Stat cards, not sentences.** Large numerals for $15M, 28%, 90% vs 30%, SAR 300k ACV,
  85–90% margin, **R = 10 / p\* ≈ 9%**.
- **Slide 5 is the hero.** The threshold axis must be the single most striking graphic in the
  deck. If someone photographs one slide, it is that one.
- No stock photos of water, no clip art, no 3D bevels, no emoji. Sans-serif. Generous whitespace.

## Hard rules — do not violate

1. **Never claim we forecast, or that prediction is the missing piece.** Saudi Arabia already
   runs it (35 smart buoys across ~3,400 km; SWCC, ACWA Power and TAQA already forecast 24–72 h
   ahead). Concede this — it makes the decision layer the only remaining gap.
2. **Never propose a physical treatment device.** Ultrasonic/ultrasound transducers, acoustic
   treatment, bubble curtains, UV, light — all of it is out. We sell a decision, not hardware.
3. **Never claim "zero TEP", "removes all TEP", or a TEP sensor.** TEP is tracked by surrogates
   (chlorophyll-a, turbidity, UV254, fluorescence) — say so if asked.
4. **Never claim membrane replacement will happen because of a bloom** — the best-documented
   modern event showed the feared deterioration did not appear.
5. **No forecast-accuracy percentage** we cannot cite.
6. **No savings figure from a plant that has not given us data.** Label every modelled number
   SIMULATED or ESTIMATED.
7. **No market size without a source.** Do not inflate the ceiling — the honest ceiling is
   single-digit-$M ARR and stating it builds more trust than hiding it.
8. **Never imply endorsement** by SWCC, the Saudi Water Authority, MEWA, Monsha'at, KAUST or any
   university. We have introductions and alignment, not approvals.
9. **Never present R = 10 / p\* ≈ 9% as measured.** They are a modelled default.
10. Do not use "revolutionary", "game-changing", "cutting-edge", "seamless", "disrupting".
    Precision reads as competence. Conceding what is unproven is a feature of this deck.

## Vision 2030 handling

Weave the alignment in as **market structure**, not as a claim of support:
- Water security is a declared national priority (Vision 2030 / National Water Strategy 2030).
- The Kingdom is among the world's largest producers of desalinated water.
- The sector is government-anchored and few-buyer: a reference plant is a doorway.
- Non-dilutive national funding exists for exactly this profile.
- **Any Vision 2030 statistic must be re-verified against a primary source before it appears on
  a slide.** If it cannot be verified, describe the priority qualitatively and move on.

## Tone

Plain, direct, unhurried. Short sentences. Write like an engineer pitching an investor who is
smarter than the deck. Never oversell — the asymmetry argument is strong enough on its own.

Deliver all 11 slides.
