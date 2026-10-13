# Prompt: the BloomShield **competition / judges** deck

**Doc-set revision:** v4.8.1 (Oct 13, 2026)

Self-contained. Copy everything below the line into Claude / ChatGPT / Gamma / any deck
generator. Produces a 15-slide defence for a technical hackathon panel — deliberately a
*different deck* from the investor version (`PROMPT_INVESTOR.md`), not a reskin.

---

You are writing a **15-slide competition deck** for **BloomShield**, entered in a national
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

BloomShield is a **predict-then-decide** system for seawater reverse-osmosis (SWRO) desalination
plants. **Two layers, both ours:**

1. **PREDICT** — a **seasonal bloom-risk model** measured from 28.8 years of satellite
   chlorophyll-a at the intake box. Our own prediction; reproducible.
2. **DECIDE** — a risk-and-cost decision layer that thresholds that risk against the cost of a false
   alarm versus the cost of being hit (**act or wait?**), then selects **which method, for which
   species** from a no-lysis response menu drawn from industry practice.

- **An event forecast is a CONSUMED input.** Day-level intake forecasts already exist commercially
  and are free in this market. We do **not** claim day-level event-forecast skill — our own
  prediction is the seasonal risk layer.
- **We add no chemicals and nothing to the treatment path** — the plant already owns every piece of
  treatment equipment. **We propose no physical TREATMENT device.**
- **P3 — water-quality sensing — is offered** (sensors for the customer's own buoy, or a complete
  buoy) for sites with **no monitoring network**, where the sensor enables the prediction layer.
  Sensing **measures**; it never treats. Never conflate the two.
- **A detection layer — photo-based bloom identification — is proposed (a design proposal, NOT
  built).** A fisher, boat crew, intake operator or coastal resident photographs discoloured water
  on a phone; an image classifier returns a **taxon call** (bloom vs none; among blooms a buoyant
  dinoflagellate such as *Cochlodinium* or *Noctiluca*, a diatom, or cyanobacteria) that feeds the
  species-aware response selection and supplies labelled events to the risk layer. The reasoning: a
  satellite gives chlorophyll concentration but **not the species**, a buoy gives point chemistry but
  no spatial extent, and the **species** is what decides which of the five responses is correct.
  **Status, never softened: a design proposal, NOT built.** We hold **no accuracy figure of our
  own**; the integration reasoning is ours and is grade **D**. Any classifier performance figure
  belongs to whoever published it, at their grade, and must be attributed and graded wherever it
  appears (`../research/IMAGE_DETECTION_PRIOR_ART.md`). It is **not** a laboratory confirmation and
  does **not** replace the plant's toxin monitoring.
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

**The technical core:** a bloom's damage is done by the organic matter (AOM/TEP) released when
cells are **lysed**, not by the intact cells, which pretreat easily. The industry's own reference
manual states this in its own words — *"chlorination will destroy HAB cells, [and] broken cells
will release AOM … the AOM is more important in terms of negative impacts than the intact cells."*
Therefore the correct response is usually **not** to kill the bloom, and the decision of *when*
to act is an expected-value problem, not a judgement call.

**Prior art exists — name it, never deny it:** **SEAWATCH® (Fugro)** sells 7-day desalination
intake forecasts with pre-event pretreatment "activated before the event arrives"
(seawatch.ai/industries/desalination; grade C); **Spectromarine** sells "predictive biofouling
control … decision enablement, not reporting" (grade C); **Luhede et al. 2025** (*Journal of
Environmental Management* 373:123288) published the act/wait cost threshold for HABs for a
shellfish fishery. **Never claim novelty or exclusivity.**

## Who buys this (get the buyer exactly right)

- The **buyers are the plant operators and developers** running 25-year build-own-operate
  contracts — **ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy &
  Water, Metito** — whose operations and performance teams decide when to start pretreatment.
- **SWA (Saudi Water Authority)** regulates the sector and runs capital-project procurement — it
  does **not** buy operational software. Never imply SWA is the customer.
- **SWPC** is the offtaker and tenders the IWP projects, writing the specs — a **gate, not a buyer**.
- **SWCC**, the incumbent government operator, is reachable via its **Institute for Innovation in
  Water Technologies and Advanced Research**.
- The realistic entry point for a student team is **SWIC's Desalination Technology Incubation and
  Acceleration Program**.
- The commercial universe is about **nine existing IWPs (4.16M m³/d)**, rising with **seven
  planned** — small, matching the honest **single-digit-$M ARR** ceiling.
- **Never imply endorsement or approval** by SWCC, SWA, MEWA, Monsha'at, KAUST or any university —
  alignment with stated priorities only.

## The unique narrative mechanism — use this structure

Build the deck as **"the claim, the evidence, the falsifier."** Every substantive slide carries
three things, visually distinct:

- **CLAIM** — one sentence, no hedging.
- **EVIDENCE** — the source and its **grade** (A peer-reviewed/primary verified · B credible
  institutional · C industry/vendor estimate · D our own reasoning · X unverified).
- **WHAT WOULD PROVE US WRONG** — the falsifier, stated in one line.

This is the mechanism that wins the room. A team that pre-states its kill criteria cannot be
ambushed, and a domain judge can immediately see the difference between a claim and a hope.
Carry a small grade chip on every number in the deck.

## The 15 slides

1. **Title / the claim.** BloomShield — predict the risk, then decide.
   Subtitle: *Forecasts already say a bloom is coming. We predict this site's own risk, then decide
   whether to act, and which of the industry's five responses, for this species.* One line under it: *every figure is sourced
   or explicitly labelled ours.*

2. **Our strongest measured fact — the site's bloom window (CLAIM + EVIDENCE).** Our own analysis
   of Copernicus CMEMS L3 multi-4 km daily chlorophyll-a for the Fujairah intake box
   (56.8–57.6°E, 24.8–25.6°N), 1998-01-01 to 2026-10-03: **28.8 years, 6,714 valid days** of 10,503
   (63.9% coverage). Above **5 µg/L**, bloom days are **2.84%** of observed days — about **3.13
   events a year**; median event **1 day** (longest 13); every bloom day falls in **Nov–Apr**.
   **State the threshold qualifier on the slide:** May–October records zero **only at the 5 µg/L
   threshold** — a weak Jun–Oct signal appears at ≤1 µg/L, and published work on this sea reports a
   second, summer bloom, so this is **not** a claim that the summer bloom is absent. Largest event
   on record: single-pixel **63.1 µg/L on 2003-03-06** (spatial mean 24.0 µg/L). Grade **A** — our
   own computation; reproduce with `data/scripts/bloom_event_stats.py`. **Falsifier:** if the record
   is too sparse to characterise a seasonal window, the timing argument weakens — the coverage
   figure (63.9%) is on the slide for that reason.

3. **The event that set the problem.** **Shuqaiq, Red Sea, Saudi Arabia, August 2021** (grade A): a
   bloom caused fish kills and discoloration; the entire RO system was **suspended**; **~28% of
   total daily production lost**; pumping to Asir and Jazan cut **30%**; documented cause was
   **pretreatment clogging and unacceptable feedwater quality (high SDI) — not membrane failure**.
   Support with **2008–09 Arabian Gulf** *Cochlodinium polyrikoides*: **weeks to months** of
   shutdowns, **>650 t** fish deaths. **Falsifier:** if Gulf bloom events do not impose production
   loss, the market does not exist here.

4. **It was not the membranes — the correction.** The verified loss in a bloom is **production,
   chemicals and pretreatment overload**, not dead membranes: at Shuqaiq the cause was pretreatment
   clogging / high SDI. Do **not** carry the retired "$15M membrane stockpile" figure. **This slide
   exists to show we follow the evidence, not the drama** — we corrected our own earlier version of
   this story.

5. **Why it happens — it is not the cells (the founding claim).** Damage is done by AOM/TEP
   released when cells **lyse**. The industry's own guide says it: *"the AOM is more important than
   the intact cells."* And the evidence conventional practice misses it: at a **full-scale 300,000 m³/d SWRO
   plant, reported in the peer-reviewed literature** pretreatment removed **~90% of chlorophyll and SDI — but only ~30% of
   TEP.** So "kill the bloom" can make it worse. **Falsifier:** if intact cells, not dissolved AOM,
   drive the fouling, the no-lysis rule is wrong and the product framing collapses.

6. **What Saudi Arabia already has — the concession slide.** **35 smart monitoring buoys** across
   ~3,500 km of coastline — **NCEC environmental monitoring, not plant-intake operations; never
   imply they feed plant forecasting**, and whether that data reaches intake teams is **not
   established**. Separately, **SWA** published a 2025 report, "AI Applications in The Desalination
   Industry," and **KAUST is piloting AI in desalination** (Najat Amin: most implementations "sit
   between validated lab models and site pilots"; Ghaffour names retrofit cost, legacy equipment,
   data quality, specialist shortage). **Name the commercial prior art rather than deny it:**
   **SEAWATCH (Fugro)** already sells desalination intake forecasts with pre-event DAF/dosing
   activation, and **Spectromarine** sells "predictive biofouling control" (vendor material, C).
   **Conclusion: day-level event prediction is solved commercially. We do not pitch that — we predict the site's RISK ourselves and consume any event forecast, then decide.**

7. **The gap — and the narrowest surviving claim.** *"A bloom is coming"* is not a decision. Every
   incumbent either forecasts, or runs **one fixed treatment train** regardless of what is blooming.
   We do **not** claim no one else helps decide: **SEAWATCH** already pairs a forecast with
   pre-event activation, and **Luhede et al. 2025** already applies the act/wait cost threshold to a
   shellfish fishery. The only surviving claim is a **domain transfer (grade D)** — applying
   cost-loss decision theory to an **SWRO intake** with a no-lysis-constrained response menu — and
   it is **not a moat**. **Falsifier:** if operators already select method by species and
   confidence, there is no gap and no product. We searched and did not find it — but we name it as
   the thing that would void our claim.

8. **The product — the controller.** Three parts: (1) a **forecast alert** — *"bloom at intake in
   ~8 h, P = 62%"*, carrying a provenance tag labelled **"Surrogate agreement — self-reported, not
   a calibrated accuracy figure"** (never an accuracy number); (2) the **risk-and-cost decision
   layer** — act or wait; (3) the **no-lysis response menu**, priced for the species. It returns a
   cost index in riyals with an error band, and **logs an auditable decision** — which is also what
   makes a pre-emptive action defensible to a regulator.

9. **The decision rule — the hero slide.** **ACT when p > p*, where p* = 1/(1+R) and
   R = (C_hit − C_mit)/C_fa.** Show it as a picture: a horizontal probability axis, threshold
   marked at ~9% (**valid only while R ≥ 9**), amber "wait" below, cyan "pre-dose" above. Worked
   default: avoided hit **250,000 SAR**, false alarm **25,000 SAR** → **R = 10 → p* ≈ 9.1%**.
   **State the condition on the slide:** because R is a **ratio**, an equal error in both costs
   cancels — what matters is whether the ratio holds. The "act at ~10%" figure holds **only while
   R ≥ 9**; at **R = 2.5 the same rule says WAIT on a 10% signal (p* = 28.6%)**. Mark it
   **ESTIMATED — modelled default, calibrated only from a plant's own records.** Note the threshold
   is **per action**: a cheap reversible coagulant top-up trips at a low p; an expensive,
   hard-to-reverse throttle demands a high one.

10. **The menu is the industry's own five.** The practitioners' reference manual (IOC/UNESCO–IDA
    Guide No. 78, **grade B** — a consensus manual, not A) defines five responses: **① avoid**
    (subsurface / beach-well intake) · **② separate gently** (coagulation + DAF; seawater removal
    only 40–50%) · **③ separate conventionally** (coagulation + granular media filtration — *the
    most commonly used SWRO pretreatment in the world*) · **④ polish** (coagulation + UF/MF; >99%
    cell removal at 0.5–1.5 mg Fe/L) · **⑤ contain** (throttle/pause, suspend chlorination,
    non-oxidizing biocide, CIP after — paired with the plant's toxin barrier and monitoring, **never
    a substitute**). We add no device and flag oxidant **against**. **Honest limits stay on the
    slide:** DAF practical seawater removal only 40–50%; UF needs in-line coagulation; shear can
    *release* AOM.

11. **What we sell, and where the sensing fits (P3).** State plainly: software is the core
    (P0–P2), **plus water-quality sensing (P3)** — sensors the customer fits to **their own buoy**,
    or a **complete monitored buoy** we supply — for plants and countries with **no monitoring
    coverage**. Saudi is **not** the P3 market: it already runs a 35-buoy network (E25). **Honest
    limit:** Spectromarine already sells SWRO water-quality sensing with SCADA integration (E52), so
    we claim **no novel sensor**, and P3 pricing is **ESTIMATED**, per site.

12. **A photo names the species — the detection layer** *(a design proposal, not built)*. A
    satellite gives bloom **concentration**, a buoy gives **point chemistry** — neither gives the
    **species**, and the species decides which of the five responses is right. A phone photo plus an
    image classifier returns a **taxon call**: bloom vs none; among blooms, a buoyant dinoflagellate
    (*Cochlodinium*, *Noctiluca*), diatom, or cyanobacteria. That call feeds **species-aware
    selection** and supplies **labelled events** to the risk layer — cheap, area-wide, taxon-level.
    **State its status on the slide: design proposal, NOT built.** We hold **no accuracy figure of
    our own**; the integration reasoning is grade **D**; it is **not** a laboratory confirmation and
    does **not** replace the plant's toxin monitoring. Grade the prior art from
    `../research/IMAGE_DETECTION_PRIOR_ART.md` — cite it, never an invented figure.

13. **Fishers see it first — validated at where and when, not at what** *(the fisher-intake channel — designed, and built as a local web prototype in `app/`; no fisher enrolled, nothing deployed)* **A working web prototype of this channel exists in the repo (`app/`)**: Arabic-first RTL, opens the phone camera, attaches a coarse position, issues a receipt with the next steps, and shows a community feed — it runs locally with **no backend and nothing leaves the device**; if the room allows, demo it from a phone.. A fishing crew photographs discoloured water at sea
    and reports it to the plant: **our fisher app (prototype) primary**, Telegram bot, WhatsApp Business, SMS/MMS fallback, an
    offline capture queue uploaded on return, and VHF relayed by a shore station. Position and time
    are coarse **by design** — a privacy decision, stated as one. The report is stamped
    **UNVALIDATED** and passes a **corroboration gate**: a lone uncorroborated photo can only bias a
    **cheap reversible action** — never a throttle or shutdown. Verification ladder: **T0** raw
    photo → **T1** second independent vessel → **T2** matched satellite/buoy observation → **T3**
    plant-sample confirmation. **State the honest split on the slide:** fishers are validated at
    **where and when, not at what** — fishers' local ecological knowledge identified ciguatera
    hotspots with **35-fold more toxin-producing dinoflagellate cells** than the areas they called
    cold (Puerto Rico, 21 commercial fishers, with cell counts and fish toxicity testing);
    fishermen's LEK reconstructs historical red-tide severity (Blake et al., *Marine Policy* 2022);
    in the Chile 2016 crisis fishing communities recognised anomalies before official confirmation.
    **But no study validates taxon ID from a fisher's field photograph**, and existing
    citizen-science programmes warn that duckweed is routinely mistaken for cyanobacteria — the
    classifier makes the provisional call and the plant confirms. Screened reports land in a **regional bloom database** and are **pushed to every desalination plant in the area** — one report serves every intake, and the shared map is part of what the fisher gets back. **The channel is not novel — name
    the occupants:** EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app, and
    the PICES-MAFF FishGIS programme in Indonesia — all freshwater-cyanobacteria or red-tide
    public-health reporting, all relying on human expert verification, none feeding a desalination
    intake's pretreatment decision. The only claim that survives is that integration — a **domain
    transfer, grade D**. **Status, never softened: design proposal, NOT built; no fishers enrolled;
    no app published; no accuracy figure of ours.**

14. **How we prove it — or kill it.** Pre-registered tests **T1–T8** on one plant's own records,
    plus decision-layer acceptance tests **D1–D3**: the threshold must move correctly with the cost
    pair, the controller must not churn on noisy probability updates (hysteresis), and **every
    modelled figure must be reproducible from stated inputs.** Kill criteria **K1–K9** written down
    *before* seeing any data. What is **NOT** proven: that our selector improves outcomes — that
    needs a pilot, and we say so on the slide.

15. **The live demo, then the impact and the ask.** The demo is the close: the forecast alert firing
    at **~8 h / P = 62%** (provenance tag = **"Surrogate agreement," self-reported, not an accuracy
    figure**), then dragging the **probability slider** and watching the recommendation flip from
    **WAIT to PRE-DOSE at the threshold** — live, not a screenshot. Then the framing: water security
    as a declared national priority, this being a national program, and a **no-lysis, software-only**
    contribution the **plant operators** (ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima,
    Marubeni, Aljomaih, Metito) can adopt on an existing plant without new construction — with
    **SWIC's incubation program** as the student team's realistic entry point. End on the promise:
    **if the plant's records show no bloom cost, we will report the null result.** Close with the
    ask: one plant's records, under NDA, and a free retrospective in return.

## Design direction

- **Dark, technical, restrained.** Deep navy near-black (#04121f → #0a2233). Light-grey body
  text. One cyan accent (#5fd4ff). **Amber for every caveat and every "not proven"**. Red only
  for genuine danger (lysis, oxidant). Never more than three colours plus neutrals.
- **The grade chip is a design element.** A small A/B/C/D/X badge on every figure. It should be
  visible from the back of the room — it is the deck's signature.
- **The falsifier line is typographically distinct** — set it apart and smaller, in amber, with
  a leading arrow. It must never look like a normal bullet.
- **Slide 9 is the hero.** The threshold axis should be the most striking graphic in the deck.
- **Slide 15 must be legible as a demo, not described as one** — show the alert and the slider.
- No stock photos of water, no clip art, no 3D bevels, no emoji. Sans-serif. Generous whitespace.

## Hard rules — do not violate

1. **Never claim DAY-LEVEL EVENT-forecast skill or accuracy, and never claim event forecasting is
   the missing piece** — it already exists and slide 6 concedes it. **But do state our own
   prediction plainly:** the measured **seasonal risk model** is ours and is reproducible
   (`data/scripts/bloom_event_stats.py`). The forbidden thing is the event-forecast accuracy
   figure, not prediction.
2. **Never claim novelty or exclusivity.** Name **SEAWATCH (Fugro)**, **Spectromarine**,
   **Luhede et al. 2025**. The surviving claim is a domain transfer (grade D) — not a moat.
3. **Never propose, name or compare any physical TREATMENT device or add-on treatment technology.**
   The method set is the plant's own levers — nothing added to the treatment path. **Sensing
   hardware (P3) is a distinct category and IS permitted**: it measures water rather than treating
   it, and it is sold only where monitoring coverage is absent. Never present sensing as treatment.
4. **Never claim "zero TEP", "removes all TEP", or a TEP sensor.** TEP is tracked by surrogates
   (chlorophyll-a, turbidity, UV254, fluorescence) — say so if asked.
5. **Never claim membrane replacement happens because of a bloom.** The documented cause at Shuqaiq
   was pretreatment clogging and unacceptable feedwater quality (high SDI), not membrane failure.
6. **No forecast-accuracy percentage** we cannot cite. The demo field is **"Surrogate agreement —
   self-reported, not a calibrated accuracy figure."**
7. **No savings figure from a plant that has not given us data.** Label every modelled number
   SIMULATED or ESTIMATED.
8. **No market size without a source.** **Operators buy; SWA regulates; SWPC is the gate; SWIC is
   the entry point.** Do not present SWA as the customer.
9. **Never imply endorsement** by SWCC, SWA, MEWA, Monsha'at, KAUST or any university. We have
   alignment and, at most, introductions — not approvals.
10. **Never present R = 10 / p* ≈ 9.1% as measured** — they are a modelled default, and every
    mention carries **valid only while R ≥ 9** (at R = 2.5, p* = 28.6% and the rule says WAIT).
11. **Never claim we control, reduce or optimise the fouling load**, and **never claim the no-lysis
    rule removes the plant's toxin barrier** — it keeps the toxin upstream; the barrier stays.
12. Every number on a slide must be traceable to a named source **or** explicitly marked as ours.
    Do not use "revolutionary", "game-changing", "cutting-edge", "seamless", "disrupting" —
    precision reads as competence; exaggeration reads as inexperience.

## Vision 2030 handling — for a national judging panel

Frame this as **mission fit**, which is what a publicly-funded program is scoring for:
- Water security is a declared national priority under **Vision 2030** and the **National Water
  Strategy 2030**; desalination is the load-bearing pillar of that security.
- The hackathon itself is part of the national water programme — **this entry was built inside
  the program it addresses.**
- The problem is **local**: the Gulf 2008–09 event and the **Shuqaiq 2021** event are Saudi and
  regional, not imported case studies. The demo runs on the **Gulf of Oman / Fujairah** scenario.
- The contribution is **adoptable without new construction** — a software decision layer the
  operating companies can put on an existing plant, which is what a national program can deploy at
  speed.
- It builds **local technical capacity**: a Saudi team, citable evidence, an auditable method.
- **Any Vision 2030 statistic must be re-verified against a primary source before it appears on
  a slide.** If it cannot be verified, describe the priority qualitatively and move on.

## Tone

Plain, direct, unhurried. Short sentences. Write like an engineer defending a design to a
review board. The prevailing emotion should be **discipline**, not excitement: every claim
carries its evidence and its falsifier. Conceding an unknown is the strongest move available —
use it deliberately on slides 4, 6, 7 and 11.

## IF ASKED

- **"Why did you drop your original opening example?"** It was a September 2026 Mediterranean bloom, not a Gulf event, and we are
  entering a Saudi competition; that is not our story to tell here. The specific detail we
  used to hang the loss on — a $15M membrane stockpile that turned out not to be needed — is also
  gone, because we could not stand it up as cleanly as the rest of the deck. We replaced both with
  the Saudi case we can cite end to end: **Shuqaiq, Red Sea, August 2021** (grade A). The lesson is
  unchanged — the loss was production, not membranes — and now the event is ours.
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
- **"So do you forecast, or not?"** Both, at different layers. We **predict the site's seasonal bloom
  risk ourselves** — measured over 28.8 years, reproducible with `data/scripts/bloom_event_stats.py`.
  We do **not** claim day-level event-forecast skill; the event forecast is a commodity we consume.
- **"Are you selling hardware now?"** Software is the core (P0–P2). **P3** is water-quality sensing —
  sensors for the customer's own buoy, or a complete buoy — for plants and countries with **no
  monitoring network**. Saudi already has coverage, so a Saudi buyer takes the software alone.
  Sensing measures; it never treats.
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

Deliver all 15 slides.
