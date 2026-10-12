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
is blooming**. Those are not interchangeable responses. DAF captures buoyant cells and
particulate TEP but misses the dissolved fraction. Depth-selective draw is void in well-mixed
water. A *Cochlodinium* or *Noctiluca*
bloom and a diatom bloom are **not the same problem at the same chlorophyll reading** — and
treating them the same is money burned on the wrong lever. We found no one selecting the method
by the species present.

**Two things improve at once: cost *and* risk.** Method selection is not only about not wasting
money — it is about **not popping the algae**. Lysis is what releases intracellular organic
matter, including TEP precursors, into the plant's feed. **Depth-selective intake never touches
the cell at all**, and gentle coagulation + DAF is low-shear. Chemical oxidants rupture cells
and are the highest-lysis option in the set. So a selector that prefers non-lytic methods where
they are adequate **lowers cost and lowers fouling risk at the same time** — which is the whole
point of the project.

**What BloomShield is.** A **forecast-aware adaptive pretreatment controller** — software only, no
hardware, no chemicals. It does **not** forecast; it consumes the forecast your plant already gets
(24–72 h ahead in the Gulf) and turns it into a decision:

1. **A forecast alert with lead time and probability** — e.g. *"bloom expected to reach the intake
   in ~8 hours, P = 62%"* — giving the plant a working window to top up coagulant and chemical
   stocks, prepare storage, staff the shift and pre-position DAF/UF. Latency, not membrane
   destruction, is the dominant verified bloom cost.
2. **A risk-and-cost decision layer** that decides when to pre-dose or throttle versus wait, by
   weighing the false-alarm cost against the shutdown cost: **act when p exceeds
   p* = C_fa / (C_fa + (C_hit − C_mit))** — equivalently **p* = 1/(1+R)** with
   **R = (C_hit − C_mit)/C_fa**. With the default benefit of avoiding the hit at 250,000 SAR and a
   false-alarm cost of 25,000 SAR, R = 10 and **p* ≈ 9%** (*SIMULATED*). Because the payoff is
   **asymmetric, a bloom probability as low as ~10% already justifies pre-dosing** — a call a raw
   forecast never makes.
3. **Species-aware method selection across the industry-standard five**, priced against your own
   cost structure into a **Fouling-Cost Impact (FCI)** number in riyals with an error band.
4. An auditable **record** of what happened, what it cost, and what was recommended — the
   artefact finance and regulators ask for after an event.

**The five responses are the industry's own, not ours** (IOC/UNESCO–IDA Guide No. 78, Ch. 9;
cited page-by-page in `research/RESPONSE_OPTIONS.md`), and they are the plant's own treatment
train — we propose no physical device:

1. **Subsurface / beach-well intake** — *avoid* the load at the intake (the strongest lever; a
   capital project, not an overnight fix);
2. **Coagulation + DAF** — *separate gently* (seawater practical removal only 40–50%);
3. **Coagulation + granular media filtration** — *separate conventionally*; the most commonly
   used SWRO pretreatment today;
4. **Coagulation + UF/MF** — *polish* the residual;
5. **Containment** — throttle/stop, suspend chlorination, non-oxidizing biocide (DBNPA), CIP
   afterwards.

**Oxidative lysis (chlorination, copper, ferrate) is the rejected counterfactual** — the guide
states that broken cells release AOM and that **the AOM matters more than the intact cells**. The
plant already owns every lever the controller chooses among, which is why this is software rather
than a hardware sale.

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
