# Prompt: the BloomShield **investor** deck

**Doc-set revision:** v4.8.1 (Oct 13, 2026)

Self-contained. Copy everything below the line into Claude / ChatGPT / Gamma / any deck
generator. Produces a 13-slide investment case — deliberately a *different deck* from the
competition version (`PROMPT_JUDGES.md`), not a reskin.

---

You are writing a **13-slide investor deck** for **BloomShield**, a seed-stage company being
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
under-contested wedge, an order-of-magnitude asymmetry that makes it cheap to act, a wedge that
converts to recurring software, and an honest ceiling with a real exit path.**

## What BloomShield is (get this exactly right)

BloomShield is a **forecast-aware adaptive pretreatment controller** — a **software decision
layer** for seawater reverse-osmosis (SWRO) desalination plants. It sits **on top of** bloom
forecasting the plant already has, and answers the two questions the forecast does not:

1. **Act or wait?** A risk-and-cost decision layer that weighs the cost of a false alarm against
   the cost of being hit, and thresholds the forecast probability against them.
2. **Which method, for which species?** A no-lysis response menu drawn from the industry's own
   standard practice, priced for the taxon actually blooming.

- **Not** a forecasting product — prediction already exists and is free in this market.
- **Not** hardware — the plant already owns every piece of equipment. **We propose no physical
  treatment device — nothing to buy, nothing to build.**
- **Core is software** (P0–P2; 85–90% gross margin), **plus an optional sensing line (P3)** — sensors for the customer's own buoy, or a complete buoy, for plants with no monitoring coverage. No chemicals, nothing in the treatment path.
- **Never name or compare any physical treatment device or add-on technology.**
- **A detection layer — photo-based bloom identification — is proposed (a design proposal, NOT
  built).** A fisher, boat crew, intake operator or coastal resident photographs discoloured water
  on a phone; an image classifier returns a **taxon call** (bloom vs none; among blooms a buoyant
  dinoflagellate such as *Cochlodinium* or *Noctiluca*, a diatom, or cyanobacteria) that feeds the
  species-aware response selection and supplies labelled events to the risk layer. A satellite gives
  chlorophyll concentration but **not the species**, a buoy gives point chemistry but no spatial
  extent, and the **species** is what decides which of the five responses is correct. **Status,
  never softened: a design proposal, NOT built.** We hold **no accuracy figure of our own**; the
  integration reasoning is ours and is grade **D**. Any classifier performance figure belongs to
  whoever published it, at their grade, and must be attributed and graded wherever it appears
  (`../research/IMAGE_DETECTION_PRIOR_ART.md`). It is **not** a laboratory confirmation and does
  **not** replace the plant's toxin monitoring.
- **A fisher-intake channel is proposed on top of that detection layer (a design proposal, NOT
  built).** A fishing crew photographs discoloured water at sea and reports it to the plant —
  Telegram bot primary, WhatsApp Business, SMS/MMS fallback, an offline capture queue uploaded on
  return, and VHF relayed by a shore station. Position and time are coarse BY DESIGN (a privacy
  decision, stated as one). Reports are stamped UNVALIDATED and pass a corroboration gate: a lone
  uncorroborated photo can only bias a cheap reversible action — never a throttle or shutdown.
  Verification ladder: T0 raw photo → T1 second independent vessel → T2 matched satellite/buoy
  observation → T3 plant-sample confirmation. **The honest split — fishers are validated at where
  and when, not at what** (Puerto Rico ciguatera-LEK study, 35-fold more toxin-producing
  dinoflagellate cells; Blake et al., *Marine Policy* 2022; Chile 2016) — but no study validates
  taxon ID from a fisher's field photograph. The channel is not novel: EPA bloomWatch, UKCEH
  Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app, PICES-MAFF FishGIS (Indonesia) — none
  feeds a desalination intake; the integration is a domain transfer, grade D. **Status: design
  proposal, NOT built; no fishers enrolled; no app published; no accuracy figure of ours.**

**Prior art exists — name it, never deny it.** **SEAWATCH® (Fugro)** sells 7-day desalination
intake forecasts with pre-treatment "activated before the event arrives" (seawatch.ai/industries/
desalination; grade C); **Spectromarine** sells "predictive biofouling control … decision
enablement, not reporting" (grade C); **Luhede et al. 2025** (*Journal of Environmental Management*
373:123288) published the act/wait cost threshold for HABs for a shellfish fishery. **Never claim
novelty.** The only surviving claim is a **domain transfer (grade D)** — applying cost-loss
decision theory to an SWRO intake with a no-lysis-constrained response menu — and it is **not a
moat**.

**The core asymmetry — the investment thesis in one line:** a bloom's damage is done by the
organic matter (AOM/TEP) released when cells are **lysed**, not by the intact cells, which pretreat
easily. The industry's own reference says this in its own words. So the correct move is usually
*not* to kill the bloom — and because avoiding the damage saves far more than a false alarm costs,
the decision threshold is far lower than intuition suggests. **BloomShield sells that threshold.**
With an avoided-hit cost of 250,000 SAR and a false-alarm cost of 25,000 SAR, the ratio **R = 10**
and the act-threshold is **p* ≈ 9.1%**. Even a 1-in-11 forecast justifies acting. **Attach the
condition whenever the threshold is shown:** because R is a **ratio**, an equal error in both costs
cancels — what matters is whether the ratio holds. The "act at ~10%" figure holds **only while
R ≥ 9**; at **R = 2.5 the same rule says WAIT on a 10% signal (p* = 28.6%)**. Every cost figure is
**MODELLED**.

## Who buys this (get the buyer exactly right)

- The **buyers are the plant operators and developers** running 25-year build-own-operate
  contracts — **ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy &
  Water, Metito** — whose operations and performance teams decide when to start pretreatment.
- **SWA (Saudi Water Authority)** regulates the sector and runs capital-project procurement — it
  does **not** buy operational software. Never present SWA as the customer.
- **SWPC** is the offtaker and tenders the IWP projects, writing the specs — a **gate, not a buyer**.
- **SWCC**, the incumbent government operator, is reachable via its **Institute for Innovation in
  Water Technologies and Advanced Research**.
- The realistic entry point for a student team is **SWIC's Desalination Technology Incubation and
  Acceleration Program**.
- **Never imply endorsement or approval** by SWCC, SWA, MEWA, Monsha'at, KAUST or any university —
  alignment with stated priorities only.

## The unique narrative mechanism — use this structure

Build the deck as **"the bet sheet."** Every slide should feel like it is filling in one line of
a wager: *what we are betting on, what it costs to be wrong, and what it pays if we are right.*
The visual motif is a running ledger of the bet on the right edge of most slides.

## The 13 slides

1. **Title / the bet, stated in one sentence.** BloomShield. *We sell the decision a bloom forecast
   leaves out: act now, or wait — and if we act, which of the industry's five responses.* Footer:
   one line of the wager — *max downside per decision ≈ 25,000 SAR; typical protected value
   ≈ 250,000 SAR.*

2. **Why now — the window.** **Shuqaiq, Red Sea, Saudi Arabia, August 2021** (grade A): a bloom at
   the intake caused fish kills and discoloration; the entire RO system was **suspended**;
   **~28% of total daily production was lost**; pumping to Asir and Jazan was cut **30%**. The
   documented cause was **pretreatment clogging and unacceptable feedwater quality (high SDI) —
   not membrane failure**. Support with the **2008–09 Arabian Gulf** *Cochlodinium polyrikoides*
   event (weeks to months of shutdowns, >650 t fish deaths). **The loss is production and
   pretreatment overload, not dead membranes — and the market still has not priced the difference.
   That is the window.** Do **not** carry the retired "$15M membrane stockpile" figure.

3. **Our own measured evidence — the site's bloom window.** Our analysis of Copernicus CMEMS
   L3 multi-4 km daily chlorophyll-a for the Fujairah intake box (56.8–57.6°E, 24.8–25.6°N),
   1998-01-01 to 2026-10-03: **28.8 years, 6,714 valid days** (63.9% coverage). Above **5 µg/L**,
   bloom days are **2.84%** of observed days — about **3.13 events a year**; median event **1 day**
   (longest 13); every bloom day falls in **Nov–Apr**. Largest event on record: single-pixel
   **63.1 µg/L on 2003-03-06** (spatial mean 24.0 µg/L). **Carry the threshold qualifier:** May–Oct
   records zero **only at the 5 µg/L threshold** — at ≤1 µg/L there are 62 Jun–Oct days, and
   published work on this sea reports a summer bloom, so this is **not** a claim of no summer bloom.
   Reproduce with `data/scripts/bloom_event_stats.py`. *This is the evidence the wedge rests on:
   the season is known and the decision window is measured in days.*

4. **The wedge — sell the retrospective, not the software.** P0 is a **Bloom-Cost Retrospective**:
   what did your last bloom actually cost *this* plant — CIP, chemicals, uptime, membrane
   amortisation — with every assumption listed. **SAR 60–120k, one-off, delivered on the plant's own
   records under NDA.** No integration, no hardware, no behaviour change. It is checkable by the
   buyer, and it converts — because the report *is* the product demo. **This is the sharpest wedge
   in the deck: the first sale is an audit, not a subscription.**

5. **The product it converts into.** P1 **Fouling-$ Copilot** — the forecast-aware decision layer:
   lead-time alert ("bloom at intake in ~8 h, P = 62%"), a live cost index in riyals with an error
   band, the act/wait recommendation governed by the rule, an event log, and a post-event savings
   report. The alert carries a provenance tag labelled **"Surrogate agreement — self-reported, not a
   calibrated accuracy figure"** (never a forecast-accuracy number). **SAR 15–35k per plant per
   month, recurring.** The engine of the business.

6. **A third input — a photo names the species (a design proposal, not built).** A satellite gives
   bloom **concentration**, a buoy gives **point chemistry** — neither gives the **species**, and
   the species decides which of the five responses is right. The layer: a fisher or an intake
   operator **photographs discoloured water on a phone**; an image classifier returns a **taxon
   call** (bloom vs none; among blooms a buoyant dinoflagellate, a diatom, or cyanobacteria) that
   feeds the species-aware menu and labels events for the risk layer. It is **cheap, area-wide and
   taxon-level** — one more input the same rails can carry. **Status, plainly: a design proposal,
   NOT built** — we hold **no accuracy figure of our own**, the integration reasoning is grade
   **D**, and it does not replace the plant's toxin monitoring. Prior art is graded in
   `../research/IMAGE_DETECTION_PRIOR_ART.md`.

7. **A crew at sea sees it first — the fisher-intake channel** *(the classifier side a design proposal; a working local web prototype exists in `app/`; no fisher enrolled, nothing deployed)*. **A working web prototype of this channel exists in the repo (`app/`)**: Arabic-first RTL, opens the phone camera, attaches a coarse position, issues a receipt with the next steps, and shows a community feed — it runs locally with **no backend and nothing leaves the device**; if the room allows, demo it from a phone. A fishing crew photographs discoloured water **at sea** and reports it to the plant:
   **our fisher app (prototype) primary**, Telegram bot, WhatsApp Business, SMS/MMS fallback, an offline capture queue
   uploaded on return, and VHF relayed by a shore station. Position and time are coarse **by
   design** — a privacy decision, stated as one. The report is stamped **UNVALIDATED** and passes
   a **corroboration gate**: a lone uncorroborated photo can only bias a **cheap reversible
   action** — never a throttle or shutdown. Verification ladder: **T0** raw photo → **T1** second
   independent vessel → **T2** matched satellite/buoy observation → **T3** plant-sample
   confirmation. **The honest split — fishers are validated at where and when, not at what:**
   fishers' local ecological knowledge identified ciguatera hotspots with **35-fold more
   toxin-producing dinoflagellate cells** than the areas they called cold (Puerto Rico, 21
   commercial fishers, with cell counts and fish toxicity testing); fishermen's LEK reconstructs
   historical red-tide severity (Blake et al., *Marine Policy* 2022); in the Chile 2016 crisis
   fishing communities recognised anomalies before official confirmation. **But no study validates
   taxon ID from a fisher's field photograph**, and existing citizen-science programmes warn that
   duckweed is routinely mistaken for cyanobacteria — the classifier makes the provisional call
   and the plant confirms. Screened reports land in a **regional bloom database** and are **pushed to every desalination plant in the area** — one report serves every intake, and the shared map is part of what the fisher gets back. **The channel is not novel — name the occupants:** EPA bloomWatch, UKCEH
   Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app, and the PICES-MAFF FishGIS programme in
   Indonesia — all freshwater-cyanobacteria or red-tide public-health reporting, all relying on
   human expert verification, none feeding a desalination intake's pretreatment decision. The only
   claim that survives is that integration — a **domain transfer, grade D**. **Status, never
   softened: design proposal, NOT built; no fishers enrolled; no app published; no accuracy figure
   of ours.**

8. **The decision rule — show it as a picture, not a paragraph.** A horizontal probability axis with
   the threshold marked at ~9% (**while R ≥ 9**): amber "wait" on the low side, cyan "pre-dose" on
   the high side. Under it: **ACT when p > p*; p* = 1/(1+R); R = (C_hit − C_mit)/C_fa.** Mark the
   defaults **ESTIMATED — calibrated from the plant's own records.** State the condition plainly:
   the "act at ~10%" headline holds **only while R ≥ 9**; at **R = 2.5 the rule says WAIT on a 10%
   signal (p* = 28.6%)**. This slide is the reason a blind Excel model cannot copy us: the threshold
   is *per action* — a cheap reversible coagulant top-up and an expensive, hard-to-reverse throttle
   deserve different confidence bars.

9. **The moat — and be honest about what it is.** **Not** a patent on the physics, and **not**
   novelty — the expected-value maths and the cost-loss threshold are textbook, and **SEAWATCH
   (Fugro)**, **Spectromarine** and **Luhede et al. 2025** occupy the adjacent space. What we hold
   is (a) **the calibrated cost pair** — C_fa and C_hit measured on a real plant, which a competitor
   cannot obtain without the same relationship; (b) **the response taxonomy priced per species**,
   which is operational knowledge, not public data; (c) **the audit trail** — a logged, defensible
   decision record a regulated operator can show a regulator. State plainly what is *not*
   defensible: anyone can build a dashboard, and this is a **switching cost, not a fortress.**

10. **Unit economics.** ACV per plant (P1, mid-capacity) **≈ SAR 300k (~$80k)**. Gross margin
   **85–90%**, software-only. CAC **SAR 150–400k** P0-led and high-touch — one plant per quarter
   realistically. Payback inside year one on P0+P1. Show the P0→P1 conversion as the core operating
   metric of the company.

11. **The ceiling — say it before they ask.** The market is about **nine existing IWPs in the Gulf
   (4.16M m³/d)**, rising with **seven planned** — a small, precisely bounded universe of
   **operators and developers** (ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni,
   Aljomaih Energy & Water, Metito) who run 25-year build-own-operate contracts and decide on
   pretreatment. 10–20 plants over 5 years ≈ a **single-digit-$M ARR** business — real, fundable,
   and *small*. Then show the honest expansion axis: **do not widen to "all water" — add adjacent
   hazards on the same rails** (turbidity events, oil, brine intrusion, seasonal organic load).
   Same plant, same decision layer, more decisions.

12. **Why this is buildable by this team — and the structural tailwind.** Software-only, no wet lab,
    no fabrication. The controller, the alert and the decision layer run on **public and replayed
    data** today — the demo already exists, and the measured window is our own computation. The only
    missing input is one plant's records, and access costs nothing but a conversation. **Vision 2030:
    frame alignment with stated national priorities, never as endorsement** — water security is a
    declared national priority under Vision 2030 and the National Water Strategy 2030; the sector is
    regulated and government-anchored, which means **one reference plant is a doorway to the rest of
    the sector**; and the national funding ladder (Monsha'at, KAUST Innovation, Wa'ed-type corporate
    venture, national technology-development programs) is non-dilutive capital for a company with
    this profile. **The Kingdom's own hackathon program is where this project came from.** Any
    Vision 2030 statistic must be re-verified against a primary source before it goes on a slide.

13. **The ask — and the terms in plain language.** What we want now: a **SAFE of SAR 600k–1.5M
    (~$160–400k)** to fund one plant integration and two hires, *or* a non-dilutive equivalent from
    the national ladder. What the money buys: convert one retrospective into one paid copilot and one
    reference plant. What we promise to report: **if the plant's records show no bloom cost, we will
    report the null result and return the capital conversation honestly.** Milestones for the next
    round are stated as falsifiable events, not ambitions.

## Design direction

- **Dark, technical, restrained.** Deep navy near-black (#04121f → #0a2233). Light-grey body
  text. One cyan accent (#5fd4ff) used sparingly. Amber for caveats. Red only for genuine danger
  (lysis, oxidant). Never more than three colours plus neutrals.
- **The bet-ledger motif.** A thin right-edge rail on slides 2–10 accumulating the wager
  (downside / upside / confidence). It should look like a position being built, not decoration.
- **Stat cards, not sentences.** Large numerals for `28.8 years`, `6,714 days`, `2.84%`,
  `63.1 µg/L`, `28%`, `90% vs 30%`, `SAR 300k ACV`, `85–90% margin`, and **`R = 10 / p* ≈ 9%`
  (R ≥ 9)**. There is no `$15M` card — that figure is retired.
- **Slide 8 is the hero.** The threshold axis must be the single most striking graphic in the
  deck. If someone photographs one slide, it is that one.
- No stock photos of water, no clip art, no 3D bevels, no emoji. Sans-serif. Generous whitespace.

## Hard rules — do not violate

1. **Never claim DAY-LEVEL EVENT-forecast skill or accuracy, and never claim event forecasting is the
   missing piece** — it already exists and vendors sell it. **But do state our own prediction
   plainly**: the measured **seasonal risk model** is ours, reproducible via
   `data/scripts/bloom_event_stats.py`. The forbidden thing is the event-forecast accuracy figure,
   not prediction. Saudi Arabia already runs
   it (35 smart buoys over ~3,500 km — **NCEC environmental monitoring, not plant-intake ops**, and
   whether that data reaches intake teams is not established; and SWCC, ACWA Power and TAQA are
   reported to run their **own** intake models 24–72 h ahead — grade C, re-verify before quoting).
   Never imply the buoy network feeds plant-intake forecasting. Concede this — it makes the decision
   layer the only remaining gap.
2. **Never claim novelty or exclusivity.** Name **SEAWATCH (Fugro)**, **Spectromarine**,
   **Luhede et al. 2025**. The surviving claim is a domain transfer (grade D) — not a moat.
3. **Never propose, name or compare any physical treatment device or add-on technology.** The
   method set is the plant's own levers — nothing added to the treatment path. Software is the core
   (P0–P2), with **water-quality sensing (P3)** offered separately for sites with no monitoring
   network. Sensing measures; it never treats.
4. **Never claim "zero TEP", "removes all TEP", or a TEP sensor.** TEP is tracked by surrogates
   (chlorophyll-a, turbidity, UV254, fluorescence) — say so if asked.
5. **Never claim membrane replacement will happen because of a bloom** — the documented cause at
   Shuqaiq was pretreatment clogging and unacceptable feedwater quality (high SDI), not membrane
   failure.
6. **No forecast-accuracy percentage** we cannot cite. The demo field is **"Surrogate agreement —
   self-reported, not a calibrated accuracy figure."**
7. **No savings figure from a plant that has not given us data.** Label every modelled number
   SIMULATED or ESTIMATED. Every cost figure is MODELLED.
8. **No market size without a source.** Do not inflate the ceiling — the honest ceiling is
   single-digit-$M ARR, matched to ~nine existing IWPs plus seven planned, and stating it builds
   more trust than hiding it.
9. **Never imply endorsement** by SWCC, SWA, MEWA, Monsha'at, KAUST or any university. We have
   alignment and, at most, introductions — not approvals. Do not present SWA as the customer:
   **operators buy; SWA regulates; SWPC is the gate; SWIC is the entry point.**
10. **Never present R = 10 / p* ≈ 9.1% as measured** — they are a modelled default, and every
    mention carries **valid only while R ≥ 9** (at R = 2.5, p* = 28.6% and the rule says WAIT).
11. **Never claim we control, reduce or optimise the fouling load**, and **never claim the no-lysis
    rule removes the plant's toxin barrier** — it keeps the toxin upstream; the barrier stays.
12. Do not use "revolutionary", "game-changing", "cutting-edge", "seamless", "disrupting".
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

## IF ASKED

- **"Why did you drop your original opening example?"** It was a September 2026 Mediterranean bloom, not a Gulf event, and our market
  is the Gulf; it was not the right anchor for a Saudi company. The specific detail we
  used to hang the loss on — a $15M membrane stockpile that turned out not to be needed — is also
  gone, because we could not stand it up as cleanly as the rest of the deck. We replaced both with
  **Shuqaiq, Red Sea, August 2021** (grade A). The lesson is unchanged — the loss was production,
  not membranes — and now the event is on our own coast.
- **"Your demo says 63.1 µg/L — where is that from?"** Our own analysis of Copernicus CMEMS L3
  4 km daily chlorophyll-a for the Fujairah intake box, 1998–2026. It is the **single-pixel maximum
  on 2003-03-06**, the largest event in the 28.8-year record; the spatial mean that day was
  24.0 µg/L. Reproduce it with `data/scripts/bloom_event_stats.py`. (An earlier, higher figure was wrong — it exceeded anything in the 28.8-year record — and was
  corrected.)
- **"You say May–October is zero — is that true?"** Only **at the 5 µg/L threshold** we use; it is
  **threshold-dependent, not absolute**. At ≤1 µg/L there are **62 June–October days**, and
  published work on this sea reports a second, summer bloom. We state it as a seasonal window at a
  stated threshold, never as "no bloom in summer."
- **"Who actually buys this?"** The **plant operators and developers** on 25-year build-own-operate
  contracts — ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy &
  Water, Metito — whose operations teams decide when to start pretreatment. **SWA** regulates the
  sector and runs capital procurement; it does **not** buy operational software. **SWPC** is the
  offtaker and writes the project specs — a gate, not a buyer. **SWCC** is reachable via its
  Institute for Innovation in Water Technologies and Advanced Research. Our realistic entry point
  is **SWIC's Desalination Technology Incubation and Acceleration Program**.
- **"Fugro already sells this — what is left?"** SEAWATCH by Fugro sells 7-day desalination intake
  forecasts with pre-event pretreatment activation (vendor material, grade C). What it does not
  publish is the **act/wait economic decision** — turning your bloom probability into a threshold
  using your own false-alarm and hit costs. That gap is narrower than "a forecast": it is a
  **domain transfer (grade D)** of cost-loss decision theory to an SWRO intake with a
  no-lysis-constrained response menu, and we say plainly it is **not a moat**.
- **"Does the classifier actually work?"** We have **not built or validated one, and we hold no
  accuracy figure**. Published work classifies bloom imagery in controlled conditions; moving to an
  uncontrolled phone photo is exactly where accuracy is known to degrade. It is a **design
  proposal**, and we say so.
- **"Can a phone photo really tell cyanobacteria from algae?"** Possibly not, and **we do not claim
  it can**. Species identity often needs microscopy or lab confirmation; we treat a photo call as
  an **unvalidated signal that must be corroborated — never as a confirmation**.
- **"Why would fishers report for you?"** It has to give them something back — a shared bloom map,
  or a faster warning for their own boats, or a small incentive. Say plainly that the **incentive
  design is unsolved** and is a real risk to this feature.
- **"Can fishers actually tell one bloom from another?"** No, and **we do not claim it**: they are
  validated at **where and when, not at what** — the evidence supports their local knowledge of
  bloom *locations and timing* (Puerto Rico ciguatera hotspots, 35-fold cell counts; Blake et al.,
  *Marine Policy* 2022), not species identification from a field photo, which no study validates.
  The classifier makes the provisional call and the plant confirms.
- **"Does this app exist?"** A **web prototype exists in the repo (`app/`)** — Arabic-first, camera photo, coarse geolocation, receipt, community feed; it runs locally with **no backend and nothing sent anywhere**. **No fisher is enrolled, the channel is not connected to any plant, and it is not published to any app store** — the classifier side remains a design proposal.

Deliver all 13 slides.
