# BloomShield v4 — Problem Statement & Positioning
## From "algae present" to "response latency": the bloom-cost problem, stated as money

**Date:** Oct 10, 2026 · **Status:** v4.2 (forecast-aware adaptive pretreatment controller) · **Author:** Ahmd + Hermes
**Supersedes:** v3 `problem/PROBLEM_STATEMENT.md` (v3 remains in the repo as lineage)

---

## 0. One-line thesis

> **BloomShield is a forecast-aware adaptive pretreatment controller: it consumes the bloom
> forecast the plant already receives — it does not forecast — and decides *which* pretreatment
> response to run, *when*, and *at what confidence*, so the plant acts before the bloom reaches
> the intake rather than after.**
>
> A bloom does not have to destroy your membranes to cost you money. It costs you when the
> response is **wrong for the species** — or arrives after the load. We don't forecast
> (Saudi already forecasts 24–72 h ahead; see §3.1) and we don't sell treatment hardware (they
> have DAF and UF). We sell the **decision**: which method, for *this* species, at what
> confidence and what cost — priced in fouling-$, not in cells removed.
>
> **Forecasting is an input we consume, not our claim.** Prediction is already a commodity in
> this market: **35 smart buoys** across ~3,400 km of coast (E25) and **SWCC, ACWA Power and
> TAQA running AI intake-quality models 24–72 h ahead** (E27). We exist *downstream* of those
> forecasts, converting them into a decision a plant can act on.

**Scope of the claim — narrowed in v4.2 after hostile review.** The controller does **not** claim
to control fouling. A senior process engineer reviewing the design put the objection exactly right:
the controller would be optimising a quantity it **cannot measure** online (there is no TEP sensor —
by our own admission), **cannot control** with the levers it offers (coagulation is already baseline
plant practice), and **cannot verify** without a pilot. That objection stands, and we accept it
rather than argue around it.

What the artefact can actually do is narrower and defensible: it **times** a response and **selects**
one, to reduce **avoided production loss**. So the product is sold as a **response-timing and
production-loss decision layer** — not as a fouling controller, and not as a treatment.

Every document, deck and demo must use that narrower wording. Any sentence claiming we control,
reduce or optimise the fouling load is out of scope and must be rewritten. Tracked as **C14** in
`../research/EVIDENCE_LEDGER.md` §5.

---

## 1. The v4 framing change: latency, not lysis

v3 framed the problem as *"killing algae releases TEP, which fouls the membrane."* That
mechanism is real (TEP is a primary RO biofoulant, and lysis adds to it) — but the
**strongest evidence we now hold points at a different, harder-to-argue-away cost: response
latency.**

What actually happened in Sept 2026 (verified, see §2): a 100 km × 7 km microalgae carpet
moved onto Israel's coast and **five of six coastal SWRO plants shut down within days**.
Plants did not fail because membranes were destroyed — the feared accelerated membrane
deterioration **did not materialise** (the state had bought ~$15M of membranes as insurance
and they were not needed). They failed because **turbidity and organic load outran the
pretreatment train's ability to respond**, forcing throttling and shutdown.

So the product is not an algae killer. It is a **response accelerator**:

| v3 framing | v4 framing |
|---|---|
| Avoid lysis → avoid TEP → avoid membrane fouling | **Cut response latency** → keep pretreatment ahead of the bloom → avoid throttling, shutdown and chemical over-spend |
| Membrane-fouling-$ as the headline | **Lost production + chemical/pretreatment-$ as the headline**; membrane risk as a second-order term |

Lysis avoidance stays as a **design rule** (don't make the load worse), not as the sales
pitch. This is a real correction: v3's headline rested on a membrane-replacement claim that
the best-documented modern event went on to contradict, and overlooked that the biggest
verified loss was uptime.

---

## 2. The evidence, with dates

### 2.1 Sept 2026 — Israel, Mediterranean coast (verified)
| Fact | Source | Grade |
|---|---|---|
| Microalgae bloom reached ~100 km × 7 km at peak, traced to the Nile Delta, driven by warm Mediterranean water | BBC; CNN (Sep 4, 2026) | B |
| **Five of six** major coastal SWRO plants shut down; the six plants supply **>60%** of Israel's drinking water | BBC; CNN | B |
| Weeks later: Ashkelon & Ashdod fully/partially down; three others at reduced capacity (Ashdod 66%, Sorek B 60%, Palmachim 85%) | Calcalist (Oct 2026) | B |
| State bought replacement membranes (~NIS 45M ≈ **$15M**, ~$400/unit, tens of thousands of units) | Calcalist; IsraelFM/TPS (Sep 6, 2026) | B |
| **"So far, no such deterioration has been observed"** — the feared membrane damage did not materialise; the stockpile became routine inventory | Calcalist (Oct 2026) | B |
| Emergency response: **aerial dispersal of copper-containing material** off Ashkelon (an algicide = lytic route); results never published | Calcalist (Sep 2026) | B |

**Why this matters to us:** the documented failure mode is *latency and load*, not membrane
death; and the state's own emergency answer was a **lytic algicide spray** — the exact paradigm
our design rule rejects — with no published efficacy. Both facts sharpen the pitch and both
are honest about what was *not* proven.

### 2.2 2008–09 — Arabian Gulf (verified)
| Fact | Source | Grade |
|---|---|---|
| *Cochlodinium polykrikoides* bloom, Aug 2008 – Mar 2009, first documented in the Arabian Gulf; >650 t fish deaths; desalination plants forced to shut down for **weeks to months** | Richlen et al. 2010, *Harmful Algae* | A/B |
| The authors explicitly call for monitoring programmes **and technology to prevent desalination plant closures** during severe HABs | Richlen et al. 2010 | A |
| Gulf/Red-Sea SWRO pilot: TEP in RO feed correlates with membrane fouling; the 2008 shutdowns are attributed to TEP/pretreatment clogging | Li et al. 2016, *Desalination* 383 (KAUST) | A |

### 2.2b Shuqaiq, Red Sea — Aug 2021 (verified, added v4.1)
| Fact | Source | Grade |
|---|---|---|
| Bloom at the Shuqaiq intake: fish kills, reddish-brown discoloration, odour | *Desal. Water Treat.* 252 (2022) review | A |
| **RO production suspended**; pretreatment clogging + unacceptable feedwater quality (high SDI) | same | A |
| **~28% of total daily production lost**; pumping to Asir and Jazan cut **30%** | same | A |

**This is the closest thing we have to a Saudi plant-level bloom cost** — and it is a
production-loss event, not a membrane-death event, which is exactly the v4 latency framing.

### 2.3 The mechanism that makes a *software* intervention plausible (verified)
| Fact | Source | Grade |
|---|---|---|
| TEP — not algal cells alone — is a primary RO biofoulant; formed by crosslinking of acidic polysaccharides released by algae and bacteria | Meng et al. 2020, *Water Research* 181:115930 | A |
| **Full-scale Adom (Ashkelon, 300,000 m³/d): conventional pretreatment cut chlorophyll and SDI by ~90%, but TEP by only ~30%** | Berman et al., Adom plant study, *Desal. Water Treat.* | A |
| Algal organic matter accelerates conditioning-film → biofilm → biofouling | Marine algal bloom biofouling study, *Sci. Total Environ.* (2017) | A |
| Saudi SWRO plants with **subsurface (well) intakes** removed ~all algae, up to 99% bacteria, 84–100% biopolymer NOM, and a high share of TEP | Subsurface intake study, Red Sea / Jeddah (PubMed 26497939) | A |

The Adom number is the single most useful evidence we hold: **the plant's own pretreatment is
already measured as bad at removing TEP** (90% of the cells, 30% of the TEP). That is the gap
a TEP-aware decision layer exists to manage. The Jeddah result shows intake choice moves the
same needle — supporting interception as a real lever, while being honest that it is a capex
design result, not proof our controller works.

---

## 3. The gap — CORRECTED (v4.1)

> **v4 got this wrong.** v4 implied the missing piece was prediction. It is not.

### 3.1 What Saudi Arabia already has (verified, Oct 2026)

| What | Detail | Grade |
|---|---|---|
| **Monitoring buoys** | **35 smart buoys** across ~3,400 km of Red Sea + Arabian Gulf coast, streaming real-time data to a central control room | B (E25) |
| **Full detection stack** | satellite detection → drone field verification → smart buoys → mobile-lab confirmation | B (E26) |
| **AI forecasting, already deployed** | **SWCC, ACWA Power and TAQA run intake-quality models predicting HABs and high-turbidity events 24–72 h ahead**; ACWA attributes part of its 2025 Rabigh/Jubail efficiency gains to this | C (E27) |
| **Treatment trains** | DAF designed in for red tides (Ghallilah); UF in-line coagulation proven as bloom mode (Evides) | A/B (E9–E11) |

**Conclusion: prediction is solved in this market. Treatment hardware is solved. Pitching either
as our innovation would be wrong and a judge would catch it.**

### 3.2 The gap that actually exists

Every incumbent does one of two things:

1. **Forecast** — "a bloom is coming in 48 h" (E27). True, useful, and free.
2. **Apply a fixed treatment train** — DAF, or UF, or coagulation, the same way regardless of
   what is blooming (E9–E11).

**What nobody was found doing: selecting *which* treatment, for *which* species, at the lowest
cost.** The methods are not interchangeable:

- Depth-selective draw is void in **well-mixed** water — no clean layer to select.
- DAF suits **buoyant cells + particulate TEP**; it is poor at the dissolved fraction.
- Coagulation chemistry, oxidant tolerance and shear sensitivity all differ by taxon.
- A *Cochlodinium* or *Noctiluca* bloom and a diatom bloom at the same chlorophyll reading are
  **not the same problem** and should not get the same response.

So the operator's real question is not *"is a bloom coming?"* — they know. It is:

> **"Which of my available levers do I pull, in what order, for *this* species — at what
> confidence that it reaches me — and which combination costs me least?"**

That is a **decision problem**, and it is the product. It sits *on top of* the forecast and
*on top of* the existing treatment hardware; it does not replace either. **We consume the
forecast; we do not produce it** — a raw forecast is our input, and the controller's output is a
response, a timing and a confidence.

### 3.3 The response set the controller chooses among — the industry-standard five

The controller arbitrates among the five responses the industry's own reference manual prescribes
for a bloom, **named and ordered as that manual emphasises them**. Page-level citations and the
mined text are in `../research/RESPONSE_OPTIONS.md` (ledger E30–E37).

| # | Response | Action word | What it is | Best for / honest limit |
|---|---|---|---|---|
| **1** | **Subsurface / beach-well intake** | *avoid* | intercepts the load through the intake itself, acting as engineered pretreatment (E30) | removes nearly all algae and >90% bacteria, biopolymers virtually eliminated, SDI −75–90%, opex −5 to −30% (E29); **a capital project — years, not hours**; site hydrogeology must allow it |
| **2** | **Coagulation + DAF** | *separate gently* | low-shear flotation — the guide's "good choice for cell removal in areas likely to experience heavy algal blooms" (E30) | heavy-cell blooms; **but seawater practical removal is only 40–50%** (as low as 40%), full-scale seawater experience "very limited" (E31); poor at dissolved TEP |
| **3** | **Coagulation + granular media filtration** | *separate conventionally* | the **most commonly used SWRO pretreatment today** (E32) | algal removal **20–90%+**, TOC 20–30% single-stage / 40–60% two-stage (E32) |
| **4** | **Coagulation + UF/MF** | *polish* | membrane barrier for the residual | **>99% cell removal**; UF bloom-mode is stabilised by in-line coagulation at **0.5–1.5 mg Fe/L** (E33); shear can itself damage cells and *release* AOM, and large cells (_Noctiluca_) plug fibres (E33) |
| **5** | **Containment** | *throttle or stop* | the consented severe-bloom actions | reduce capacity or **shut down the RO**; **suspend chlorination**; add a non-oxidizing biocide (**DBNPA**); **CIP afterwards** (E35); direct production loss |
| — | **Oxidative lysis** (chlorination, copper, ferrate) | **rejected** | the counterfactual we never select | chlorination destroys cells, but "broken cells will release AOM, causing downstream fouling. **The AOM is more important in terms of negative impacts than the intact cells**" (E30) |

Options 1–4 *avoid, separate, capture or polish* the load; option 5 is the last resort. The guide
also lists what is **not** a solution, and we keep these out of the set: velocity caps (algal
entrainment), microstrainers and cartridge filters (both foul during blooms) (E36), and
oxidants/copper (lysis) (E30). Ultrasound remains a documented dead end at plant scale (E15).

![Surface intake vs subsurface intake](../figures/intake-types.svg)

*Conventional **surface intake** (left) vs **subsurface intake** (right) — a beach well drawing
through sand/alluvial material. Figure after Missimer et al. 2013 (E29), KAUST WDRC.*

**The response set is the plant's own treatment train — no hardware of ours.** The controller
proposes no physical treatment device we would build or sell; acoustophoresis (acoustic trapping
in flowing water) is a documented dead end at plant scale (E15). Every operational lever above
already belongs to the plant. The one structural option — subsurface intake — is likewise not our
hardware: it is a plant-design choice the operator would build, and the controller only makes the
capex case for it (E29, §3c of `../architecture/CONTROLLER_SPEC.md`).

**Why this reduces cost *and* risk.** Two independent axes:

- **Cost** — a fixed treatment train spends on the wrong lever. A diatom bloom and a buoyant
  dinoflagellate bloom do not respond to the same sequence; matching method to taxon stops
  paying for the wrong thing.
- **Risk of "popping the algae"** — lysis is the mechanism that releases intracellular organic
  matter, including TEP precursors, into the plant's feed. **Subsurface intake never touches the
  cell at all**, DAF is low-shear, and GMF/UF remove rather than rupture; chemical oxidants are
  the **rejected counterfactual** and the highest-lysis option in the set (E30). So choosing a
  non-lytic method where it is adequate lowers cost *and* lowers the fouling risk the whole
  project exists to avoid.

The FCI model prices each candidate against the plant's own cost structure and returns the
cheapest adequate response **for the species detected and the confidence that it arrives**. That
is the sale.

Every incumbent sells *"we removed X% of algae."* Nobody was found selling *"here is which
method for this species, here is what it will cost, and here is the evidence afterwards."*
That narrower gap is graded **D/X** — our reasoning plus a failed search — so we hold it
skeptically, not triumphantly.

### 3.4 The metric: Fouling-Cost Impact (FCI)

> **FCI (SAR per event, or SAR/month)** = lost-production cost + chemical & pretreatment cost +
> accelerated membrane/CIP amortisation attributable to a bloom's load, **given the chosen
> response** and the plant's own tariff and COGS.

FCI is a **decision number**, not a forecast: it takes a bloom signal (forecast or observed),
prices it against the plant's actual cost structure, and prices **each candidate response** from
the industry-standard five of §3.3 (subsurface intake / coagulation + DAF / coagulation + GMF /
coagulation + UF-MF / containment) against it — then returns the cheapest adequate option **for
the species detected and the confidence it arrives**. Full specification:
`../architecture/FCI_MODEL.md`. Calibration protocol: `../feasibility/RETROSPECTIVE_PROTOCOL.md`.

---

## 4. The controller: a forecast alert and a risk-and-cost decision layer

BloomShield adds two capabilities on top of the forecast and the hardware the plant already owns.
Everything below is **software-only** — it moves a tap and a dose, nothing physical.

### 4.1 Forecast alert — lead time and probability

The controller raises an alert in the form an operator can actually act on:

> **Bloom expected to reach the intake in ~8 hours, P = 62%.**

The alert carries two things a raw forecast does not: a **lead time** (the working window before
the load arrives) and a **probability** (the confidence that it does). That window is the whole
point — it is time to **top up coagulant and chemical stocks, prepare storage, staff the shift,
and pre-position DAF or UF** so the response is already running when the load arrives. Response
**latency — not membrane destruction — is the dominant verified bloom cost** (E20): both the Sept
2026 Israeli event and Shuqaiq 2021 were *production-loss* events, and the feared membrane
deterioration in Sept 2026 never materialised (E7). A raw 24–72 h forecast (E27) tells the plant
*that* a bloom is coming; it does not turn that into a lead time, a probability, or a decision.

### 4.2 Risk-and-cost decision layer — when to act, and at what confidence

A bloom warning is not a decision. The operator still has to weigh the cost of acting and being
wrong against the cost of waiting and being hit. The controller does that explicitly:

> **Act when** p > p* = C_fa / (C_fa + (C_hit − C_mit)), equivalently **p* = 1 / (1 + R)** with
> **R = (C_hit − C_mit) / C_fa**, where
> **p** = probability the bloom reaches the intake within the lead time;
> **C_fa** = cost of acting and being wrong (wasted pre-dosing or an unnecessary throttle);
> **C_hit** = cost if the bloom hits while you waited (production loss + extra chemicals + CIP +
> membrane amortisation);
> **C_mit** = residual cost if it hits but you had prepared.

**Worked default:** C_hit − C_mit = **250,000 SAR** and C_fa = **25,000 SAR** give R = 10 and
**p* ≈ 9%**. *SIMULATED — consistent with the FCI model's event magnitudes (total bloom event
897,181 SAR; `../architecture/FCI_MODEL.md`).*

**The insight, stated plainly:** because the payoff is **asymmetric** — the hit costs ten times
what a false alarm costs — a bloom probability as low as **roughly 10% already justifies
pre-dosing**. A raw forecast gives the operator no way to know that, so the rational move on a
10% warning stays invisible without the cost layer. This is the decision the product sells.

**The threshold moves with the action — and it should.** The rule applies **per response**, not
once for the whole plant, because each response carries its own C_fa:

- A cheap, reversible **coagulant top-up** has a low C_fa, so it trips at a low p — worth doing
  early and often.
- An expensive, hard-to-reverse **throttle or shutdown** has a high C_fa, so it must demand a
  **much higher p** before it is worth doing.

**We cannot calibrate C_hit, C_mit or C_fa without one real plant's bloom + CIP + chemical +
production records (M1/G1).** Until then every figure in this subsection is **SIMULATED** and the
threshold is illustrative, not a setpoint.

Layer behaviour: the controller works *with* the plant's existing hardware rather than against
m³/s of water — it moves a **tap** and a **dose**. No physical treatment device is proposed —
acoustophoresis in flowing water remains infeasible (E15) — and the product is this decision
layer, not hardware.

---

## 5. Who suffers, who pays, who buys

- **Sufferer:** plant uptime, chemical budget, membrane life, and the water-security mandate.
- **Buyer:** SWRO operators and their corporate owners — **SWCC**, **ACWA Power**, Veolia
  Arabia, Doosan Enerbility, Metito; internationally the Israeli and UAE coastal plants.
- **Economic context (secondary sources — re-verify before quoting in a deck):** Saudi Arabia
  is the world's largest desalinated-water producer (SWCC-scale capacity reported at
  7.5–9 M m³/day; the National Transformation Program cites growth from 4.6 M m³/day in 2016
  toward ~16 M m³/day of production capacity). Membrane replacement is commonly quoted at
  5–10% of SWRO OPEX and chemicals at 5–15% (industry analyses). **Grade B/C — cite as
  industry estimates, never as audited numbers.**

---

## 6. Falsifiable claims (state these before spending anything)

1. **Bloom exposure is visible in plant cost records** — bloom months are distinguishable from
   baseline months in CIP frequency, chemical dosing and/or production. *Testable on 12–24
   months of one plant's records. Falsified if no signal exceeds noise.*
2. **FCI can be computed from public bloom data + plant records within a stated error band**
   (target ±40% on event cost). *Falsified if the model cannot beat a naive "average bloom
   month" baseline.*
3. **Earlier response reduces cost** — acting at the low threshold p* (a cheap pre-dose while the
   lead time is still open) costs less than reacting only at CRITICAL (full train + throttle).
   *Testable in simulation, then pilot. Falsified if the CRITICAL-only strategy is never more
   expensive.*
4. **The no-oxidant rule does not cost performance** — the lysis-avoiding sequence does not
   leave a higher TEP/fouling load than the oxidant route. *Weakest claim; needs a partner
   plant or literature-only hedging. Say so out loud rather than papering over it.*

---

## 7. Open items (v4)
- [ ] One plant's records (M1 / G1) — the single blocker.
- [ ] A plant-level **cost per bloom event** from a real operator (today we only have
      state-level and news-level numbers).
- [ ] Confirmation that Gulf TEP loading is dominant **relative to other foulants** in a Saudi
      SWRO plant (literature leans yes; no Saudi plant-level TEP series found yet).
- [ ] Whether any GCC operator already runs bloom-linked dosing rule-chains — if yes, we are
      competing with an internal script, which is a much harder sale than competing with nothing.
