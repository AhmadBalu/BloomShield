# BloomShield v4 — Problem Statement & Positioning
## From "algae present" to "response latency": the bloom-cost problem, stated as money

**Date:** Oct 10, 2026 · **Status:** v4 · **Author:** Ahmd + Hermes
**Supersedes:** v3 `problem/PROBLEM_STATEMENT.md` (v3 remains in the repo as lineage)

---

## 0. One-line thesis

> A bloom does not have to destroy your membranes to cost you money. It costs you when the
> response is **wrong for the species** — or arrives after the load. We don't forecast
> (Saudi already forecasts 24–72 h ahead) and we don't sell treatment hardware (they have DAF
> and UF). We sell the **choice**: which method, for *this* species, at the least cost — priced
> in fouling-$, not in cells removed.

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

- Ultrasonic disruption works on **buoyancy-regulating** species (gas vesicles) and is
  **species- and program-specific** — the wrong program does nothing, and algae develop
  resistance to a fixed one (E29/E30).
- DAF suits **buoyant cells + particulate TEP**; it is poor at the dissolved fraction.
- Coagulation chemistry, oxidant tolerance and shear sensitivity all differ by taxon.
- A *Cochlodinium* or *Noctiluca* bloom and a diatom bloom at the same chlorophyll reading are
  **not the same problem** and should not get the same response.

So the operator's real question is not *"is a bloom coming?"* — they know. It is:

> **"Which of my available levers do I pull, in what order, for *this* species — and which
> combination costs me least?"**

That is a **decision problem**, and it is the product. It sits *on top of* the free forecast and
*on top of* the existing treatment hardware; it does not replace either.

### 3.3 The method set the decision layer chooses among

| Method | Best for | Constraint |
|---|---|---|
| **Depth-selective intake** | stratified column, clean layer exists | void in well-mixed water (E12) |
| **Gentle coagulation + DAF** | buoyant cells, particulate TEP | poor at dissolved/colloidal TEP (E10) |
| **UF + in-line coagulation** | dissolved/colloidal TEP residual | needs the in-line fix (E11) |
| **Ultrasonic — buoy-mounted** | buoyancy-regulating taxa; **fixed point, so not a "flowing intake"** | low power only (high power lyses, E34); species/program-specific (E30); **open-coast efficacy unproven → PILOT** (E36) |
| **Ultrasonic — enclosed pre-intake basin** | buoyancy-regulating taxa | same limits; controlled residence time |
| **Controlled throttle** | load beyond pretreatment capacity | direct production loss |
| **Oxidant** | — | **flagged and logged against**; lysis adds foulant (design rule §1) |

**Why this reduces cost *and* risk.** Two independent axes:

- **Cost** — a fixed treatment train spends on the wrong lever. A diatom bloom does not respond
  to ultrasonic disruption (no gas vesicles to target), so running it wastes energy and time;
  a buoyant dinoflagellate bloom does. Matching method to taxon stops paying for the wrong thing.
- **Risk of "popping the algae"** — lysis is the mechanism that releases intracellular organic
  matter, including TEP precursors, into the plant's feed. **Low-power ultrasonic is non-lytic**
  (E34) and **depth-selective intake never touches the cell at all**; chemical oxidants rupture
  cells and are the highest-lysis option in the set. So choosing a non-lytic method where it is
  adequate lowers cost *and* lowers the fouling risk the whole project exists to avoid.

**The buoy insight.** Saudi already operates **35 moored, powered, telemetered monitoring buoys**
(E25). Mounting a low-power transducer on that existing fleet is a **retrofit, not new
infrastructure** — the platform, power and comms are already paid for, and the buoys already sit
between the open bloom and the coast. A moored buoy is a **fixed point**, so it is not the
"flowing open-sea intake" that E32 rules out. What remains unproven is **open-coast efficacy at
fleet scale** (E36) — which is why we call it a pilot, not a result.

The FCI model prices each candidate against the plant's own cost structure and returns the
cheapest adequate sequence **for the species detected**. That is the sale.

Every incumbent sells *"we removed X% of algae."* Nobody was found selling *"here is which
method for this species, here is what it will cost, and here is the evidence afterwards."*
That narrower gap is graded **D/X** — our reasoning plus a failed search — so we hold it
skeptically, not triumphantly.

### 3.4 The metric: Fouling-Cost Impact (FCI)

> **FCI (SAR per event, or SAR/month)** = lost-production cost + chemical & pretreatment cost +
> accelerated membrane/CIP amortisation attributable to a bloom's load, **given the chosen
> response** and the plant's own tariff and COGS.

FCI is a **decision number**, not a forecast: it takes a bloom signal (forecast or observed),
prices it against the plant's actual cost structure, and prices **each candidate response**
(depth-switch / gentle coag + DAF / UF in-line / species-selected ultrasonic / throttle)
against it — then returns the cheapest adequate option **for the species detected**. Full
specification: `../architecture/FCI_MODEL.md`. Calibration protocol:
`../feasibility/RETROSPECTIVE_PROTOCOL.md`.

---

## 4. The two layers (unchanged from v3, repriced)

| Layer | What it is | Why an operator pays |
|---|---|---|
| **A — Fouling-$ Copilot** | Bloom signal → FCI + response recommendation + post-event savings report | Replaces guesswork during the weeks a bloom is live; produces a defensible number for finance, regulators and insurers |
| **B — Response Control** | Closed-loop sequencing: depth selection → gentle coagulation + DAF → UF in-line coagulation backup, **with species-selected ultrasonic available for an enclosed pre-intake basin**, and a hard **no-oxidant** guardrail | Cuts response latency; prevents the "dial everything up at once" reaction that raises chemical cost and adds lysis |

Layer B works *with* the plant's existing hardware rather than against m³/s of water: for the
in-line train you move a **tap** and a **dose**. The one physical-treatment option we admit —
**ultrasonic** — is scoped to an **enclosed pre-intake basin**, where residence time exists and
the vendor evidence base (lakes, reservoirs, storage ponds) actually applies (E29/E32). It is
**not** the v2 acoustophoresis claim: acoustic trapping in flowing water remains infeasible
(E15), and that distinction is the whole point (E33).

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
3. **Earlier response reduces cost** — reacting at WATCH (pre-dose, depth bias) costs less than
   reacting at CRITICAL (full train + throttle). *Testable in simulation, then pilot. Falsified
   if the CRITICAL-only strategy is never more expensive.*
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
