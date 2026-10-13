# Prompt: generate the BloomShield pitch deck with an AI

**Doc-set revision:** v4.8 (Oct 13, 2026) · **Generates:** the 17-slide competition deck (`build_deck.py`).

Copy everything below the line into Gamma / Copilot / ChatGPT / any deck generator.

---

You are generating a **17-slide competition pitch deck** for a project called
**BloomShield**. Output a complete deck, one slide at a time, with a headline and 3–6 short
bullets per slide. Write it as slides — not as an essay. The slide order below is fixed: it
mirrors the deck the team actually presents (`docs/pitch/build_deck.py` → `BloomShield_Pitch.pptx`).

## What BloomShield is (get this exactly right)

BloomShield is a **predict-then-decide** system for seawater reverse-osmosis (SWRO) desalination
plants. **Two layers, both ours:**

1. **PREDICT** — a **seasonal bloom-risk model** measured from 28.8 years of satellite
   chlorophyll-a at the intake box. This is our own prediction, and it is reproducible.
2. **DECIDE** — a **risk-and-cost decision layer** that thresholds that risk against the cost of a
   false alarm versus the cost of being hit: **act or wait?** Then it selects **which method, for
   which species**, from a **no-lysis response menu** drawn from the industry's own practice.

- **An event forecast is a CONSUMED input, not our product** — 7-day intake forecasts already exist
  commercially and are free in this market. We do **not** claim day-level event-forecast skill.
- It is **not** a treatment device and adds **no chemicals and nothing to the treatment path**.
- **Software is the core (P0–P2).** The plant already owns every piece of treatment equipment.
- **P3 — water-quality sensing — is offered** (sensors for the customer's own buoy, or a complete
  buoy) for sites with **no monitoring network**, where the sensor is the enabling step for the
  prediction layer. The one hardware fence that still stands is: **we propose no physical
  TREATMENT device** — nothing added to the process train, nothing to buy there.
- **A detection layer — photo-based bloom identification — is proposed (a design proposal, NOT
  built).** A fisher, boat crew, intake operator or coastal resident photographs discoloured water
  on a phone; an image classifier returns a **taxon call** (bloom vs none; among blooms a buoyant
  dinoflagellate such as *Cochlodinium* or *Noctiluca*, a diatom, or cyanobacteria) that feeds the
  species-aware response selection and supplies labelled events to the risk layer. The reasoning:
  a satellite gives chlorophyll concentration but **not the species**, a buoy gives point chemistry
  but no spatial extent, and the **species** is what decides which of the five responses is
  correct. **Status, never softened: a design proposal, NOT built.** We hold **no accuracy figure
  of our own**; the integration reasoning is ours and is grade **D**. Any classifier performance
  figure belongs to whoever published it, at their grade, and must be attributed and graded
  wherever it appears (`../research/IMAGE_DETECTION_PRIOR_ART.md`). It is **not** a laboratory
  confirmation and does **not** replace the plant's toxin monitoring.
- **The fisher-intake channel** is the fisher angle on that detection layer (slide 15): a fishing
  crew photographs discoloured water at sea and reports it — Telegram bot primary, WhatsApp
  Business, SMS/MMS fallback, an offline capture queue uploaded on return, VHF relayed by a shore
  station. Reports are stamped UNVALIDATED and pass a corroboration gate; the honest split is
  that **fishers are validated at where and when, not at what**. Status identical: design
  proposal, NOT built; no fishers enrolled; no app published.

**The core idea:** a raw forecast says *a bloom is coming* — that is not a decision. Every operator
today either forecasts, or runs one fixed treatment train regardless of what is blooming. The
adjacent space is **occupied, and we name the occupants rather than deny them**:
**SEAWATCH® (Fugro)** sells 7-day desalination intake-water-quality forecasts with pretreatment
"activated before the event arrives" and caution/warning thresholds co-set with operations
(seawatch.ai/industries/desalination; vendor material, grade C); **Spectromarine** sells
"predictive biofouling control … decision enablement, not reporting" (grade C); and
**Luhede et al. 2025** (*Journal of Environmental Management* 373:123288) published the act/wait
cost threshold for HABs (implied c/d = 3/30 ≈ 10%) for a **shellfish fishery**. Never claim novelty or
uniqueness. What survives is only a **domain transfer (grade D)** —
applying cost-loss decision theory to an SWRO intake with a no-lysis-constrained response menu —
and it is **not a moat**. And because a bloom's damage is done by the organic matter released when
cells are **lysed** — the industry's own guide states this in its own words — the response menu
avoids lysis ("don't pop the algae").

**Never name or compare any physical TREATMENT device or add-on treatment technology.** Sensing
hardware is a different category and IS permitted (P3) — it measures water, it does not treat it.
If asked about a treatment device, give the fence above and nothing more.

## Audience

Desalination plant managers, an operator's innovation team, and competition judges at a
university water-technology hackathon in Saudi Arabia. They are technically literate and
**hostile to hype**. Precision reads as competence; exaggeration reads as inexperience.
Roughly half the score is technical and half is commercial viability — so the buyer and the
ceiling must be as precise as the engineering.

## Who buys this (get the buyer exactly right)

- The **buyers are the plant operators and developers** running 25-year build-own-operate
  contracts — **ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy &
  Water, Metito** — whose operations and performance teams decide when to start pretreatment.
- **SWA (Saudi Water Authority)** regulates the sector and runs capital-project procurement — it
  does **not** buy operational software. Never let the deck imply SWA is the customer; that invites
  the answer "we don't buy that."
- **SWPC** is the offtaker and tenders the IWP projects, writing the specs — a **gate, not a buyer**.
- **SWCC**, the incumbent government operator, is reachable via its **Institute for Innovation in
  Water Technologies and Advanced Research**.
- The realistic entry point for a student team is **SWIC's Desalination Technology Incubation and
  Acceleration Program**.
- The commercial universe is about **nine existing IWPs (4.16M m³/d)**, rising with **seven
  planned** — small, and it matches the honest **single-digit-$M ARR** ceiling.
- **Never imply endorsement or approval** by SWCC, SWA, MEWA, Monsha'at, KAUST or any university.
  Alignment with stated priorities only.

## The 17 slides

1. **Title** — BloomShield. Subtitle: *A forecast-aware adaptive pretreatment controller. You
   already know the bloom is coming — we decide what to do about it, and when.* Footer:
   MiyahThon 2026 · Effat University, Jeddah · Pillar 2 (desalination / sustainable production).

2. **This site's bloom window is known** *(the strongest measured fact in the project — lead with
   it)*. Our own analysis of Copernicus CMEMS L3 multi-4 km daily chlorophyll-a for the Fujairah
   intake box (56.8–57.6°E, 24.8–25.6°N), 1998-01-01 to 2026-10-03: **28.8 years, 6,714 valid days**
   of 10,503 (63.9% coverage). Above **5 µg/L**, bloom days are **2.84%** of observed days — about
   **3.13 events a year**; median event **1 day** (longest 13). Every bloom day falls in **Nov–Apr**;
   **May–October records zero *at that threshold*** — stated as threshold-dependent, **not
   absolute**. The headline demo scenario is the largest event on record: a **single-pixel
   63.1 µg/L on 2003-03-06** (spatial mean that day **24.0 µg/L**). Name the reproduction script
   (`python3 data/scripts/bloom_event_stats.py`). Twelve monthly bars, Nov–Apr highlighted.

3. **A bloom shut Shuqaiq's RO system down** *(kicker: "August 2021 — Saudi Red Sea coast")* —
   **Shuqaiq, Red Sea, Saudi Arabia, August 2021** (grade A). A bloom hit the Shuqaiq intake: fish
   kills, discoloured, odorous water. The **entire Shuqaiq RO production system was suspended**;
   **~28% of total daily production was lost**; pumping to **Asir and Jazan was cut 30%**. The
   recorded cause was **pretreatment clogging and unacceptable feedwater quality (high SDI) — not
   membrane failure**. Source: *Desalination & Water Treatment* 252 (2022), peer-reviewed. This is
   the opener — the local, grade-A event that sets the problem.

4. **It was not the membranes** — the correction the deck builds on. The loss in a bloom is
   **production, chemicals and pretreatment overload**, not destroyed membranes: at Shuqaiq 2021 the
   documented cause was **pretreatment clogging / high SDI**, and the same pattern runs through the
   Gulf record. Do **not** carry any "$15M membrane stockpile that turned out not to be needed"
   figure — that opener is retired and that number is gone. Every claim stands on its own evidence.

5. **The Gulf has lived this before** — this is a Gulf problem, not an imported case study.
   **2008–09 Arabian Gulf:** *Cochlodinium polyrikoides*; desalination plants shut for **weeks to
   months**; **>650 t** of fish killed across the Arabian Gulf. The attributed cause was **TEP and
   pretreatment clogging — not membrane death.** The region responded by **adopting DAF and
   ultrafiltration** — a bloom is a design condition on this coast, not a freak. Sources: Richlen
   et al. 2010 (*Harmful Algae*); Li et al. 2016 (*Desalination* 383, KAUST); *Desalination* 2022
   HAB-fouling review.

6. **It is not the cells — it is what they leak** — a bloom's damage is done by the organic matter
   (AOM/TEP) released when cells are **lysed**, not by intact cells, which pretreat easily. At a
   **full-scale 300,000 m³/d SWRO plant**, conventional pretreatment removed **~90% of chlorophyll
   and SDI — but only ~30% of TEP**. The industry's own guide: "broken cells will release AOM …
   the AOM is more important in terms of negative impacts than the intact cells." So "kill the
   bloom" can make things worse. Sources: Meng et al. 2020 (*Water Research* 181:115930); the
   peer-reviewed full-scale 300,000 m³/d study.

7. **No-lysis is a health argument too** — and it protects the toxin barrier. Chlorine lyses cells
   and releases AOM **and intracellular toxins**; the guide says "retaining toxins inside the algal
   cells will improve their removal in SWRO pretreatment processes," allowing "intracellular toxin
   removal upstream of the RO step." **State the limit with equal force:** oxidants *do* degrade
   some toxins — no-lysis is the better default, **not** a toxin-control strategy, and **never** a
   substitute for the plant's toxin barrier.

8. **Prediction and AI are already arriving here** — the concession slide. **SWA** published a 2025
   report, "AI Applications in The Desalination Industry." **KAUST is piloting AI in desalination**
   (Najat Amin: most implementations "sit somewhere between well-validated laboratory models and
   site-specific pilot projects, rather than routine deployment"; Prof. Ghaffour names retrofit
   cost, legacy equipment that will not connect, data quality and a specialist shortage). The
   regional **forecast layer is academically occupied** — the 2026 EO/ML paper forecasts HABs in the
   Arabian Gulf and Sea of Oman. The **35 smart buoys** (~3,500 km, July 2026) belong to the
   **National Center for Environmental Compliance** — **environmental** monitoring, not plant
   operations; whether that data reaches intake teams is not established. **Conclusion: day-level event prediction is solved commercially — we do not pitch that.** We
   predict the site's own seasonal **risk** from measured record, consume any event forecast, and
   sit in the one decision between the forecast and the intake.

9. **The DAF is installed. Someone decides when to switch it on.** — the strongest new argument.
   **Ras Al Khair** (SWCC flagship, the world's largest SWRO) runs **Enflo-DAF plus dual media
   filtration**, installed and available. **Al-Zawrah (FEWA, UAE)** has a DAF "equipped with a
   bypass line … out of service during normal operation," engaged only in red-tide periods. Engage
   or bypass is a **human judgement call, made today, with no decision support** — and that call
   **is the product**: no capex on the treatment side, the same installed asset timed better. State the
   falsifier: *if a plant's logs show its operators already engage the DAF at the right moment —
   catching every costly bloom with few wasted engagements — the decision is already made well, and
   we add nothing.*

10. **What we do not claim** — the fence, before Q&A. We do not claim day-level event-forecast skill (we consume that forecast); our own prediction is the measured seasonal risk model.
    We do not **control, reduce or optimise** the fouling load — we cannot measure it online. There
    is **no TEP sensor** — we use surrogates and say so. We hold **no forecast-accuracy figure** for
    any marine HAB. We have **no plant data, no pilot, no customer, and no endorsement** from any
    Saudi entity. What we sell is narrower and real: **which response, and when.**

11. **Act now, or wait? Decide by expected value** — the money slide. **ACT when `p > p*`**, where
    **`p* = 1/(1+R)`** and **`R = (C_hit − C_mit) / C_fa`**. Worked default (all **modelled /
    ESTIMATED**, never measured): avoided hit **250,000 SAR**, false-alarm cost **25,000 SAR** →
    **R = 10 → p* ≈ 9.1%**. **State the condition on the slide:** this "act at ~10%" headline holds
    **ONLY while R ≥ 9**; at **R = 2.5 the same rule says WAIT on a 10% signal (p* = 28.6%)**. The
    alert carries lead time and a probability, e.g. *"bloom expected at the intake in ~8 h,
    P = 62%"*, with a provenance tag labelled **"Surrogate agreement — self-reported, not a
    calibrated accuracy figure"** (never a forecast-accuracy number).

12. **Five responses — read off the practitioners' guide** — the menu is the industry's, not ours
    (IOC/UNESCO–IDA Guide No. 78, grade B). **① avoid** (subsurface / beach-well intake) · **②
    separate gently** (coagulation + DAF; seawater removal only 40–50%) · **③ separate
    conventionally** (coagulation + granular media — the most widely installed SWRO pretreatment) ·
    **④ polish** (coagulation + UF/MF; >99% cell removal at 0.5–1.5 mg Fe/L) · **⑤ contain**
    (throttle / stop, suspend chlorination, non-oxidizing biocide, CIP after — paired with the
    plant's toxin barrier and monitoring, **never a substitute**). The rejected counterfactual:
    **oxidative lysis** (chlorination, copper, ferrate). No device; oxidant flagged against.

13. **Your own levers — nothing added to the treatment path** — every method the controller
    selects among **already exists in the plant**: subsurface/depth draw · coagulation + DAF ·
    granular media · UF in-line · controlled throttle. **We propose no physical treatment device —
    nothing to buy, nothing to build there.** Then state the **P3** line plainly: *software is the
    core, and where a plant has **no monitoring network at all**, we supply the sensing — sensors
    for **their own buoy**, or **the buoy itself**.* Do not let "no hardware" language contradict P3:
    the fence is on TREATMENT, not on sensing.

14. **A photo names the species — the detection layer** *(a design proposal, not built)*. A
    satellite gives bloom **concentration**, a buoy gives **point chemistry** — neither gives the
    **species**, and the species decides which of the five responses is right. A phone photo plus an
    image classifier returns a **taxon call**: bloom vs none; among blooms, a buoyant dinoflagellate
    (*Cochlodinium*, *Noctiluca*), diatom, or cyanobacteria. That call feeds **species-aware
    selection** and supplies **labelled events** to the risk layer — cheap, area-wide, taxon-level.
    **State its status on the slide: design proposal, NOT built.** We hold **no accuracy figure of
    our own**; the integration reasoning is grade **D**; it is **not** a laboratory confirmation and
    does **not** replace the plant's toxin monitoring. Prior art is graded in
    `../research/IMAGE_DETECTION_PRIOR_ART.md` — cite it, never an invented figure.

15. **Fishers see it first — validated at where and when, not at what** *(a design proposal, not
    built — the fisher-intake channel)*. A fishing crew photographs discoloured water **at sea** and
    reports it to the plant: **Telegram bot primary**, WhatsApp Business, SMS/MMS fallback, an
    offline capture queue uploaded on return, and VHF relayed by a shore station. Position and time
    are coarse **by design** — a privacy decision, stated as one. The report is stamped
    **UNVALIDATED** and passes a **corroboration gate**: a lone uncorroborated photo can only bias a
    **cheap reversible action** — never a throttle or shutdown. Verification ladder: **T0** raw photo
    → **T1** second independent vessel → **T2** matched satellite/buoy observation → **T3**
    plant-sample confirmation. **The honest split:** fishers are validated at where and when, not at
    what — fishers' local ecological knowledge identified ciguatera hotspots with **35-fold more
    toxin-producing dinoflagellate cells** than the areas they called cold (Puerto Rico, 21
    commercial fishers, with cell counts and fish toxicity testing); fishermen's LEK reconstructs
    historical red-tide severity (Blake et al., *Marine Policy* 2022); in the Chile 2016 crisis
    fishing communities recognised anomalies before official confirmation. **But no study validates
    taxon ID from a fisher's field photograph**, and existing citizen-science programmes warn that
    duckweed is routinely mistaken for cyanobacteria — the classifier makes the provisional call and
    the plant confirms. **The channel is not novel — name the occupants:** EPA bloomWatch, UKCEH
    Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app, and the PICES-MAFF FishGIS programme in
    Indonesia — all freshwater-cyanobacteria or red-tide public-health reporting, all relying on
    human expert verification of photos, none feeding a desalination intake's pretreatment decision.
    The only claim that survives is that integration — a **domain transfer, grade D**. **Status:
    design proposal, NOT built; no fishers enrolled; no app published; no accuracy figure of ours.**

16. **How we prove it — or kill it** — pre-registered tests on one plant's own records; we beat the
    naive baseline, or we report the null. Kill criteria are written down **before** we see any data
    (K2: if the records show no bloom cost, we report the null and stop selling avoided cost). What
    is **NOT** proven: that our selector improves outcomes — that needs a pilot, and we say so.

17. **One plant. One dataset. Then we know.** — the ask. P0 Retrospective: **SAR 60–120k (est.)** —
    what did your last bloom actually cost, on your own records, under NDA, free first. P1 Copilot:
    **SAR 15–35k / plant / month (est.)** — the recurring decision layer. Ceiling, honestly:
    **10–20 Gulf plants ≈ a single-digit-$M ARR business.** The ask now: one plant's **12–24 months
    of production, dosing, CIP and turbidity records — under NDA.** Money asked at this stage: prize
    / grant funding for **~$150–600 of compute** — not a product sale.

## Design direction

- **Dark, technical, restrained.** Deep navy background (near-black, e.g. #04121f → #0a2233
  gradient), white/light-grey body text, one cyan accent (e.g. #5fd4ff) used sparingly.
- **Big numbers as visual anchors.** Where a slide has a statistic (`28.8 years`, `6,714 days`,
  `2.84%`, `63.1 µg/L`, `28%`, `90% vs 30%`, `35 buoys`, **`R = 10 / p* ≈ 9% (R ≥ 9)`**), show it
  large as a stat card rather than burying it in a sentence. There is no `$15M` card — that figure
  is retired.
- **Show the decision rule as a visual (slide 11).** A horizontal probability axis with the
  threshold `p*` marked (~9%; **valid only while R ≥ 9**) and the recommendation flipping across it
  — amber ("wait") on the low side, cyan ("pre-dose") on the high side. Mark the R = 2.5 reversal
  point (p* = 28.6%) in red.
- **Amber** for caveats and "what is not proven". **Red** only for genuine danger (lysis, oxidant).
  Never more than three colours plus neutrals.
- Generous whitespace. No clip-art, no stock photos of water, no 3D bevels, no drop shadows, no
  emoji. Sans-serif throughout.
- One idea per slide. If a bullet needs two sentences, cut it.

## Hard rules — do not violate

1. **Never claim DAY-LEVEL EVENT-forecast skill or accuracy, and never claim event forecasting is
   the missing piece** — Saudi Arabia and commercial vendors already do it, and slide 8 concedes
   this. **But do state our own prediction plainly:** the measured **seasonal risk model** is ours
   and is reproducible. The forbidden claim is the event-forecast accuracy figure, not prediction
   itself.
2. **Never claim novelty or exclusivity.** Name the prior art: **SEAWATCH (Fugro)**,
   **Spectromarine**, **Luhede et al. 2025**. The only surviving claim is a **domain transfer
   (grade D)** — and it is **not a moat**.
3. **Never propose, name or compare any physical TREATMENT device or add-on treatment technology.**
   The method set is the plant's own levers — nothing added to the treatment path. **Sensing
   hardware (P3) is allowed and distinct**: it measures water rather than treating it, and it is
   offered for sites with no monitoring coverage. Never present P3 as treatment equipment.
4. **Never claim "zero TEP" or "removes all TEP,"** and never claim a TEP sensor. TEP is measured by
   surrogates (chlorophyll-a, turbidity, UV254, fluorescence) — say so if asked.
5. **Never claim membrane replacement happens because of a bloom.** The documented cause at Shuqaiq
   was pretreatment clogging and unacceptable feedwater quality (high SDI), not membrane failure.
6. **No forecast-accuracy percentage.** The demo field is labelled **"Surrogate agreement —
   self-reported, not a calibrated accuracy figure"** and must never be presented as accuracy.
7. **No savings figure from a plant that has not given us data.** Label everything modelled as
   SIMULATED or ESTIMATED.
8. **No market size without a source.** Do not describe SWA as the customer; operators buy, SWA
   regulates, SWPC is the gate. No implied endorsement by SWCC, SWA, MEWA, Monsha'at, KAUST or any
   university — alignment with stated priorities only.
9. **Do not say "algae killer" or "kill the bloom"** as our approach. Lysis is the thing we avoid.
10. **Never present the default decision threshold as measured.** `R = 10` and `p* ≈ 9.1%` are a
    modelled default — mark them ESTIMATED, and carry the condition **valid only while R ≥ 9**
    (at R = 2.5, p* = 28.6% and the same rule says WAIT). Every cost figure is MODELLED.
11. **Never claim we control, reduce or optimise the fouling load**, and **never claim the no-lysis
    rule removes the plant's toxin barrier** — it keeps the toxin upstream; the barrier stays.
12. Every number on a slide must be traceable to a named source or explicitly marked as our own
    estimate. Never carry a claim without its evidence.

## Tone

Plain, direct, unhurried. Short sentences. No marketing adjectives ("revolutionary",
"game-changing", "cutting-edge", "seamless", "disrupting"). Conceding what we do not know is a
feature of this deck, not a weakness — the audience trusts the team that says "this part is
unproven".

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
- **"So do you forecast, or not?"** Both, at different layers. We **predict the site's seasonal
  bloom risk ourselves** — measured, 28.8 years, reproducible with `data/scripts/bloom_event_stats.py`.
  We do **not** claim day-level event-forecast skill: a persistence forecast from this record does
  **not** beat a seasonal baseline (Brier skill score negative at every lead time), which is exactly
  why we keep our claim at the risk layer. The day-level event forecast is a commodity we consume.
- **"Are you selling hardware now?"** Software is the core (P0–P2). **P3** is water-quality sensing —
  sensors for the customer's own buoy, or a complete buoy — for plants and countries with **no
  monitoring network**. In Saudi you already have coverage (35 buoys), so a Saudi buyer would take
  the software alone. And to be clear: sensing measures; it never treats.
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
- **"Does this app exist?"** No. **No fisher is enrolled, no channel is connected, and no app is
  published** — the fisher-intake channel is a design proposal, like the detection layer itself.

Deliver all 17 slides.
