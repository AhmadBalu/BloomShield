# BloomShield — THE WINNING PITCH (v4.2)
## MiyahThon 2026 · Pillar 2 (desalination / sustainable production) · the single authoritative pitch artefact

**Date:** Oct 12, 2026 · **Status:** v4.2 · **Team:** 4 students, Effat University, Jeddah
**Authority:** every deck, prompt, demo caption and Q&A note in this repo defers to THIS file.
If a document contradicts this file, this file wins and the other document is corrected.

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

Why this sentence wins the room: it concedes prediction on its face, it claims no device, it
claims no fouling control, and it names the product as a *decision*. It is the narrowest true
claim we hold, and it is the one the hostile process engineer would let stand.

---

## 2. THE 10-SLIDE DECK

> Convention for this section: **[grade]** = evidence-ledger grade (A/B/C/D/X). **SIMULATED** =
> modelled from literature defaults, not from any plant's data. **VISUAL** = instruction to the
> deck builder. Every number on a slide appears in `../research/EVIDENCE_LEDGER.md` or carries a
> SIMULATED chip.

### SLIDE 1 — TITLE

**Headline:** **BloomShield — the response-timing decision layer for SWRO intakes**

**Support lines**
- A forecast-aware adaptive pretreatment controller. **Software only** — no hardware, no chemicals, no physical device.
- We **consume** the bloom forecast your plant already receives. **We do not forecast.**
- We sell **response timing and avoided production loss.** We do **not** claim to control, reduce or optimise the fouling load.
- Pillar 2 — desalination / sustainable production. Team of four students, Effat University, Jeddah.
- Every figure in this deck is graded or labelled **SIMULATED**. Ask us for the source of any number.

**VISUAL:** dark title card; the wordmark; the thesis line in one large sentence; the three "we do not" statements small along the bottom edge. No stock ocean imagery, no blue gradient cliché — this is an engineering room, not a holiday advert.

---

### SLIDE 2 — THE EVENT THAT SET THE PROBLEM

**Headline:** **In September 2026, five of six Israeli coastal desalination plants shut down.**

**Support lines**
- The bloom reached ~**100 km × 7 km** at peak, traced to the Nile Delta, driven by warm Mediterranean water. **[B]** *(CNN/BBC, Sep 2026, E6)*
- Those six plants supply **more than 60%** of Israel's drinking water. **[B]** *(E6)*
- Weeks later three were still at reduced capacity — Ashdod 66%, Sorek B 60%, Palmachim 85%. **[B]** *(Calcalist, Oct 2026)*
- 2008–09 Arabian Gulf *Cochlodinium polykrikoides*: plants shut for **weeks to months**; >650 t fish deaths. **[A/B]** *(Richlen et al. 2010, E5)*
- Closer to home — **Shuqaiq, Red Sea, Aug 2021:** bloom at the intake; RO production suspended. **[A]** *(E28)*

**VISUAL:** a map/timeline of the bloom track onto the Israeli coast, the six plant markers going dark one by one. A small inset: Gulf + Shuqaiq markers. Date-stamped. Restrained — the numbers carry the drama, the design does not.

---

### SLIDE 3 — WHAT IT ACTUALLY COST — AND THE CORRECTION WE MADE TO OUR OWN STORY

**Headline:** **The membranes survived. The production didn't.**

**Support lines**
- The state bought ~**$15M** of replacement membranes as insurance — "**no such deterioration has been observed**"; the stockpile became routine inventory. **[B]** *(Calcalist, Oct 2026, E7)*
- The verified loss was **production, chemicals and pretreatment overload** — not dead membranes. **[D — our synthesis, E20]**
- **Shuqaiq 2021: ~28% of total daily production lost**; pumping to Asir and Jazan cut 30%. **[A]** *(Desal. Water Treat. 252, 2022, E28)*
- The emergency answer was an **aerial copper algicide spray** — results never published. **[B]** *(E8)*
- **Correction:** our earlier pitch blamed membrane death on a bloom. The best-documented modern event contradicts that. We changed the claim, not the event.

**VISUAL:** a two-bar contrast — left bar "membrane stockpile used: $0 of ~$15M"; right bar "production lost: up to ~28% of daily output (Shuqaiq)". Across the top, a red-ink correction arrow crossing out our own earlier slide title. Keep the "we were wrong here" visibly on the slide — the correction is the credibility, not the embarrassment.

---

### SLIDE 4 — WHY IT IS NOT THE CELLS

**Headline:** **The damage is done by what a burst cell releases — not by the cell.**

**Support lines**
- **TEP is a primary RO biofoulant**; it forms from acidic polysaccharides released by algae and bacteria. **[A]** *(Meng et al. 2020, Water Research 181:115930, E1)*
- Full-scale **Adom (Ashkelon, 300,000 m³/d):** conventional pretreatment cut chlorophyll and SDI by ~**90%**, but TEP by only ~**30%**. **[A]** *(E2)*
- The industry's own guide: "**broken cells will release AOM, causing downstream fouling. The AOM is more important in terms of negative impacts than the intact cells.**" **[B]** *(IOC/UNESCO–IDA Guide No. 78, Ch.9 §9.11, p.307, E30)*
- Therefore the **no-lysis rule**: we never select an oxidant (chlorination, copper, ferrate). It is the **rejected counterfactual**.
- Honest limit: this is a design rule to avoid making the load worse — **it is not a claim that we reduce the load** (C14).

**VISUAL:** one diagram — intact cell (left) and a sheared/burst cell (right) spilling AOM/TEP particles into the feed line; an arrow from "burst" to "membrane"; the intact cell labelled "remove as a particle". One cited line of the guide quote beneath. No extra decoration.

---

### SLIDE 5 — THE PUBLIC-HEALTH CASE FOR NO-LYSIS (A STRENGTH) — AND ITS LIMIT

**Headline:** **Suspending oxidant during a bloom keeps the toxin inside the cell — where pretreatment can remove it.**

**Support lines**
- The guide is explicit in **three places**: chlorine lysis "may result in the lysis of algal cells and release of AOM … that can promote biofouling **or release of intracellular toxins. Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**" **[B]** *(Ch.6 §6.2, p.200, E39)*
- "…reduce downstream fouling **and retain toxins intracellularly**." **[B]** *(Ch.6 §6.6, p.199, E39)*
- "This allows **intracellular toxin removal upstream of the RO step**." **[B]** *(Ch.8 §8.3, p.228, E39)*
- This is a **public-health argument, not a fouling convenience** — it closes our largest hostile-review objection (utility risk, C10).
- **THE LIMIT, stated on the slide:** oxidants *do* degrade some toxins — ozonation significantly reduced (did not eliminate) brevetoxin; distribution chlorination adds a barrier for saxitoxin. **No-lysis is the better default, not a toxin-control strategy.** **[B]** *(E40)*
- We never claim no-lysis removes the plant's toxin barrier (forbidden claim #11 / guardrail **G-n**).

**VISUAL:** the three guide quotes stacked, each with its page cite. Beneath, in bold reverse-type: "**This does NOT remove the toxin barrier — it keeps it, upstream.**" A small "G-n guardrail" tag in the corner. This slide is a strength — present it as one.

---

### SLIDE 6 — THE CONCESSION: PREDICTION IS ALREADY SOLVED HERE

**Headline:** **Saudi Arabia already forecasts blooms. We don't — and we say so.**

**Support lines**
- **35 smart monitoring buoys** across ~3,400 km of Red Sea + Arabian Gulf coast, streaming to a central control room. **[B]** *(Arab News / NCEC, E25)*
- An integrated stack: **satellite detection → drone field verification → buoys → mobile-lab confirmation.** **[B]** *(E26)*
- **SWCC, ACWA Power and TAQA already run AI intake-quality models** predicting HABs and high-turbidity events **24–72 h ahead**. **[C — secondary, re-verify before quoting, E27]**
- Treatment hardware is not missing either: DAF designed into **Ghallilah** for red tides; UF with in-line coagulation proven at **Evides**. **[A/B]** *(E9–E11)*
- So we pitch **neither prediction nor hardware.** Pitching either would be wrong — and a judge would catch it.

**VISUAL:** a full-width map of the Saudi coast with the 35 buoys as dots, and the satellite→drone→buoy→lab chain as a labelled strip. Large overlay text: **"PREDICTION: SOLVED. WE CONSUME IT."** The concession is the design — do not soften it.

---

### SLIDE 7 — THE GAP AND THE NARROWED CLAIM SCOPE

**Headline:** **The forecast says a bloom is coming. It doesn't say which response to run.**

**Support lines**
- Every incumbent does one of two things: **forecast** (E27), or **run one fixed treatment train** regardless of what is blooming (E9–E11).
- Those responses are **not interchangeable**: DAF suits buoyant cells + particulate TEP but misses the dissolved fraction; depth-selective draw is void in **well-mixed** water; a *Cochlodinium* or *Noctiluca* bloom and a diatom bloom at the **same chlorophyll reading are not the same problem.**
- What we found **nobody** doing: selecting **which treatment, for which species, at lowest cost.** Our search found no one — grade **D/X**, held skeptically, not triumphantly.
- **The narrowed claim (after hostile review):** we do **not** control, reduce or optimise the fouling load. We **time** a response and **select** one, to reduce **avoided production loss.**
- A senior process engineer killed the broad claim. **He was right.** This slide is the retreat, made deliberately — a domain critic scored us **4/10** and the honest move was to accept it, not argue around it.

**VISUAL:** two columns — left "What exists" (forecast; fixed train), right "The gap" (method × species × cost). Below, the old broad claim struck through and the new narrow claim boxed. Show the **4/10** critic score on the slide — the number is a feature, not a wound.

---

### SLIDE 8 — THE PRODUCT AND THE DECISION RULE (THE MONEY SLIDE)

**Headline:** **Act when p > p\* = 1/(1+R), where R = (C_hit − C_mit)/C_fa.**

**Support lines**
- **The alert:** *"Bloom expected to reach the intake in ~8 h, P = 62%."* A raw forecast gives no lead time, no probability, no decision.
- **Default (all SIMULATED):** C_hit − C_mit = **250,000 SAR**; C_fa = **25,000 SAR** → **R = 10 → p\* ≈ 9.1%.** *(SIMULATED)*
- **ON THE SLIDE, beside p\*:** *"**This holds ONLY while R ≥ ~9.** At R = 2.5, p\* = 28.6% and the same rule says **WAIT** on a 10% signal."*
- **Why the threshold is low:** the payoff is **asymmetric** — the hit costs ~10× a false alarm — so a modest probability justifies a cheap, reversible pre-dose. The threshold moves **per action**: a cheap coagulant top-up fires early (low C_fa); a throttle or shutdown must demand a much higher p (high C_fa).
- We **cannot calibrate** C_hit, C_mit or C_fa without **one plant's** bloom + CIP + chemical + production records. Until then every figure here is a modelled default, and the sensitivity is shown next to the point estimate — never instead of it.

**VISUAL:** the decision gauge — probability on the x-axis, ACT/WAIT split at p\*. Slider marker at 62% (ACT). A shaded band showing the **R ≥ 9** region and the **R = 2.5 reversal point** marked in red. A **MODELLED** chip on every number. Side panel: C_hit, C_mit, C_fa, R, p\*, each with its source tag. This is the slide the whole pitch resolves to.

---

### SLIDE 9 — THE FIVE RESPONSES (THE INDUSTRY'S OWN)

**Headline:** **Five responses, straight from the industry's reference manual — none of them ours.**

**Support lines**
1. **Subsurface / beach-well intake — *avoid*.** Nearly all algae removed, SDI −75–90%, opex −5 to −30%. **[A]** *(Missimer et al. 2013, Desalination 322:37–51, E29)* — but it is a **capital project: years, not hours.**
2. **Coagulation + DAF — *separate gently*.** Seawater practical removal only **40–50%** (as low as 40%); full-scale seawater experience "very limited". **[B]** *(E31)*
3. **Coagulation + granular media filtration — *separate conventionally*.** The **most commonly used SWRO pretreatment today**; algal removal **20–90%+**. **[B]** *(E32)*
4. **Coagulation + UF/MF — *polish* the residual.** **>99% cell removal**; in-line coagulation **0.5–1.5 mg Fe/L**. **[B]** *(E33)*
5. **Containment — *throttle or stop*.** Suspend chlorination, non-oxidizing biocide (**DBNPA**), **CIP afterwards**. **[B]** *(E35)*
- **Rejected counterfactual:** oxidative lysis (chlorination, copper, ferrate). **No device of ours — every lever above is the plant's own.** *(IOC/UNESCO–IDA Guide No. 78, Ch.9, all [B])*

**VISUAL:** five cards in a row, each carrying its **action word** (avoid / separate gently / separate conventionally / polish / contain) and one honest limit line. A sixth greyed-out card: **"oxidative lysis — REJECTED."** Footer: "IOC/UNESCO–IDA Guide No. 78, Ch.9 (B)." No hardware renders.

---

### SLIDE 10 — THE DEMO, THE HONESTY, AND THE ASK

**Headline:** **Here is the working demo. Here is what we cannot prove. Here is the one thing we need.**

**Support lines**
- **Demo (live or offline replay):** alert *P = 62%* → the decision **flips at the threshold** as the slider crosses p\* ≈ 9% (verified flipping between p = 9% WAIT and p = 10% ACT) → five response cards → an authorize-driven walkthrough of all five. **0 console errors.**
- **What is NOT proven — stated first:** no plant data, no pilot, no letter of intent, no paying customer; the team are students; **all cost figures are SIMULATED**; **no online TEP sensor** (surrogates only: chlorophyll-a, turbidity, UV254, fluorescence); **no verified marine-HAB forecast-accuracy figure**; advisory-only, human in the loop.
- **The single hard dependency:** one plant's records — bloom + CIP + chemical + production logs.
- **The ask:** **one dataset under NDA + a mentor introduction.** Not money. Compute is ~$150–600.
- **The honest ceiling:** 10–20 Gulf plants over 5 years ≈ **single-digit-$M ARR.** We would rather be precise than impressive.

**VISUAL:** split screen — left, a screenshot of the live demo (decision gauge + slider + five response cards, MODELLED chips visible); right, a bold **"WHAT WE DO NOT CLAIM"** list in reverse type. Bottom band, full width: **"THE ASK: one plant's records. Nothing else."**

---

## 3. THE SPOKEN SCRIPT (~7 minutes, written to be said out loud)

> Total ≈ **7 min 25 s**. Timings are targets, not rails. Say the bolded lines close to verbatim;
> the rest is scaffolding. Slow down on Slides 3, 5 and 8 — those are the three the judges will
> remember.

**SLIDE 1 — TITLE · 0:00–0:15 (15 s)**
"We're BloomShield. One sentence: *a bloom does not have to break your membranes to cost you money — we take the bloom forecast your plant already receives, and turn it into the one decision the forecast leaves out: which of the five industry-standard responses to run, and when.* Software only. No hardware. And everything in this deck is either graded to a source or labelled SIMULATED."

**SLIDE 2 — THE EVENT · 0:15–0:55 (40 s)**
"September 2026. A microalgae bloom, a hundred kilometres long and seven wide, came off the Nile Delta onto Israel's coast. **Five of six coastal desalination plants shut down.** Those six plants supply more than sixty percent of the country's drinking water. Weeks later, three were still running below capacity. This is not a Mediterranean story. The Gulf ran the same play in 2008 — *Cochlodinium*, plants down for weeks to months. And in August 2021 at **Shuqaiq, on our own Red Sea coast**, the bloom reached the intake and RO production was suspended."

**SLIDE 3 — WHAT IT COST, AND OUR CORRECTION · 0:55–1:40 (45 s)**
"Now here is the part most pitches get wrong, and the part *we* got wrong first. The state of Israel bought about fifteen million dollars of replacement membranes as insurance. **The feared membrane damage never materialised** — 'no such deterioration has been observed.' The stockpile became routine inventory. **The loss was not dead membranes. The loss was production, chemicals and pretreatment overload.** At Shuqaiq it was concrete: **about twenty-eight percent of total daily production lost.** And the emergency answer in Israel was an aerial copper algicide spray whose results were never published. So we corrected our own story: our earlier pitch blamed membrane death on a bloom. The best-documented event contradicts that. We changed the claim, not the event."

**SLIDE 4 — WHY IT IS NOT THE CELLS · 1:40–2:30 (50 s)**
"So why is a bloom expensive if it isn't the membranes? Because of what a **burst** cell releases. TEP — transparent exopolymer particles — is a primary RO biofoulant, and it forms from the sticky polysaccharides algae shed when they break. The evidence is stark: at the full-scale Adom plant in Ashkelon, three hundred thousand cubic metres a day, conventional pretreatment removed about ninety percent of the chlorophyll and SDI — **and only thirty percent of the TEP.** And the industry's own reference manual says it plainly: *'broken cells will release AOM, causing downstream fouling. The AOM is more important in terms of negative impacts than the intact cells.'* That gives us our one design rule: **the no-lysis rule.** We never select an oxidant — chlorination, copper, ferrate. It is the option we reject. But be clear about the limit: that is a rule to avoid making the load worse. **It is not a claim that we reduce the load.**"

**SLIDE 5 — THE PUBLIC-HEALTH CASE AND ITS LIMIT · 2:30–3:25 (55 s)**
"And the no-lysis rule is not just about fouling — it's a public-health argument, and it is one of our strongest. The guide says it in three separate places. Chlorine lysis 'may release intracellular toxins. **Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**' It 'retains toxins intracellularly.' It allows '**intracellular toxin removal upstream of the RO step**.' So when we suspend oxidant during a bloom, we are not just avoiding a foulant — we are keeping the toxin inside the cell, where the plant's own pretreatment can remove it as a particle. That answered our biggest review objection. **But here is the honest limit, on the slide:** oxidants *do* degrade some toxins — ozonation significantly reduced, but did not eliminate, brevetoxin. So no-lysis is the **better default, not a toxin-control strategy.** We never claim it removes the plant's toxin barrier. If a toxin-forming species is present, the toxin barrier stays — we say so, and our guardrail enforces it."

**SLIDE 6 — THE CONCESSION · 3:25–4:00 (35 s)**
"Now the concession, because this room knows it anyway. **Prediction is already solved in the Kingdom.** Saudi Arabia runs thirty-five smart monitoring buoys across thirty-four hundred kilometres of coast, feeding a central control room — on top of a satellite-to-drone-to-buoy-to-mobile-lab stack. SWCC, ACWA Power and TAQA already run AI models that predict blooms and high-turbidity events twenty-four to seventy-two hours ahead. The treatment hardware isn't missing either — DAF is designed into Ghallilah for red tides; UF with in-line coagulation is proven. **So we pitch neither prediction nor hardware. We don't forecast. We consume the forecast — and we sit downstream of it.**"

**SLIDE 7 — THE GAP AND THE NARROWED CLAIM · 4:00–4:50 (50 s)**
"So where's the gap? The forecast says *a bloom is coming.* It doesn't say *which response to run.* Every incumbent does one of two things: forecast, or run **one fixed treatment train** regardless of what's blooming. And those responses are **not interchangeable.** DAF catches buoyant cells and particulate TEP but misses the dissolved fraction. Depth-selective draw is useless in well-mixed water. A *Cochlodinium* bloom and a diatom bloom at the same chlorophyll reading are **not the same problem.** We found no one selecting **which treatment, for which species, at the lowest cost.** Now — we ran a hostile review on ourselves, and a senior process engineer killed our broad claim. **He was right.** So we narrowed it, deliberately: **we do not control, reduce or optimise the fouling load. We time a response and we select one — to reduce avoided production loss.** That narrower claim is the one we'll defend."

**SLIDE 8 — THE PRODUCT AND THE RULE · 4:50–5:50 (60 s)**
"Here's the product, and here's the money slide. The controller raises an alert in the form an operator can act on: **bloom expected to reach the intake in about eight hours, P equals sixty-two percent.** That carries two things a raw forecast doesn't — a lead time, and a probability. Then it makes the decision the forecast leaves out: **act when p exceeds p-star, where p-star equals one over one-plus-R, and R is the avoided hit divided by the cost of a false alarm.** Our default — and I'll say *modelled* — is an avoided hit of two hundred and fifty thousand riyals against a false-alarm cost of twenty-five thousand. That's R equals ten, and **p-star is about nine percent.** Why so low? Because the payoff is lopsided — the hit costs ten times a false alarm — so a modest probability already justifies a cheap, reversible pre-dose. The threshold moves per action: a cheap coagulant top-up fires early; a throttle demands high confidence. **And here is the honesty condition, on the slide, next to the number: this holds ONLY while R is at least about nine. At R equals two-and-a-half, p-star is twenty-eight-point-six percent — and the same rule says WAIT on a ten percent signal.** We cannot calibrate any of these costs without one plant's records. Until then, every figure is a modelled default — and the sensitivity is shown right next to the estimate."

**SLIDE 9 — THE FIVE RESPONSES · 5:50–6:40 (50 s)**
"The responses we choose among are **not ours** — they're the industry's own five, from the sector's reference manual, and every one is a lever the plant already owns. One: **subsurface or beach-well intake — avoid** the load at the intake; strong numbers, but a capital project, years not hours. Two: **coagulation plus DAF — separate gently**; practical seawater removal is only forty to fifty percent, and full-scale seawater experience is very limited. Three: **coagulation plus granular media filtration — the most commonly used SWRO pretreatment today.** Four: **coagulation plus UF or MF — polish** the residual; over ninety-nine percent cell removal. Five: **containment — throttle or stop**, suspend chlorination, non-oxidizing biocide, CIP afterwards. And the counterfactual we reject — oxidative lysis. **We propose no device. Every lever on this slide belongs to the plant.**"

**SLIDE 10 — DEMO, HONESTY, ASK · 6:40–7:25 (45 s)**
"Here's the working demo — you'll see the alert, and you'll see the decision **flip at the threshold** as I drag the probability slider through nine percent: WAIT above, ACT below. Five response cards, all modelled figures chipped. Now, the honesty, said first: **no plant data, no pilot, no letter of intent, no paying customer. We're students. Every cost figure is simulated. There is no online TEP sensor — we ride on surrogates. We hold no forecast-accuracy figure. And this is advisory-only, with a human in the loop.** Our entire dependency is one thing: **one plant's records** — bloom, CIP, chemical and production logs. That's the ask. One dataset under NDA, and a mentor introduction. Not money — our compute is a few hundred dollars. And our honest ceiling: ten to twenty Gulf plants over five years is a single-digit-million-dollar business. We'd rather be precise than impressive."

---

## 4. THE 60-SECOND VERSION (hallway / shortlisting round)

> For a judge with a coffee in their hand and no slide. Same order, same concessions, no numbers
> that aren't already labelled. Say it in about 150–170 words at speaking pace.

"A bloom doesn't have to break your membranes to cost you money — that's the whole pitch.

September 2026: a hundred-kilometre bloom shut five of six Israeli coastal desal plants. The state bought fifteen million dollars of membranes as insurance — and the damage never came. The loss was production and pretreatment overload. Shuqaiq, here on the Red Sea, lost about twenty-eight percent of a day's output in 2021.

The Kingdom already predicts these blooms — thirty-five buoys, AI models, twenty-four to seventy-two hours ahead. We don't forecast. We consume that forecast and make the decision it leaves out: **which of the five industry-standard responses to run, and when.** Act when the probability beats the false-alarm-to-hit ratio.

We're honest: no plant data, no pilot, every cost figure simulated. Our ask is one plant's records under NDA. We'd rather be precise than impressive."

---

## 5. THE ONE SLIDE TO MEMORISE

If the laptop dies and every other slide is gone, the team commits **Slide 8 — The Product and
the Decision Rule** to memory. It is the only surface that carries all four things at once:

1. **The product** — alert with lead time + probability (bloom in ~8 h, P = 62%).
2. **The rule** — **p\* = 1/(1+R)**, **R = (C_hit − C_mit)/C_fa**.
3. **The number, with its honesty condition attached** — default R = 10 → p\* ≈ 9.1% **SIMULATED**, and **"holds ONLY while R ≥ ~9; at R = 2.5, p\* = 28.6% and the rule says WAIT."**
4. **The falsifier** — we cannot calibrate these costs without one plant's records.

**Memorise it as five spoken beats:** *(1)* "Bloom in ~8 hours, P = 62%." *(2)* "Act when p > p\* =
1/(1+R)." *(3)* "Default R = 10, p\* ≈ 9% — **modelled.**" *(4)* "**Holds only while R ≥ 9** — at
R = 2.5 it flips to WAIT." *(5)* "**One plant's records calibrates it. That's the ask.**"

**Fallback if even that is too much:** deliver only Slide 3 — *"the membranes survived, the
production didn't"* — plus the ask. It is the single most defensible fact we hold and it makes the
whole project credible on its own.

---

## 6. "WHAT WE DO NOT CLAIM" — spoken aloud, verbatim, before Q&A

> Deliver this standing still, looking at the judges, before the first question. It is not an
> apology — it is a fence. Every hostile question you invite here is one you have already answered,
> and it makes every other number in the deck trustworthy.

"Before you ask, let me put the fences up myself — because we'd rather you trust the rest of the
deck than catch us on this.

**We do not claim we forecast.** Prediction is solved here and we consume it.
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
3. **"Model confidence 71%" in the demo risks reading as a forecast-accuracy figure** (hard rule 5).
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

---

*End of the authoritative pitch. Decks, prompts and QA defer to this file. Every claim above is
traceable to `../research/EVIDENCE_LEDGER.md` or carries a SIMULATED chip.*
