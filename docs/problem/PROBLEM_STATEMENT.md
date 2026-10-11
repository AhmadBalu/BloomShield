# BloomShield v4 — Problem Statement & Positioning
## From "algae present" to "response latency": the bloom-cost problem, stated as money

**Date:** Oct 10, 2026 · **Status:** v4 · **Author:** Ahmd + Hermes
**Supersedes:** v3 `problem/PROBLEM_STATEMENT.md` (v3 remains in the repo as lineage)

---

## 0. One-line thesis

> A bloom does not have to destroy your membranes to cost you money. It costs you when it
> arrives faster than your pretreatment can respond. We sell the **number** (what this bloom
> is about to cost) and the **control loop** (how to stay ahead of it) — measured in
> fouling-$, not in cells removed.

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

## 3. The metric: Fouling-Cost Impact (FCI)

> **FCI (SAR per event, or SAR/month)** = lost-production cost + chemical & pretreatment cost +
> accelerated membrane/CIP amortisation attributable to a bloom's load, **given the chosen
> response** and the plant's own tariff and COGS.

FCI is a **decision number**, not a forecast: it takes a bloom signal (forecast or observed),
prices it against the plant's actual cost structure, and prices each candidate response
(depth-switch / gentle coag + DAF / UF in-line / throttle) against it. Full specification:
`../architecture/FCI_MODEL.md`. Calibration protocol: `../feasibility/RETROSPECTIVE_PROTOCOL.md`.

Every incumbent sells *"we removed X% of algae."* Nobody sells *"here is what this bloom will
cost you, here is the cheapest response that doesn't make it worse, and here is the evidence
afterwards."* That gap is the product — and it is graded **D/X** (nobody found doing it), which
means we must hold it skeptically, not triumphantly.

---

## 4. The two layers (unchanged from v3, repriced)

| Layer | What it is | Why an operator pays |
|---|---|---|
| **A — Fouling-$ Copilot** | Bloom signal → FCI + response recommendation + post-event savings report | Replaces guesswork during the weeks a bloom is live; produces a defensible number for finance, regulators and insurers |
| **B — Response Control** | Closed-loop sequencing: depth selection → gentle coagulation + DAF → UF in-line coagulation backup, with a hard **no-oxidant** guardrail | Cuts response latency; prevents the "dial everything up at once" reaction that raises chemical cost and adds lysis |

Layer B is the only mitigation that scales without fighting m³/s of water: you move a **tap**
and a **dose**, not a water mass (v2's plant-scale acoustic treatment is dead — 400–700 mL/min
per channel, ~1,000 channels for a 1% slipstream of a 100k m³/d plant).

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
