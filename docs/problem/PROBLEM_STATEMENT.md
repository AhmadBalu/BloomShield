# BloomShield v4 — Problem Statement & Positioning
## From "algae present" to "response latency": the bloom-cost problem, stated as money

**Date:** Oct 10, 2026 · **Status:** v4.9 (Oct 13, 2026) — forecast-aware adaptive pretreatment controller · **Author:** Ahmd + Hermes
_(Body markers `v4.1`/`v4.2` are historical change notes — when each correction landed.)_
**Supersedes:** v3 `problem/PROBLEM_STATEMENT.md` (v3 remains in the repo as lineage)

> **v4.9 note (2026-10-13).** The photo-based bloom identification / fisher-reporting feature
> (v4.7–v4.8) was **removed from the project by founder decision** — it is no longer part of any
> product surface, and `../architecture/DETECTION_LAYER.md` was deleted (git history preserves
> it). The species gap described in §3.2 stands as an open gap; the plant's lab sample remains
> the only taxon input. Ledger **E53/E54 struck** as **RETRACTED/RETIRED v4.9**.

---

## 0. One-line thesis

> **BloomShield is a forecast-aware adaptive pretreatment controller: it consumes the bloom
> risk it predicts from the site's own measured record — sharpened by any forecast the plant already receives — and decides *which* pretreatment
> response to run, *when*, and *at what confidence*, so the plant acts before the bloom reaches
> the intake rather than after.**
>
> A bloom does not have to destroy your membranes to cost you money. It costs you when the
> response is **wrong for the species** — or arrives after the load. We predict the risk from our own measured record, then decide
> (Saudi already forecasts 24–72 h ahead; see §3.1) and we don't sell treatment hardware (they
> have DAF and UF). We sell the **decision**: which method, for *this* species, at what
> confidence and what cost — priced in fouling-$, not in cells removed.
>
> **We predict the site's bloom risk ourselves; we also consume any event forecast the plant already gets.** Day-level event forecasting is already a commodity in
> this market: **SWCC, ACWA Power and TAQA run AI intake-quality models 24–72 h ahead** (E27) —
> that operator-side forecast is the plant-facing one we consume. Separately, the state runs
> **35 smart buoys** across ~3,500 km of coast (E25), but these belong to the **National Center
> for Environmental Compliance (NCEC)** and are **environmental monitoring, not plant-intake
> operations**; whether the feed reaches SWCC/SWA intake teams is not established. We exist
> *downstream* of the operators' forecasts, converting them into a decision a plant can act on.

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

**The measured model, stated up front (added v4.10).** Our onset model is a HistGradientBoosting
classifier on **one pier's daily chlorophyll + temperature**. On a **572-day unseen holdout** it
reaches **73.9% precision at 61.5% recall (ROC-AUC 0.899, PR-AUC 0.703)**, catches **10 of 10 major
blooms** with a median **first warning of 10 days (range 2–30)**, fires the DISPATCH (CUSUM) tier at **73%**,
and misses **one sudden-onset major** — against a measured ceiling of 73.9% at ≥61.5% recall on this data (no threshold does better). Every
figure lives in `../../machine learning/` (the source of truth for numbers). It is measured on
**California** water; **nothing is validated on Saudi water yet** (the satellite-only replication
returns an honest no-skill result).

---

## 1. The v4 framing change: latency, not lysis

v3 framed the problem as *"killing algae releases TEP, which fouls the membrane."* That
mechanism is real (TEP is a primary RO biofoulant, and lysis adds to it) — but the
**strongest evidence we now hold points at a different, harder-to-argue-away cost: response
latency.**

What actually happened at Shuqaiq in August 2021 (verified, see §2): a bloom hit the Red Sea
intake and the **entire Shuqaiq RO production system was suspended**, costing **~28% of total
daily production** and a **30% cut in water pumped to the Asir and Jazan regions**. The
documented cause was **clogging of the pretreatment systems and unacceptable feedwater quality
(high SDI)** — not destroyed membranes. The plant failed because **turbidity and organic load
outran the pretreatment train's ability to respond**, forcing throttling and shutdown.

So the product is not an algae killer. It is a **response accelerator**:

| v3 framing | v4 framing |
|---|---|
| Avoid lysis → avoid TEP → avoid membrane fouling | **Cut response latency** → keep pretreatment ahead of the bloom → avoid throttling, shutdown and chemical over-spend |
| Membrane-fouling-$ as the headline | **Lost production + chemical/pretreatment-$ as the headline**; membrane risk as a second-order term |

Lysis avoidance stays as a **design rule** (don't make the load worse), not as the sales
pitch. This is a real correction: v3's headline rested on a membrane-replacement claim that
the documented plant-level events contradict — Shuqaiq's cause was pretreatment clogging and
feedwater quality, and the 2008–09 Gulf shutdowns were attributed to TEP/pretreatment clogging —
and it overlooked that the biggest verified loss was uptime.

---

## 2. The evidence, with dates

### 2.1 Shuqaiq, Red Sea, Saudi Arabia — August 2021 (verified; the lead case)
| Fact | Source | Grade |
|---|---|---|
| Bloom at the Shuqaiq intake: fish kills, reddish-brown discoloration, odour | *Desal. Water Treat.* 252 (2022) review | A |
| **RO production suspended**; the cause was **clogging of the pre-treatment systems and/or unacceptable RO feedwater quality (high rates of silt density index, SDI)** | same | A |
| **~28% of total daily production lost**; pumping to the Asir and Jazan regions cut **30%** | same | A |

**Why this matters to us:** this is a **Saudi plant on the Saudi Red Sea coast**, and it is a
**production-loss event, not a membrane-death event** — the documented cause was pretreatment
clogging and unacceptable feedwater quality, which is exactly the v4 latency framing. It cost
**water delivered to two regions**, so it is a water-security event, not an OPEX line.

### 2.2 2008–09 — Arabian Gulf (verified)
| Fact | Source | Grade |
|---|---|---|
| *Cochlodinium polykrikoides* bloom, Aug 2008 – Mar 2009, first documented in the Arabian Gulf; >650 t fish deaths; desalination plants forced to shut down for **weeks to months** | Richlen et al. 2010, *Harmful Algae* | A/B |
| The authors explicitly call for monitoring programmes **and technology to prevent desalination plant closures** during severe HABs | Richlen et al. 2010 | A |
| Gulf/Red-Sea SWRO pilot: TEP in RO feed correlates with membrane fouling; the 2008 shutdowns are attributed to TEP/pretreatment clogging | Li et al. 2016, *Desalination* 383 (KAUST) | A |

### 2.3 The mechanism that makes a *software* intervention plausible (verified)
| Fact | Source | Grade |
|---|---|---|
| TEP — not algal cells alone — is a primary RO biofoulant; formed by crosslinking of acidic polysaccharides released by algae and bacteria | Meng et al. 2020, *Water Research* 181:115930 | A |
| **A full-scale 300,000 m³/d Mediterranean SWRO plant: conventional pretreatment cut chlorophyll and SDI by ~90%, but TEP by only ~30%** | Berman et al., *Desal. Water Treat.* (peer-reviewed) | A |
| Algal organic matter accelerates conditioning-film → biofilm → biofouling | Marine algal bloom biofouling study, *Sci. Total Environ.* (2017) | A |
| Saudi SWRO plants with **subsurface (well) intakes** removed ~all algae, up to 99% bacteria, 84–100% biopolymer NOM, and a high share of TEP | Subsurface intake study, Red Sea / Jeddah (PubMed 26497939) | A |

This full-scale number is the single most useful evidence we hold: **the plant's own pretreatment
is already measured as bad at removing TEP** (90% of the cells, 30% of the TEP). That is the gap the
decision layer exists to **price and sequence** — which response, at what confidence, for what
cost — **not a claim that it manages the TEP or the fouling load.** The Jeddah result shows intake
choice moves the same needle — supporting interception as a real lever, while being honest that it is a capex
design result, not proof our controller works.

---

## 3. The gap — CORRECTED (v4.1)

> **v4 got this wrong.** v4 implied the missing piece was prediction. It is not.

### 3.1 What Saudi Arabia already has (verified, Oct 2026)

| What | Detail | Grade |
|---|---|---|
| **Monitoring buoys** | **35 smart buoys** across ~3,500 km of Red Sea + Arabian Gulf coast, run by the **National Center for Environmental Compliance (NCEC)** — **environmental monitoring, not plant-intake operations**; whether the feed reaches SWCC/SWA intake teams is not established | B (E25) |
| **Full detection stack** | satellite detection → drone field verification → smart buoys → mobile-lab confirmation (the buoy leg is NCEC environmental monitoring) | B (E26) |
| **AI forecasting, already deployed** | **SWCC, ACWA Power and TAQA run their own intake-quality models predicting HABs and high-turbidity events 24–72 h ahead** — this operator-side forecast is the plant-facing one we consume; ACWA attributes part of its 2025 Rabigh/Jubail efficiency gains to this | C (E27) |
| **Treatment trains** | DAF designed in for red tides (Ghallilah); UF in-line coagulation proven as bloom mode (Evides) | A/B (E9–E11) |

**Conclusion: prediction is solved in this market. Treatment hardware is solved. Pitching either
as our innovation would be wrong and a judge would catch it.**

### 3.2 The gap that actually exists

Every incumbent does one of two things:

1. **Forecast** — "a bloom is coming in 48 h" (E27). True, useful, and free.
2. **Apply a fixed treatment train** — DAF, or UF, or coagulation, the same way regardless of
   what is blooming (E9–E11).

**What was found — and the narrowest claim that survives.** The adjacent space is **occupied**, and
the occupants are named: **SEAWATCH® (Fugro)** already forecasts desalination intake water quality 7
days out and states pretreatment (DAF, chemical dosing) "can be activated before the event arrives";
**Spectromarine** already sells "predictive biofouling control" with SCADA integration and "decision
enablement, not reporting" (both vendor material, grade **C**); **Luhede et al. 2025** derives the
same act/wait cost threshold for a fishery (grade **A**); the **2026 EO/ML paper** owns the regional
forecast layer (`../research/DECISION_LAYER_PRIOR_ART.md`). What survives is only a **domain transfer
(grade D)** — applying cost-loss decision theory at a SWRO intake, with a no-lysis-constrained
response menu — and it is **not a moat** (an incumbent can add it in a sprint; ledger E21 retracted,
C18). The methods are not interchangeable, which is why *which* method for *which* species still
matters:

- Depth-selective draw is void in **well-mixed** water — no clean layer to select.
- DAF suits **buoyant cells + particulate TEP**; it is poor at the dissolved fraction.
- Coagulation chemistry, oxidant tolerance and shear sensitivity all differ by taxon.
- A *Cochlodinium* or *Noctiluca* bloom and a diatom bloom at the same chlorophyll reading are
  **not the same problem** and should not get the same response.

**The species gap, as its own element of the problem.** Every signal the plant and the
forecaster hold is a *concentration*: chlorophyll-a, turbidity, an intake-quality index. None of
them returns a **taxon**. At the intake, at the moment the decision has to be made, the plant
generally does **not** know whether the bloom is a buoyant dinoflagellate, a diatom or a
cyanobacterium — and the species is what decides which response is right (the bullets above). The
plant's lab sample can name the organism, but it is a spot check that arrives late. That is a gap
in the *observation*, not in the forecast — and it stays an **open gap**: no photo-based or
community-reporting component fills it (a v4.7–v4.8 design proposal to that effect was **removed
from the project in v4.9** by founder decision; ledger E53/E54 struck as RETRACTED/RETIRED).
The plant's lab sample remains the only taxon input, and the species-aware selection below runs
on it when it exists and on the concentration signals when it does not.

So the operator's real question is not *"is a bloom coming?"* — they know. It is:

> **"Which of my available levers do I pull, in what order, for *this* species — at what
> confidence that it reaches me — and which combination costs me least?"**

That is a **decision problem**, and it is the product. It sits *on top of* the forecast and
*on top of* the existing treatment hardware; it does not replace either. **We predict the risk, and we consume the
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
| **5** | **Containment** | *throttle or stop* | the consented severe-bloom actions | reduce capacity or **shut down the RO**; **suspend chlorination**; add a non-oxidizing biocide (**DBNPA**); **CIP afterwards** (E35); direct production loss. *Suspending chlorination is paired with the plant's toxin barrier and toxin monitoring — never a substitute for them (ledger #11 / G-n)* |
| — | **Oxidative lysis** (chlorination, copper, ferrate) | **rejected** | the counterfactual we never select | chlorination destroys cells, but "broken cells will release AOM, causing downstream fouling. **The AOM is more important in terms of negative impacts than the intact cells**" (E30) |

Options 1–4 *avoid, separate, capture or polish* the load; option 5 is the last resort. The guide
also lists what is **not** a solution, and we keep these out of the set: velocity caps (algal
entrainment), microstrainers and cartridge filters (both foul during blooms) (E36), and
oxidants/copper (lysis) (E30). We propose no physical treatment device of any kind (E15).

![Surface intake vs subsurface intake](../figures/intake-types.svg)

*Conventional **surface intake** (left) vs **subsurface intake** (right) — a beach well drawing
through sand/alluvial material. Figure after Missimer et al. 2013 (E29), KAUST WDRC.*

**The response set is the plant's own treatment train — no hardware of ours.** The controller
proposes no physical treatment device we would build, buy or sell (E15). Every operational lever above
already belongs to the plant. The one structural option — subsurface intake — is likewise not our
hardware: it is a plant-design choice the operator would build, and the controller only makes the
capex case for it (E29, §3c of `../architecture/CONTROLLER_SPEC.md`).

**Why this reduces cost *and* the load you hand to the plant.** Two independent axes (a design
rule, not a fouling-control claim):

- **Cost** — a fixed treatment train spends on the wrong lever. A diatom bloom and a buoyant
  dinoflagellate bloom do not respond to the same sequence; matching method to taxon stops
  paying for the wrong thing.
- **Risk of "popping the algae"** — lysis is the mechanism that releases intracellular organic
  matter, including TEP precursors, into the plant's feed. **Subsurface intake never touches the
  cell at all**, DAF is low-shear, and GMF/UF remove rather than rupture; chemical oxidants are
  the **rejected counterfactual** and the highest-lysis option in the set (E30). So choosing a
  non-lytic method where it is adequate is a **design rule — don't make the load worse** — and
  **not a claim that we control, reduce or optimise the fouling load** (§0, C14).

The FCI model prices each candidate against the plant's own cost structure and returns the
cheapest adequate response **for the species detected and the confidence that it arrives**. That
is the sale.

**Where the species input comes from.** Where the plant already knows the taxon (a lab sample, a
historian flag), that is the input. Where it does not, the species axis is simply absent — the
selection falls back on the concentration signals and states the unknown. (The v4.7–v4.8
photo/community-reporting design that filled this slot was **removed in v4.9** by founder
decision; ledger E53/E54 struck as RETRACTED/RETIRED.)

The "unoccupied space" claim is **falsified and retracted** (ledger E21 retracted,
C18). What was found: **SEAWATCH® (Fugro)** already sells desalination intake forecasts and
pre-event DAF/dosing activation; **Spectromarine** already sells "predictive biofouling control ...
decision enablement, not reporting"; both are vendor material (grade **C**). The narrowest claim
that survives is a **domain transfer (grade D)** — applying cost-loss decision theory at an SWRO
intake with a no-lysis response menu — and it is **not a moat**: an incumbent can add it in a
sprint. We hold it as a thesis to test, not an asset.

### 3.4 The metric: Fouling-Cost Impact (FCI)

> **FCI (SAR per event, or SAR/month)** = lost-production cost + chemical & pretreatment cost +
> accelerated membrane/CIP amortisation attributable to a bloom's load, **given the chosen
> response** and the plant's own tariff and COGS.

FCI is a **decision number**: it takes a bloom risk (predicted from our measured record, or from an observed/forecast signal),
prices it against the plant's actual cost structure, and prices **each candidate response** from
the industry-standard five of §3.3 (subsurface intake / coagulation + DAF / coagulation + GMF /
coagulation + UF-MF / containment) against it — then returns the cheapest adequate option **for
the species detected and the confidence it arrives**. Full specification:
`../architecture/FCI_MODEL.md`. Calibration protocol: `../feasibility/RETROSPECTIVE_PROTOCOL.md`.

---

## 4. The controller: a forecast alert and a risk-and-cost decision layer

BloomShield adds two capabilities on top of the plant's own instrumentation and any forecast it receives — both to be established in the site audit, not assumed here.
Everything below is **software-only** — it moves a tap and a dose, nothing physical.

### 4.1 Forecast alert — lead time and probability

The controller raises an alert in the form an operator can actually act on:

> **Bloom expected to reach the intake in ~8 hours, P = 62%.**

The alert carries two things a raw forecast does not: a **lead time** (the working window before
the load arrives) and a **probability** (the confidence that it does). That window is the whole
point — it is time to **top up coagulant and chemical stocks, prepare storage, staff the shift,
and pre-position DAF or UF** so the response is already running when the load arrives. Response
**latency — not membrane destruction — is the dominant verified bloom cost** (E20): the 2008–09
Gulf shutdowns lasted weeks to months and Shuqaiq 2021 lost ~28% of daily production, with the
cause documented as pretreatment clogging and feedwater quality, not membrane failure (E5, E28). A raw 24–72 h forecast (E27) tells the plant
*that* a bloom is coming; it does not turn that into a lead time, a probability, or a decision.
The controller's `p` comes from **our own measured onset model** (73.9% precision @ 61.5% recall,
ROC-AUC 0.899 on a 572-day unseen holdout; `../../machine learning/`) where the plant's own record
supports it, or from the consumed forecast where an event is already inbound.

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
**p* ≈ 9%** (valid only while R ≥ 9). *SIMULATED — consistent with the FCI model's event
magnitudes (total bloom event 897,181 SAR; `../architecture/FCI_MODEL.md`).*

**Condition on the headline (required reading).** Because R is a **ratio**, an **equal error in
both costs cancels** — what matters is whether the *ratio* holds, not the absolute numbers. The
"act at ~10%" headline holds **only while R ≥ 9**. At **R = 2.5 the same rule says WAIT on a 10%
signal (p* = 28.6%)**. So p* ≈ 9% is never a measured setpoint: it is the value of `1/(1+R)` at
the modelled default `R = 10`, and it moves with the plant's own cost pair.

**The insight, stated plainly:** because the payoff is **asymmetric** — the hit costs ten times
what a false alarm costs — a bloom probability as low as **roughly 10% already justifies
pre-dosing** *(while R ≥ 9)*. A raw forecast gives the operator no way to know that, so the
rational move on a 10% warning stays invisible without the cost layer. This is the decision the product sells.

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
m³/s of water — it moves a **tap** and a **dose**. No physical treatment device is proposed
(E15) — and the product is this decision layer, not hardware.

---

## 5. Who suffers, who pays, who buys

- **Sufferer:** plant uptime, chemical budget, membrane life, and the water-security mandate.
- **Buyer:** the **operators/developers** who run the plants under 25-year build-own-operate
  contracts — **ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy &
  Water, Metito** — with operation and performance teams deciding when pretreatment starts. **Not
  SWA** (the sector regulator and capital-project client) and **not SWPC** (the offtaker that
  tenders the PPP/IWP projects and writes the specs — a gate, not a buyer). **SWCC**, the
  incumbent government operator, is reachable via its **Institute for Innovation in Water
  Technologies and Advanced Research**; the realistic student entry point is **SWIC's Desalination
  Technology Incubation and Acceleration Program**.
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
3. **Earlier response reduces cost** — acting at the low threshold p* (while R ≥ 9; a cheap pre-dose
   while the lead time is still open) costs less than reacting only at CRITICAL (full train +
   throttle).
   *Testable in simulation, then pilot. Falsified if the CRITICAL-only strategy is never more
   expensive.*
4. **The no-oxidant rule does not cost performance** — the lysis-avoiding sequence is **not
   expected** to leave a higher TEP/fouling load than the oxidant route; this is an untested design
   assumption (**don't make the load worse**), **not** a claim that we reduce or control the load.
   *Weakest claim; needs a partner plant or literature-only hedging. Say so out loud rather than
   papering over it.*

---

## 7. Open items (v4)
- [ ] One plant's records (M1 / G1) — the single blocker.
- [ ] A plant-level **cost per bloom event** from a real operator (today we only have
      state-level and news-level numbers).
- [ ] Confirmation that Gulf TEP loading is dominant **relative to other foulants** in a Saudi
      SWRO plant (literature leans yes; no Saudi plant-level TEP series found yet).
- [ ] Whether any GCC operator already runs bloom-linked dosing rule-chains — if yes, we are
      competing with an internal script, which is a much harder sale than competing with nothing.
