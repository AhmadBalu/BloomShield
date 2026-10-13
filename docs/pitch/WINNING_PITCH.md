# BloomShield — THE WINNING PITCH (v4.3)
## MiyahThon 2026 · Pillar 2 (desalination / sustainable production) · the single authoritative pitch artefact

**Date:** Oct 12, 2026 · **Status:** v4.3 · **Team:** 4 students, Effat University, Jeddah
**Authority:** every deck, prompt, demo caption and Q&A note in this repo defers to THIS file.
If a document contradicts this file, this file wins and the other document is corrected.

**Doc-set revision:** v4.8 (Oct 13, 2026) — this pitch's own content is at v4.3 (its last-revised marker); the v4.4–v4.6 sweeps applied documentation-alignment edits only, not pitch content; v4.7 added the detection layer (slide 14); v4.8 adds the fisher-intake channel (slide 15).

**v4.8 change (fisher-intake channel).** The deck is now **17 slides**. Slide 15 adds the
**fisher channel** to the detection layer: a fishing crew photographs discoloured water at sea
and reports it to the plant — **Telegram bot primary, WhatsApp Business, SMS/MMS fallback, an
offline capture queue uploaded on return, and VHF relayed by a shore station.** Position and
time are coarse **BY DESIGN** — a privacy decision, stated as one. The pipeline stamps the
report **UNVALIDATED**, applies a **corroboration gate**, and a lone uncorroborated photo can
only bias a **cheap reversible action** — never a throttle or shutdown. A verification ladder
runs **T0** raw photo → **T1** second independent vessel → **T2** matched satellite/buoy
observation → **T3** plant-sample confirmation. **The honest split, carried with equal force:
fishers are validated at where and when, not at what.** Fishers' local ecological knowledge
identified ciguatera hotspots with **35-fold more toxin-producing dinoflagellate cells** than
the areas they called cold (Puerto Rico, 21 commercial fishers, with cell counts and fish
toxicity testing); fishermen's LEK reconstructs historical red-tide severity (Blake et al.,
*Marine Policy* 2022); in the Chile 2016 crisis fishing communities recognised anomalies before
official confirmation. But **no study validates taxon ID from a fisher's field photograph**, and
existing citizen-science programmes warn that duckweed is routinely mistaken for cyanobacteria —
the classifier makes the provisional call and the plant confirms. The channel is **not novel** —
name the occupants rather than deny them: **EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER,
Mote Marine's CSIC app, and the PICES-MAFF FishGIS programme in Indonesia**, which put
smartphone reporting tools directly in small-scale fishers' hands. All are
freshwater-cyanobacteria or red-tide public-health reporting, all rely on human expert
verification of photos, and none feeds a desalination intake's pretreatment decision. The only
claim that survives is that integration, and it is a domain transfer, grade **D**. **Status,
never softened: design proposal, NOT built; no fishers enrolled; no app published; no accuracy
figure of ours; a photo call is not a laboratory confirmation and does not replace the plant's
toxin monitoring.**

**v4.7 change (detection layer).** The deck was **16 slides**. Slide 14 added the **detection
layer** — **photo-based bloom identification**: a fisher, boat crew, intake operator or coastal
resident photographs discoloured water on a phone, and an image classifier returns a **taxon
call** (bloom vs none; among blooms a buoyant dinoflagellate such as *Cochlodinium* or
*Noctiluca*, a diatom, or cyanobacteria) that feeds the **species-aware response selection** and
supplies labelled events to the risk layer. The reasoning: a satellite gives chlorophyll
concentration but not the species, a buoy gives point chemistry but no spatial extent, and the
species is what decides which of the five responses is correct. **Status, never softened: this
is a design proposal, NOT built.** We hold **no accuracy figure of our own**; the integration
reasoning is ours and is grade **D**. Any classifier performance figure belongs to whoever
published it, at their grade, and must be attributed and graded wherever it appears
(`../research/IMAGE_DETECTION_PRIOR_ART.md`). It is **not** a laboratory confirmation and does
**not** replace the plant's toxin monitoring.

**v4.3 changes:** the deck grew to **15 slides** in v4.3 (now **17** — see the v4.7/v4.8 changes
above), rebuilt to carry two new arguments — the
**DAF-bypass decision** (slide 9, the strongest new argument) and **market reality** (slide 8,
the four concessions). The measured-window slide (slide 2) is retained unchanged: it is the
strongest measured fact we hold. The spoken script below is cut to the 17-slide deck.

**v4.5 change (de-foreignisation).** The opening event was a **foreign, single-country**
shutdown series carried by a foreign business publication, and the strongest A-grade TEP row
named a foreign plant. For a Saudi panel this is an acceptance risk, so the pitch **re-anchors
on Saudi Arabia's own event — Shuqaiq, Red Sea, August 2021** (E28) — supported by the
**2008–09 Arabian Gulf** record (E5). No finding was deleted: the "it was not the membranes"
argument now rests on Shuqaiq's documented cause (pretreatment clogging, high SDI) plus the
full-scale ~90% chlorophyll/SDI vs ~30% TEP result, whose site is now described generically.
Evidence entries E6/E7/E8 are retired (see `../research/EVIDENCE_LEDGER.md` §8 C19).

**Event-date flag (do not print a date on a slide without it):** the MiyahThon final is in
Jeddah in **December 2026**, but sources disagree — one SWIC page says **Dec 14–16**, a second
says **Dec 8–10** (with ceremonial close Dec 10). **Unconfirmed — confirm in writing with SWIC
before any date goes on a slide or into a booking.** (The team also has an AquaSentinel clash
around Dec 8–10.)

**The one rule that governs every sentence below:** we sell **response timing and avoided
production loss**. We do **not** claim to control, reduce or optimise the fouling load (C14).
Any line in this file that could be read as a fouling-control claim is a bug — report it.

---

## 1. THE THESIS — one sentence a judge will remember

> **A bloom does not have to break your membranes to cost you money — BloomShield takes the
> bloom forecast your plant already receives and turns it into the one decision the forecast
> leaves out: which of the five industry-standard responses to run, and when.**

*(Spoken short form, for the title slide and the hallway: "You already know the bloom is coming.
We tell you what to do about it — and when.")*

**The sharpest single framing (slide 9):** the Gulf's plants already own the hardware. Ras Al
Khair runs Enflo-DAF plus dual media filtration; Al-Zawrah's DAF sits on a bypass line and is
"out of service during normal operation," engaged only in red-tide periods. **Somebody decides
when to switch it on — today, by judgement, with no decision support. That decision is the
product.** No capex on the treatment side: the same installed asset, timed better. (Sensing hardware is available separately, for sites with no monitoring network.)

Why this wins the room: it concedes prediction on its face, it claims no device, it claims no
fouling control, and it names the product as a *decision*. It is the narrowest true claim we
hold, and it is the one the hostile process engineer would let stand.

---

## 2. THE 17-SLIDE DECK

> Convention for this section: **[grade]** = evidence-ledger grade (A/B/C/D/X). **SIMULATED** =
> modelled from literature defaults, not from any plant's data. **VISUAL** = instruction to the
> deck builder (`build_deck.py`, which renders this section via headless chromium to
> `BloomShield_Pitch.pptx`). Every number on a slide appears in `../research/EVIDENCE_LEDGER.md`
> or carries a SIMULATED chip.

### SLIDE 1 — TITLE

**Headline:** **BloomShield — the response-timing decision layer for SWRO intakes**

**Support lines**
- A forecast-aware adaptive pretreatment controller. **No chemicals, no treatment device** — software, plus **water-quality sensing (P3) for sites that have no monitoring coverage**. We add nothing to the treatment path.
- **We predict, then we decide — two layers, both ours.** We predict the site's bloom risk from 28.8 years of our own measured satellite record, then the cost-loss rule turns that risk into act-or-wait. Where a plant already receives an event forecast, we **consume** it to sharpen the prediction. **We do not claim day-level event-forecast skill.**
- We sell **response timing and avoided production loss.** We do **not** claim to control, reduce or optimise the fouling load.
- Pillar 2 — desalination / sustainable production. Team of four students, Effat University, Jeddah.
- Every figure in this deck is graded or labelled **SIMULATED**. Ask us for the source of any number.

**VISUAL:** dark title card; the wordmark; the thesis line in one large sentence. No stock ocean imagery, no blue-gradient cliché — this is an engineering room, not a holiday advert.

---

### SLIDE 2 — THE MEASURED BLOOM WINDOW (retained — our strongest measured fact)

**Headline:** **This site's bloom window is known.**

**Support lines**
- **Our own analysis of the site's record.** Copernicus CMEMS L3 multi-4 km daily chlorophyll-a, Fujairah box (56.8–57.6°E, 24.8–25.6°N), **1998–01–01 to 2026–10–03** — **28.8 years, 6,714 valid days** of 10,503 (63.9% coverage). **[A — our own computation; reproduce with `data/scripts/bloom_event_stats.py`]**
- **Bloom days above 5 µg/L are 2.84% of observed days — about 3.13 events a year.** Median event duration **1 day**; longest 13.
- **Above 5 µg/L, every bloom day in 28.8 years falls in Nov–Apr. May–October records zero at that threshold** — we state it as threshold-dependent, not absolute: a weak Jun–Oct signal appears near the detection floor (≤1 µg/L), and published work on this sea reports a second, summer bloom. (Bloom days by month at CHL > 5: Jan 17, Feb 95, Mar 56, Apr 9, Nov 10, Dec 4; May–Oct 0.)
- Record single-pixel max **63.1 µg/L** (2003-03-06); spatial-mean max **24.0 µg/L**.
- **Why it matters:** the decision window is **days**, and the season is **known** — which is exactly what a timing rule can exploit.

**VISUAL:** twelve monthly bars, Nov–Apr highlighted, May–Oct grey at zero. The measured numbers in large type. The reproduction script named on the slide. This slide is the reason a judge should believe any of the rest.

---

### SLIDE 3 — THE EVENT THAT SET THE PROBLEM

**Headline:** **In August 2021, a bloom shut down the Shuqaiq RO system — on Saudi Arabia's own Red Sea coast.**

**Support lines**
- A bloom hit the **Shuqaiq** intake: fish kills and discoloured, odorous water at the source. **[A]** *(*Desal. Water Treat.* 252 (2022), E28)*
- The **entire Shuqaiq RO production system was suspended**. **[A]** *(E28)*
- **~28% of total daily production** was lost, and pumping to the **Asir and Jazan** regions was cut **30%**. **[A]** *(E28)*
- The documented cause: **clogging of the pretreatment systems and unacceptable feedwater quality (high SDI)** — not destroyed membranes. **[A]** *(E28)*

**VISUAL:** a map of the Saudi Red Sea coast with the Shuqaiq marker; the two loss figures as large stat cards. Restrained — the numbers carry the drama, the design does not.

---

### SLIDE 4 — WHAT IT ACTUALLY COST — AND THE CORRECTION WE MADE TO OUR OWN STORY

**Headline:** **It was not the membranes. The production didn't survive.**

**Support lines**
- Shuqaiq's documented cause was **pretreatment clogging and unacceptable feedwater quality** — the RO train could not keep up with the load, so the plant shut down. **[A]** *(E28)*
- The verified loss was **production, chemicals and pretreatment overload** — not dead membranes. **[D — our synthesis, E20]**
- The regional record agrees: the **2008–09 Arabian Gulf** bloom closed desalination plants for **weeks to months**, attributed to TEP/pretreatment clogging, not membrane death. **[A/B]** *(Richlen et al. 2010, E5; Li et al. 2016, E4)*
- **Correction:** our earlier pitch blamed membrane death on a bloom. The plant-level record contradicts that. We changed the claim, not the event.

**VISUAL:** a two-bar contrast — left bar "loss that was failed membranes: none documented"; right bar "production lost: ~28% of daily output (Shuqaiq)". Across the top, a red-ink correction arrow crossing out our own earlier slide title. The correction is the credibility, not the embarrassment.

---

### SLIDE 5 — WHY IT IS A GULF PROBLEM, NOT AN IMPORTED ONE

**Headline:** **The Gulf has lived this before — and it will again.**

**Support lines**
- **2008–09 Arabian Gulf** *Cochlodinium polykrikoides*: desalination plants shut for **weeks to months**; **>650 t** fish deaths. **[A/B]** *(Richlen et al. 2010, E5)*
- The Gulf/Red-Sea literature attributes those shutdowns to **TEP and pretreatment clogging**, not membrane death. **[A]** *(Li et al. 2016, *Desalination* 383, KAUST, E4)*
- The 2022 *Desalination* review confirms **DAF/UF adoption rose across the region after 2008–09** — the sector treated the bloom as a design condition. **[A]** *(E43)*
- Cause, in every documented case: **pretreatment clogging and unacceptable feedwater quality — not dead membranes.**

**VISUAL:** Gulf + Red Sea map with the 2008–09 markers; the fish-death and shutdown-duration figures as large stat cards.

> Note on the 2008–09 loss figure: "70+ plants offline, >$200,000/plant/day" circulates in secondary sources. That is **grade C and UNVERIFIED — do not put it on a slide** unaided.

---

### SLIDE 6 — WHY IT IS NOT THE CELLS

**Headline:** **The damage is done by what a burst cell releases — not by the cell.**

**Support lines**
- **TEP is a primary RO biofoulant**; it forms from acidic polysaccharides released by algae and bacteria. **[A]** *(Meng et al. 2020, Water Research 181:115930, E1)*
- A full-scale **300,000 m³/d Mediterranean SWRO plant**, reported in the peer-reviewed literature: conventional pretreatment cut chlorophyll and SDI by ~**90%**, but TEP by only ~**30%**. **[A]** *(E2)*
- The industry's own guide: "**broken cells will release AOM, causing downstream fouling. The AOM is more important in terms of negative impacts than the intact cells.**" **[B]** *(IOC/UNESCO–IDA Guide No. 78, Ch.9 §9.11, p.307, E30)*
- Therefore the **no-lysis rule**: we never select an oxidant (chlorination, copper, ferrate). It is the **rejected counterfactual**.
- Honest limit: this is a design rule to avoid making the load worse — **it is not a claim that we reduce the load** (C14).

**VISUAL:** one diagram — intact cell labelled "remove as a particle"; a burst cell spilling AOM/TEP into the feed line with an arrow toward the membrane. One cited line of the guide quote beneath.

---

### SLIDE 7 — THE PUBLIC-HEALTH CASE FOR NO-LYSIS (A STRENGTH) — AND ITS LIMIT

**Headline:** **Suspending oxidant during a bloom keeps the toxin inside the cell — where pretreatment can remove it.**

**Support lines**
- The guide is explicit in **three places**: chlorine lysis "may result in the lysis of algal cells and release of AOM … that can promote biofouling **or release of intracellular toxins. Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**" **[B]** *(Ch.6 §6.2, p.200, E39)*
- "…reduce downstream fouling **and retain toxins intracellularly**." **[B]** *(Ch.6 §6.6, p.199, E39)*
- "This allows **intracellular toxin removal upstream of the RO step**." **[B]** *(Ch.8 §8.3, p.228, E39)*
- This is a **public-health argument, not a fouling convenience** — it closes our largest hostile-review objection (utility risk, C10).
- **THE LIMIT, stated on the slide:** oxidants *do* degrade some toxins — ozonation significantly reduced (did not eliminate) brevetoxin; distribution chlorination adds a barrier for saxitoxin. **No-lysis is the better default, not a toxin-control strategy.** **[B]** *(E40)*
- We never claim no-lysis removes the plant's toxin barrier (forbidden claim #11 / guardrail **G-n**).

**VISUAL:** the three guide quotes stacked, each with its page cite. Beneath, in bold reverse-type: "**This does NOT remove the toxin barrier — it keeps it, upstream.**" A small "G-n guardrail" tag in the corner.

---

### SLIDE 8 — MARKET REALITY: WHAT ALREADY EXISTS HERE, CONCEDED PLAINLY

**Headline:** **Prediction and AI are already arriving here.**

**Support lines**
- **SWA** published a 2025 report, **"AI Applications in The Desalination Industry"** — the operator is already looking at AI. **[B]** *(Arab News, 14 Sep 2026)*
- **KAUST is piloting AI in desalination.** Najat Amin: most implementations "**sit somewhere between well-validated laboratory models and site-specific pilot projects, rather than routine deployment.**" Prof. Noreddine Ghaffour names the obstacles: retrofit cost and complexity, "older equipment and systems that may not easily connect with modern AI tools," the need for accurate consistent data, and a specialist shortage. **[B]**
- (Context, stated as reported: a Jeddah example cites AI monitoring cutting power **7%**, chemicals **15%**, and raising production **8%** — attribute it, do not adopt it as ours.)
- **The regional forecast layer is academically occupied:** the 2026 paper "**Earth Observation-Based Machine learning for operational forecasting of harmful algal blooms in the Arabian Gulf and Sea of Oman**" takes that lane. Our own `gulf_oman` data was chosen to mirror its input set. **[B]**
- **The 35 smart buoys** (~3,500 km, completed July 2026) belong to the **National Center for Environmental Compliance (NCEC)** — **environmental** monitoring, **not plant operations**. **Whether that data reaches SWCC/SWA intake teams is NOT established.** **[B — do not imply it does]**
- **So we pitch neither the day-level event forecast, nor plant-wide AI, nor fouling control.** We sit in the one decision between the forecast and the intake.

**VISUAL:** a row of concession cards — SWA 2025 report · KAUST pilot · 2026 EO/ML paper · NCEC buoys (labelled "environmental, not operational"). The concession is the design — do not soften it. The closing line in reverse type.

---

### SLIDE 9 — THE DAF-BYPASS DECISION (THE STRONGEST NEW ARGUMENT)

**Headline:** **The DAF is installed. Someone decides when to switch it on.**

**Support lines**
- **Ras Al Khair** — SWCC's flagship, the **world's largest SWRO** — runs **Enflo-DAF plus dual media filtration**. Installed and available. **[B]** *(IWA Water Practice & Technology 7(4), "SWRO pre-treatment design and operation using Enflo-DAF technology")*
- **Al-Zawrah (FEWA, UAE):** the DAF "**is equipped with a bypass line and will be out of service during normal operation**" — engaged **only during red-tide periods**. **[B]** *(IDA paper, "AL-ZA WRAH NEW 10 MIGD SWRO DESALINATION PLANT")*
- **The Desalination 2022 review** "Fouling control in SWRO desalination during harmful algal blooms" confirms **DAF/UF adoption rose after the 2008–09 Middle East HABs**, and names the future direction as "**intelligent monitoring and prediction of HABs**."
- **The product:** engage-or-bypass is a **human judgement call, made today, with no decision support.** That call **is** the product — **no hardware, no capex**; the same installed asset, **timed better**.
- **What would falsify it (state it here, on the slide, with equal force):** if a plant's logs show its operators **already** engage the DAF at the right moment — catching every costly bloom with few wasted engagements — then the decision is already made well, and we add nothing.

**VISUAL:** two cards (Ras Al Khair / Al-Zawrah) above a single clean "engage ⇄ bypass" toggle motif. Beneath, the falsifier in a bordered box, in the caution colour. No hardware renders — the point is the *absence* of new hardware.

> This is the slide that converts "another forecast model" into "a decision you already make badly." Rehearse the falsifier — offering it first is what makes the argument credible.

---

### SLIDE 10 — WHAT WE DO NOT CLAIM (THE FENCE, BEFORE Q&A)

**Headline:** **What we do not claim.**

**Support lines**
- **We predict, then we decide.**
- We do not **control, reduce or optimise** your fouling load — we cannot measure it online, and we will not pretend otherwise.
- There is **no TEP sensor.** We use surrogates and say so.
- We hold **no event-forecast-accuracy figure** — for any marine HAB, anywhere. Our seasonal risk model is measured and reproducible; a day-level skill claim is not ours to make.
- We have **no plant data, no pilot, no customer, and no endorsement** from any Saudi entity.
- **What we do sell is narrower, and real: which response, and when.**

**VISUAL:** reverse-type list; the closing line in the accent colour.

---

### SLIDE 11 — THE PRODUCT AND THE DECISION RULE (THE MONEY SLIDE)

**Headline:** **Act when p > p\* = 1/(1+R), where R = (C_hit − C_mit)/C_fa.**

**Support lines**
- **The alert:** *"Bloom expected to reach the intake in ~8 h, P = 62%."* A raw forecast gives no lead time, no probability, no decision.
- **Default (all SIMULATED):** C_mit = 281,894 SAR; C_hit = 531,894 (= C_mit + 250,000); C_fa = **25,000 SAR** → **R = 10 → p\* ≈ 9.1%.** *(SIMULATED)*
- **ON THE SLIDE, beside p\*:** *"**This holds ONLY while R ≥ ~9.** At R = 2.5, p\* = 28.6% and the same rule says **WAIT** on a 10% signal."*
- **Why the threshold is low:** the payoff is **asymmetric** — the hit costs ~10× a false alarm — so a modest probability justifies a cheap, reversible pre-dose. The threshold moves **per action**: a cheap coagulant top-up fires early (low C_fa); a throttle or shutdown must demand a much higher p (high C_fa).
- We **cannot calibrate** C_hit, C_mit or C_fa without **one plant's** bloom + CIP + chemical + production records. Until then every figure here is a modelled default, and the sensitivity is shown next to the point estimate — never instead of it.

**VISUAL:** the decision gauge — probability on the x-axis, ACT/WAIT split at p\*. Slider marker at 62% (ACT). A shaded band showing the **R ≥ 9** region and the **R = 2.5 reversal point** marked in red. A **MODELLED** chip on every number. This is the slide the whole pitch resolves to.

---

### SLIDE 12 — THE FIVE RESPONSES (THE INDUSTRY'S OWN)

**Headline:** **Five responses, straight from the industry's reference manual — none of them ours.**

**Support lines**
1. **Subsurface / beach-well intake — *avoid*.** Nearly all algae removed, SDI −75–90%, opex −5 to −30%. **[A]** *(Missimer et al. 2013, Desalination 322:37–51, E29)* — but it is a **capital project: years, not hours.**
2. **Coagulation + DAF — *separate gently*.** Seawater practical removal only **40–50%** (as low as 40%); full-scale seawater experience "very limited". **[B]** *(E31)*
3. **Coagulation + granular media filtration — *separate conventionally*.** The **most commonly used SWRO pretreatment today**; algal removal **20–90%+**. **[B]** *(E32)*
4. **Coagulation + UF/MF — *polish* the residual.** **>99% cell removal**; in-line coagulation **0.5–1.5 mg Fe/L**. **[B]** *(E33)*
5. **Containment — *throttle or stop*.** Suspend chlorination, non-oxidizing biocide (**DBNPA**), **CIP afterwards**. **[B]** *(E35)* — *suspending chlorination is paired with the plant's toxin barrier and toxin monitoring, never a substitute for them (ledger #11 / G-n).*
- **Rejected counterfactual:** oxidative lysis (chlorination, copper, ferrate). *(IOC/UNESCO–IDA Guide No. 78, Ch.9 — grade B: consensus manual, NOT grade A. Say so if asked.)*

**VISUAL:** five cards in a row, each carrying its **action word** (avoid / separate gently / separate conventionally / polish / contain) and one honest limit line. A sixth greyed-out card: **"oxidative lysis — REJECTED."** No hardware renders.

---

### SLIDE 13 — THE METHOD SET: YOUR OWN LEVERS, NO NEW HARDWARE

**Headline:** **Every method the controller selects among already exists in the plant.**

**Support lines**
- Subsurface/depth draw · coagulation + DAF · granular media · UF in-line · controlled throttle.
- **We propose no physical treatment device.** Every lever already belongs to the plant.
- That is why **the treatment answer needs no capex** — the levers are already installed. Where a plant has **no monitoring network at all**, we can supply the sensing (P3) as an add-on.

**VISUAL:** the five method chips with one-line descriptors; the oxidant chip greyed and flagged against (lysis adds foulant). No device renders.

---

### SLIDE 14 — THE DETECTION LAYER: A PHOTO NAMES THE SPECIES *(design proposal — not built)*

**Headline:** **A satellite gives the bloom. It does not give the species — and the species decides the response.**

**Support lines**
- A satellite returns chlorophyll **concentration**; a buoy returns **point chemistry**. Neither returns the **species**, and the species is what decides which of the industry's five responses is correct.
- **The layer:** a fisher, boat crew, intake operator or coastal resident **photographs discoloured water on a phone**, and an **image classifier** returns a **taxon call** — *bloom vs none*; among blooms, a buoyant dinoflagellate (*Cochlodinium*, *Noctiluca*), a diatom, or cyanobacteria.
- That call **feeds species-aware response selection** and supplies **labelled events** to the risk layer. A photograph is cheap, area-wide and taxon-level.
- **Status, stated plainly — and never softened: a design proposal, NOT built.** We hold **no accuracy figure of our own**; the integration reasoning is ours and is grade **D**. Any classifier performance figure belongs to whoever published it, at their grade, and is attributed and graded wherever it appears (`../research/IMAGE_DETECTION_PRIOR_ART.md`). It is **not** a laboratory confirmation and does **not** replace the plant's toxin monitoring.

**VISUAL:** a phone-frame motif with a discoloured-water photo and a taxon chip beneath it, wired by an arrow into the five response cards from the menu slide. A greyed **"not built"** tag on the classifier block. No stock ocean imagery.

---

### SLIDE 15 — THE FISHER-INTAKE CHANNEL *(design proposal — not built)*

**Headline:** **Fishers see it first — validated at where and when, not at what.**

**Support lines**
- **The channel:** a fishing crew photographs discoloured water at sea and reports it to the plant — **Telegram bot primary, WhatsApp Business, SMS/MMS fallback, an offline capture queue uploaded on return, and VHF relayed by a shore station.** Position and time are coarse **BY DESIGN** — a privacy decision, stated as one. **[D]**
- The report is stamped **UNVALIDATED** and passes a **corroboration gate**: a lone uncorroborated photo can only bias a **cheap reversible action** — never a throttle or shutdown. Verification ladder: **T0** raw photo → **T1** second independent vessel → **T2** matched satellite/buoy observation → **T3** plant-sample confirmation. **[D]**
- **The honest split — fishers are validated at where and when, not at what.** Fishers' local ecological knowledge identified ciguatera hotspots with **35-fold more toxin-producing dinoflagellate cells** than the areas they called cold (Puerto Rico, 21 commercial fishers, with cell counts and fish toxicity testing). **[A]** *(peer-reviewed)*
- Fishermen's LEK reconstructs historical red-tide severity (Blake et al., *Marine Policy* 2022); in the **Chile 2016** crisis fishing communities recognised anomalies before official confirmation. **[B]**
- **The limit, stated with equal force:** **no study validates taxon ID from a fisher's field photograph**, and existing citizen-science programmes warn that **duckweed is routinely mistaken for cyanobacteria**. The classifier makes the provisional call; the plant confirms. **[D]**
- **The channel is not novel — name the occupants:** **EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, Mote Marine's CSIC app, and the PICES-MAFF FishGIS programme in Indonesia.** All are freshwater-cyanobacteria or red-tide public-health reporting, all rely on human expert verification of photos, and **none feeds a desalination intake's pretreatment decision**. The only claim that survives is that integration — a **domain transfer, grade D**, not a moat.
- **Status, never softened: design proposal, NOT built.** No fishers enrolled, no app published, no accuracy figure of ours; a photo call is not a laboratory confirmation and does **not** replace the plant's toxin monitoring.

**VISUAL:** a phone-frame motif with a discoloured-water photo, a UNVALIDATED stamp chip, and the verification ladder (T0 → T1 → T2 → T3) as a horizontal strip; the citizen-reporting apps named in a grey "occupied space" row. Amber "not built" tag. No stock ocean imagery.

---

### SLIDE 16 — HOW WE PROVE IT, OR KILL IT

**Headline:** **Pre-registered tests on one plant's own records. We beat the naive baseline, or we report the null.**

**Support lines**
- Kill criteria are written down **before** we see any data.
- **K2:** if the records show no bloom cost, we report the null and **stop selling avoided cost.**
- **What is NOT proven:** that our selector improves outcomes. We say so before anyone asks.

**VISUAL:** the falsification card; a "prove or kill" heading; the K2 null-listing in the caution colour.

---

### SLIDE 17 — BUSINESS AND THE ASK

**Headline:** **One plant. One dataset. Then we know.**

**Support lines**
- **P0 — Retrospective:** SAR 60–120k *(est.)*. What did your last bloom actually cost, on your own records, under NDA — free first.
- **P1 — Copilot:** SAR 15–35k / plant / month *(est.)*. The recurring decision layer.
- **Ceiling, honestly:** 10–20 Gulf plants ≈ a **single-digit-$M ARR** business. Small, real, fundable.
- **The ask now:** one plant's **12–24 months of production, dosing, CIP and turbidity records — under NDA**.
- **Money asked at this stage:** prize/grant funding for **~$150–600 of compute** — **not a product sale.**

**VISUAL:** three cards (P0 / P1 / honest ceiling); the ask in the accent colour; the compute figure small and last.

---

## 3. THE SPOKEN SCRIPT (~10 minutes, written to be said out loud)

> Total ≈ **10 min 5 s**. Timings are targets, not rails. Say the bolded lines close to verbatim;
> the rest is scaffolding. Slow down on Slides 2, 4, 9 and 11 — those are the four the judges will
> remember. Slide 9 (the DAF bypass) is the new load-bearing argument: do not rush it. Slides 14
> and 15 (the detection layer and the fisher channel) are design proposals — state their status
> before anyone asks.

**SLIDE 1 — TITLE · 0:00–0:15 (15 s)**
"We're BloomShield. One sentence: *a bloom does not have to break your membranes to cost you money — we take the bloom forecast your plant already receives, and turn it into the one decision the forecast leaves out: which of the five industry-standard responses to run, and when.* Software only. No hardware. Every number in this deck is either graded to a source or labelled SIMULATED."

**SLIDE 2 — THE MEASURED WINDOW · 0:15–0:55 (40 s)**
"Before anything else, here is the one thing we measured ourselves and can defend. We took the site's own record — Copernicus CMEMS daily chlorophyll-a, 1998 to 2026, twenty-eight-point-eight years, nearly six thousand seven hundred valid days. **Every single bloom day in twenty-eight years falls between November and April. May through October: zero. And bloom days above five micrograms per litre are just two-point-eight-four percent of the record — about three events a year, with a median duration of one day.** Two consequences: the season is known, and the decision window is measured in days. That is exactly what a timing rule can exploit. The reproduction script is in the repo."

**SLIDE 3 — THE EVENT · 0:55–1:30 (35 s)**
"August 2021, on our own Red Sea coast. A bloom hit the Shuqaiq intake — fish kills, discoloured water. **The entire Shuqaiq RO production system was suspended.** The loss was **about twenty-eight percent of total daily production**, and the water pumped on to the Asir and Jazan regions was cut by thirty percent. The recorded cause was not failed membranes: it was **clogging of the pretreatment systems and unacceptable feedwater quality.**"

**SLIDE 4 — WHAT IT COST, AND OUR CORRECTION · 1:30–2:15 (45 s)**
"Now the part most pitches get wrong, and the part *we* got wrong first. The instinct is to blame the membranes — to say the bloom killed the RO elements. The plant-level record says otherwise. At Shuqaiq the recorded cause was pretreatment clogging and unacceptable feedwater quality, and the 2008 Gulf shutdowns were attributed to TEP and pretreatment clogging. **The loss was not dead membranes. The loss was production, chemicals and pretreatment overload.** So we corrected our own story: our earlier pitch blamed membrane death on a bloom. We changed the claim, not the event."

**SLIDE 5 — THE GULF PRECEDENT · 2:15–2:45 (30 s)**
"And this is not a one-off. The Gulf ran the same play in 2008 and 2009 — *Cochlodinium*, desalination plants down for weeks to months, and more than six hundred and fifty tonnes of fish killed. The literature attributes those shutdowns to pretreatment clogging, and a 2022 review confirms the whole region responded by adding DAF and ultrafiltration. **The cause in every documented case was pretreatment overload, not dead membranes.**"

**SLIDE 6 — WHY IT IS NOT THE CELLS · 2:45–3:25 (40 s)**
"So why is a bloom expensive if it isn't the membranes? Because of what a **burst** cell releases. TEP — transparent exopolymer particles — is a primary RO biofoulant, and it forms from the sticky polysaccharides algae shed when they break. At a full-scale plant of three hundred thousand cubic metres a day, reported in the peer-reviewed literature, conventional pretreatment removed about ninety percent of the chlorophyll and SDI — **and only thirty percent of the TEP.** And the industry's own reference manual says it plainly: *'broken cells will release AOM. The AOM is more important in terms of negative impacts than the intact cells.'* That gives us one design rule — **no lysis** — but be clear: it is a rule to avoid making the load worse. **It is not a claim that we reduce the load.**"

**SLIDE 7 — THE PUBLIC-HEALTH CASE AND ITS LIMIT · 3:25–4:10 (45 s)**
"And that rule is not just about fouling — it is a public-health argument, and one of our strongest. The guide says it in three places. Chlorine lysis 'may release intracellular toxins. **Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**' It 'retains toxins intracellularly.' It allows '**intracellular toxin removal upstream of the RO step**.' So suspending oxidant keeps the toxin inside the cell, where the plant's own pretreatment removes it as a particle. **But here is the honest limit, on the slide:** oxidants *do* degrade some toxins — ozonation significantly reduced, but did not eliminate, brevetoxin. No-lysis is the **better default, not a toxin-control strategy.** We never claim it removes the plant's toxin barrier."

**SLIDE 8 — MARKET REALITY · 4:10–4:55 (45 s)**
"Now the concessions, because this room knows them. **Saudi already predicts these blooms** — and the Kingdom is moving on AI across the industry: the Saudi Water Authority published a 2025 report on AI applications in desalination. **KAUST is piloting AI in desalination right now** — and to be fair, one of their researchers says most implementations today sit between validated lab models and site pilots, not routine deployment; the obstacles are retrofit cost, legacy equipment that won't connect, data quality, and a shortage of specialists. **The forecast layer for our region is academically occupied** — a 2026 Earth-observation and machine-learning paper already forecasts HABs in the Arabian Gulf and Sea of Oman. And the **thirty-five smart buoys** — they belong to the **National Center for Environmental Compliance. That is environmental monitoring, not plant operations.** Whether that data reaches the intake teams is honestly not established. **So we pitch neither prediction, nor plant-wide AI, nor fouling control.**"

**SLIDE 9 — THE DAF-BYPASS DECISION · 4:55–5:45 (50 s)**
"Here is the argument I most want you to hear. **The hardware is already bought and paid for.** Ras Al Khair — SWCC's flagship, the largest seawater RO plant in the world — runs Enflo-DAF with dual media filtration. At Al-Zawrah, in the UAE, the DAF is literally on a **bypass line** — it is 'out of service during normal operation' and gets engaged only during red-tide periods. A 2022 review in *Desalination* confirms DAF and UF adoption climbed after the 2008 Gulf blooms — and the same review names the future direction as 'intelligent monitoring and prediction of HABs.' **So somebody at that plant decides, today, whether to switch the DAF on. That is a human judgement call with no decision support. That decision is our product** — no new hardware, no capex; the same asset, timed better. And I'll tell you what would prove us wrong: **if a plant's logs show its operators already engage the DAF at the right moment — catching every costly bloom with few wasted engagements — then the decision is already made well, and we add nothing.** That is exactly what one plant's records would show."

**SLIDE 10 — WHAT WE DO NOT CLAIM · 5:45–6:20 (35 s)**
"Before you ask, the fences. **We predict the risk — then we decide.** **We do not claim we control, reduce or optimise the fouling load.** **There is no TEP sensor** — we ride on surrogates. **We hold no forecast-accuracy figure** — for any marine HAB, anywhere. **No plant data, no pilot, no customer, no endorsement from any Saudi entity.** What we sell is narrower and real: **which response, and when.**"

**SLIDE 11 — THE PRODUCT AND THE RULE · 6:20–7:15 (55 s)**
"Here's the money slide. The controller raises an alert an operator can act on: **bloom expected to reach the intake in about eight hours, P equals sixty-two percent** — a lead time and a probability a raw forecast doesn't give. Then it makes the decision: **act when p exceeds p-star, where p-star equals one over one-plus-R, and R is the avoided hit over the cost of a false alarm.** Our default — and I'll say *modelled* — is an avoided hit of two hundred and fifty thousand riyals against a false-alarm cost of twenty-five thousand. That's R equals ten, and **p-star is about nine percent.** Why so low? Because the payoff is lopsided — the hit costs ten times a false alarm. **And here is the honesty condition, on the slide, next to the number: this holds ONLY while R is at least about nine. At R equals two-and-a-half, p-star is twenty-eight-point-six percent — and the same rule says WAIT on a ten percent signal.** We cannot calibrate these costs without one plant's records."

**SLIDE 12 — THE FIVE RESPONSES · 7:15–7:55 (40 s)**
"The responses we choose among are **not ours** — the industry's own five, from the sector's reference manual, grade B. One: **subsurface or beach-well intake — avoid** the load; strong numbers, but a capital project, years not hours. Two: **coagulation plus DAF — separate gently**; practical seawater removal only forty to fifty percent. Three: **coagulation plus granular media — the most commonly used SWRO pretreatment today.** Four: **coagulation plus UF or MF — polish** the residual; over ninety-nine percent cell removal. Five: **containment — throttle or stop**, suspend chlorination, biocide, CIP afterwards. And suspending chlorination is paired with the plant's toxin barrier and toxin monitoring — never a substitute for them. And the counterfactual we reject: oxidative lysis."

**SLIDE 13 — YOUR OWN LEVERS · 7:55–8:20 (25 s)**
"Every lever the controller selects among already exists in the plant — depth draw, DAF, granular media, UF, controlled throttle. **We propose no physical treatment device** — nothing to buy, nothing to build, no capital cost. That is why this is software, not a hardware sale."

**SLIDE 14 — THE DETECTION LAYER · 8:20–8:45 (25 s)**
"One more input — and I'll be honest about its status. A satellite gives us the bloom's concentration; a buoy gives us point chemistry; neither gives us the species, and the species is what decides which of the five responses is right. So the layer we propose: a fisher or an intake operator photographs discoloured water on a phone, and an image classifier returns a taxon call — bloom or not, and if a bloom, a buoyant dinoflagellate, a diatom, or cyanobacteria. That feeds the species-aware menu and labels events for the risk layer. A photograph is cheap and area-wide — but a phone photo is also exactly where accuracy is known to degrade. **Our status, plainly: this is a design proposal, not built, and we hold no accuracy figure of our own.** So we treat a call as an unvalidated signal that must be corroborated — never a laboratory confirmation, and never a replacement for the plant's toxin monitoring."

**SLIDE 15 — THE FISHER CHANNEL · 8:45–9:10 (25 s)**
"One more channel — and I'll state its status before you ask. A fishing crew photographs discoloured water at sea and sends it to the plant: Telegram first, WhatsApp, SMS, an offline queue uploaded on return, VHF relayed by a shore station. Position and time are coarse by design — that's a privacy decision. The report is stamped unvalidated and passes a corroboration gate: a lone photo can only bias a cheap reversible action — never a throttle or shutdown. And the honest split: **fishers are validated at where and when, not at what** — in Puerto Rico, fishers' local knowledge marked ciguatera hotspots with thirty-five-fold more toxin-producing cells. But **no study validates taxon identification from a field photograph** — so the classifier makes the provisional call and the plant confirms. EPA bloomWatch, Bloomin' Algae, CyanoTRACKER and FishGIS occupy citizen reporting; none of them feeds a desalination intake. It's a design proposal, not built, and a domain transfer — grade D."

**SLIDE 16 — PROVE OR KILL · 9:10–9:35 (25 s)**
"We prove it or we kill it. Pre-registered tests on one plant's own records, with the kill criteria written down **before** we see any data. If the records show no bloom cost, we report the null and stop selling avoided cost. What is not proven is that our selector improves outcomes — we say so before anyone asks."

**SLIDE 17 — THE ASK · 9:35–10:05 (30 s)**
"And the ask. Not money. **One plant's records — twelve to twenty-four months of production, dosing, CIP and turbidity, under NDA.** That is the whole dependency. Our compute is a few hundred dollars, covered by prize or grant funding. And our honest ceiling: ten to twenty Gulf plants is a single-digit-million-dollar business. We'd rather be precise than impressive."

---

## 4. THE 90-SECOND VERSION (hallway / shortlisting round)

> For a judge with a coffee in their hand and no slide. Same order, same concessions. Say it in
> about 200–230 words at speaking pace.

"A bloom doesn't have to break your membranes to cost you money — that's the whole pitch.

We measured the site ourselves: twenty-eight years of daily satellite chlorophyll-a, and **every bloom day falls in November to April, none in May to October** — about three events a year, median one day. In August 2021 a bloom shut down the Shuqaiq RO system on our own Red Sea coast — about twenty-eight percent of daily production lost, and pumping to two regions cut thirty percent. The recorded cause was pretreatment clogging, not membranes. The loss was production and pretreatment overload.

The Kingdom already predicts these blooms — buoys, AI, twenty-four to seventy-two hours ahead. We predict the risk at this intake from our own measured record, and we don't pitch hardware. **Here's what we do: the DAF is already installed at Ras Al Khair and at Al-Zawrah, sitting on a bypass line, switched on only when someone judges the bloom is coming. That judgement call is our product.** We take the forecast and make the engage-or-bypass decision, and which of the five industry-standard responses to run, and when.

We're honest: no plant data, no pilot, every cost figure simulated. Our ask is one plant's records under NDA. We'd rather be precise than impressive."

---

## 5. THE ONE SLIDE TO MEMORISE

If the laptop dies and every other slide is gone, the team commits **two beats** to memory — the
**measured window** (slide 2) and the **decision rule** (slide 11).

1. **The measured fact** — 28.8 years, 6,714 days: **every bloom day in Nov–Apr, zero May–Oct; 2.84% of days above 5 µg/L; ~3.1 events/year; median 1 day.**
2. **The product** — the alert with lead time + probability (bloom in ~8 h, P = 62%).
3. **The rule** — **p\* = 1/(1+R)**, **R = (C_hit − C_mit)/C_fa**.
4. **The number, with its honesty condition attached** — default R = 10 → p\* ≈ 9.1% **SIMULATED**, and **"holds ONLY while R ≥ ~9; at R = 2.5, p\* = 28.6% and the rule says WAIT."**
5. **The falsifier** — we cannot calibrate these costs without one plant's records.

**The new beat to memorise (slide 9):** *"The DAF is already installed and on a bypass line. Somebody decides when to switch it on. That decision is the product — and if a plant's logs show its operators already make it well, we add nothing."*

**Fallback if even that is too much:** deliver only slide 4 — *"the membranes survived, the production didn't"* — plus the ask. It is the single most defensible fact we hold and it makes the whole project credible on its own.

---

## 6. "WHAT WE DO NOT CLAIM" — spoken aloud, verbatim, before Q&A

> Deliver this standing still, looking at the judges, before the first question. It is not an
> apology — it is a fence. Every hostile question you invite here is one you have already answered,
> and it makes every other number in the deck trustworthy.

"Before you ask, let me put the fences up myself — because we'd rather you trust the rest of the
deck than catch us on this.

**We do not claim day-level event-forecast skill.** The site's risk is ours, measured; the event forecast is a commodity we consume.
**We do not claim we control, reduce or optimise the fouling load.** We time a response and select
one, to reduce avoided production loss — nothing more.
**We do not claim a TEP sensor.** There isn't one; we ride on surrogates.
**We do not claim a forecast-accuracy figure.** We hold none, so we quote none.
**We do not claim any plant's savings, any percent-removal, or any riyal figure from real data.**
Every cost number in this pitch is labelled SIMULATED.
**We do not claim membranes get replaced because of a bloom** — the best-documented event says the
opposite.
**We do not claim no-lysis removes the plant's toxin barrier.** It keeps the toxin upstream; the
barrier stays.
**We do not claim any endorsement** by SWCC, the Saudi Water Authority, MEWA, Monsha'at or any
university — introductions only, never approval.
**And we do not claim we've proven any of it.** No plant data, no pilot, no paying customer. The
whole thing turns on one dataset.

So — please, ask us the hard ones. **The hardest question in the room is: does this actually work?
And our honest answer is: we don't know yet, and here is the exact test that would tell us.**"

---

## APPENDIX — INTERNAL: inconsistencies found in the source brief (not for the slide deck)

> Kept here so the team and the QA pass don't re-litigate them on stage. These are for the file,
> not the audience.

1. **Event date is unresolved.** SWIC sources give both **Dec 14–16** and **Dec 8–10**. Flagged on
   every deck per the brief. Do not print a date until SWIC confirms in writing.
2. **The headline avoided-cost figure is internally inconsistent.** The brief (and this pitch)
   uses **C_hit − C_mit = 250,000 SAR**, but `PROBLEM_STATEMENT.md` §4.2 also cites a "total bloom
   event 897,181 SAR" and Critic 1 (§4b) notes the team's own *modelled avoidable* is ~**615k**.
   The 250k is a deliberate conservative floor (one production day), but the docs never reconcile
   250k, 615k and 897,181 — a judge with the numbers could ask. **Recommendation:** state plainly
   in the backup that 250k is the conservative floor, not the modelled mean, and show the
   reconciliation. This is the same modelled-number problem as C13 and it is *not* fixed by writing.
3. ~~**"Model confidence 71%" in the demo risks reading as a forecast-accuracy figure** (hard rule 5).~~
   **FIXED** — the demo field is relabelled **"Surrogate agreement"** with the sub-label *"self-reported,
   not a calibrated accuracy figure"*, and every document quoting it now says the same.
   It is not a skill number, but a hostile judge can hear it as one. **Recommendation:** relabel it
   "surrogate-agreement / provenance confidence" and add a one-line caption that it is *not* a
   forecast-accuracy claim.
4. **Operator-conversation target wobbles:** the brief says "≥5 conversations"; `MIYAHTHON_PLAN.md`
   §6 says "at least 5" but the §4 schedule says "10th operator conversation." Pick one number and
   make it consistent before the deck cites it.
5. **Ask wording varies:** `EXECUTIVE_SUMMARY.md` phrases the ask as "prize/grant funding to cover
   ~$150–600 of compute and travel"; the brief and `MIYAHTHON_PLAN.md` phrase it as "one plant's
   records under NDA + a mentor introduction." These are compatible (the prize covers compute, the
   records are the real ask) but the deck must state them in one order — **records first, money
   never as the headline.** This pitch does.
6. **Concession-slide facts were corrected in v4.3.** The earlier concession slide said the 35
   buoys were "feeding a central control room" and that "SWCC, ACWA Power and TAQA already run AI
   intake models forecasting blooms 24–72 h ahead." The buoys belong to **NCEC (environmental
   monitoring, not plant ops)** — whether the data reaches intake teams is not established — and
   the AI-intake-model claim is **grade C**. Both were rewritten onto slide 8 as sourced,
   bounded concessions.

---

*End of the authoritative pitch. Decks, prompts and QA defer to this file. Every claim above is
traceable to `../research/EVIDENCE_LEDGER.md` or carries a SIMULATED chip.*
