# BloomShield v4 — Executive Summary
## One page. Everything else in this directory is the evidence behind it.

**For:** a desalination plant manager, an operator's innovation team, or a MiyahThon judge.
**Date:** Oct 10, 2026 · **Team:** 4 CS students, Effat University, Jeddah.

---

**The problem.** When a bloom arrives, the plant's answer is improvised. In Sept 2026 a
100 km × 7 km microalgae carpet took **five of six** Israeli coastal desalination plants offline —
the six supply more than 60% of the country's drinking water. Weeks later three were still at
reduced capacity. The state spent ~$15M on replacement membranes as insurance; the feared
membrane damage never materialised. **The loss was uptime, chemicals and pretreatment overload —
not dead membranes.** And the emergency answer was an aerial copper algicide spray whose results
were never published.

**Why the current tools don't fix it — CORRECTED (v4.1).** We previously implied that bloom
prediction was the missing piece. **It is not, and we were wrong to suggest it.** Saudi Arabia
already runs **35 smart monitoring buoys** across ~3,400 km of Red Sea and Arabian Gulf
coastline, feeding a central control room, on top of a satellite → drone → buoy → mobile-lab
stack. **SWCC, ACWA Power and TAQA already run AI intake-quality models that predict blooms and
high-turbidity events 24–72 hours ahead.** Treatment hardware is not missing either: DAF was
designed into Ghallilah specifically for red tides, and UF with in-line coagulation is the
proven bloom-mode fix at Evides. Pitching prediction or hardware would be wrong.

**The gap that actually exists: nobody picks the method by species.** Every incumbent either
*forecasts* (useful, free, already done) or runs **one fixed treatment train regardless of what
is blooming**. Those are not interchangeable responses. Ultrasonic disruption only works on
buoyancy-regulating taxa, and only with the right program — the wrong one does nothing and algae
develop resistance. DAF captures buoyant cells and particulate TEP but misses the dissolved
fraction. Depth-selective draw is void in well-mixed water. A *Cochlodinium* or *Noctiluca*
bloom and a diatom bloom are **not the same problem at the same chlorophyll reading** — and
treating them the same is money burned on the wrong lever. We found no one selecting the method
by the species present.

**Two things improve at once: cost *and* risk.** Method selection is not only about not wasting
money — it is about **not popping the algae**. Lysis is what releases intracellular organic
matter, including TEP precursors, into the plant's feed. **Low-power ultrasonic is non-lytic**
(it disrupts buoyancy, not the cell wall) and **depth-selective intake never touches the cell at
all**. Chemical oxidants rupture cells and are the highest-lysis option in the set. So a selector
that prefers non-lytic methods where they are adequate **lowers cost and lowers fouling risk at
the same time** — which is the whole point of the project.

**What BloomShield is.** A software decision layer — no hardware, no chemicals — that:
1. Takes the bloom signal your forecast already gives you, and **identifies what is blooming**;
2. **Selects which method for that species**, prices each candidate against your own cost
   structure, and returns a **Fouling-Cost Impact (FCI)** number in riyals with an error band;
3. Sequences the response — depth-selective draw → gentle coagulation + DAF → UF in-line →
   **species-selected low-power ultrasonic on the existing buoy line** → controlled throttle —
   with a hard **no-oxidant** guardrail, because lysing cells releases more of the foulant;
4. Produces an auditable **record** of what happened, what it cost, and what was recommended —
   the artefact finance and regulators ask for after an event.

**The buoy retrofit.** Saudi Arabia already operates **35 moored, powered, telemetered monitoring
buoys** across its coastline. Mounting a low-power ultrasonic transducer on that fleet is a
**retrofit, not new infrastructure** — the platform, power and communications are already paid
for, and the buoys already sit between the open bloom and the coast. This matters because a
**moored buoy is a fixed point**, so it is not the "flowing open-sea intake" that rules ultrasound
out of the plant itself. Ultrasonic is a **different mechanism from the acoustophoresis dead end**
(acoustic trapping in flowing water — still infeasible), and we only recommend it for taxa the
evidence supports, at low power, with program rotation. **Open-coast efficacy at fleet scale is
unproven — we call it a pilot, not a result.**

**Evidence status, all of it.** TEP as the primary RO foulant (peer-reviewed), TEP passing
pretreatment (full-scale plant data), DAF as the standard algal-water pretreatment (Ghallilah,
Ras Al Khaimah, built for red tides), UF in-line coagulation as a bloom-mode fix (Evides
Oosterschelde), the Sept 2026 and 2008–09 Gulf events (news + peer-reviewed) — all verified and
graded in `research/EVIDENCE_LEDGER.md`. **What is not proven: that our controller improves
outcomes.** That requires one plant's records and a pilot, and we say so.

**The ask.** One plant, one dataset: 12–24 months of production, dosing, CIP and turbidity
records. We will return a retrospective on what their last bloom actually cost, free, under NDA —
and only then discuss a paid pilot. Money asked for at this stage: prize/grant funding to cover
~$150–600 of compute and the team's travel, not a product sale.

**The honest ceiling.** A handful of Gulf plants at SAR 15–35k/plant/month is a single-digit-$M
ARR business — real, fundable, and small. We would rather be precise than impressive.

**Why this team can do it.** Everything is software on open satellite data plus the plant's own
exports: ingestion, an explainable cost model, a deterministic controller with tests, a dashboard
(a working frontend already exists), and a measurement protocol pre-registered before we see any
data. The physics that would have required a lab has been ruled out and documented rather than
quietly dropped.
