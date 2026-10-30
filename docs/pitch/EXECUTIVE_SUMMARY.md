# BloomShield v4 — Executive Summary
## One page. Everything else in this directory is the evidence behind it.

**For:** a desalination plant manager, an operator's innovation team, or a MiyahThon judge.
**Date:** Oct 10, 2026 · **Doc-set revision:** v4.10 (Oct 13, 2026) — pricing ladder cut ~40% (founder decision, 2026-10-13) · **Team:** 4 CS students, Effat University, Jeddah.

---

**The problem.** When a bloom arrives, the plant's answer is improvised. In August 2021, on
Saudi Arabia's own Red Sea coast, a bloom hit the **Shuqaiq** intake and the **entire Shuqaiq RO
production system was suspended** — **~28% of total daily production lost**, and water pumped to
the Asir and Jazan regions cut **30%**. The recorded cause was **pretreatment clogging and
unacceptable feedwater quality (high SDI)** — not destroyed membranes. **The loss was uptime,
chemicals and pretreatment overload, not dead membranes.** *(The 2008–09 Arabian Gulf bloom, which
closed desalination plants for weeks to months, was attributed the same way.)*

**Why the current tools don't fix it — CORRECTED (v4.1).** We previously implied that bloom
prediction was the missing piece. **It is not, and we were wrong to suggest it.** Saudi Arabia
runs **35 smart monitoring buoys** across ~3,500 km of Red Sea and Arabian Gulf coastline —
these belong to the **National Center for Environmental Compliance (NCEC)** and are
**environmental monitoring, not plant-intake operations**; whether that feed reaches SWCC/SWA
intake teams is not established. Separately, **SWCC, ACWA Power and TAQA run their own AI
intake-quality models that predict blooms and high-turbidity events 24–72 hours ahead** — *that*
is the plant-facing event forecast we consume; our own prediction is the measured seasonal risk.  Treatment hardware is not missing either: DAF was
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

**Two things improve at once: cost *and* the load you hand to the plant.** Method selection is not
only about not wasting money — it is about **not popping the algae**. Lysis is what releases
intracellular organic matter, including TEP precursors, into the plant's feed. **Depth-selective
intake never touches the cell at all**, and gentle coagulation + DAF is low-shear. Chemical
oxidants rupture cells and are the highest-lysis option in the set. So where a non-lytic method is
adequate the selector **avoids making the load worse** — a design rule (don't add to the problem),
**not a claim that we control, reduce or optimise the fouling load.** The product's measured claim
is response timing and avoided production loss, nothing more.

**What BloomShield is.** A **predict-then-decide system** — a bloom-risk prediction layer plus the
pretreatment decision layer on top. No chemicals and nothing added to the treatment path. It
**predicts this site's risk from its own measured record**, and also consumes the event forecast
your plant already gets
(24–72 h ahead in the Gulf) and turns it into a decision:

1. **A forecast alert with lead time and probability** — e.g. *"bloom expected to reach the intake
   in ~8 hours, P = 62%"* — giving the plant a working window to top up coagulant and chemical
   stocks, prepare storage, staff the shift and pre-position DAF/UF. Latency, not membrane
   destruction, is the dominant verified bloom cost.
2. **A risk-and-cost decision layer** that decides when to pre-dose or throttle versus wait, by
   weighing the false-alarm cost against the shutdown cost: **act when p exceeds
   p* = C_fa / (C_fa + (C_hit − C_mit))** — equivalently **p* = 1/(1+R)** with
   **R = (C_hit − C_mit)/C_fa**. With the default benefit of avoiding the hit at 250,000 SAR and a
   false-alarm cost of 25,000 SAR, R = 10 and **p* ≈ 9%** (*SIMULATED — valid only while R ≥ 9*).
   Because the payoff is **asymmetric, a bloom probability as low as ~10% already justifies
   pre-dosing** — a call a raw forecast never makes. **Condition on that headline:** because R is a **ratio**, an equal error
   in both costs cancels — what matters is whether the ratio holds. The "act at ~10%" figure holds
   **only while R ≥ 9**; at R = 2.5 the same rule says **wait** on a 10% signal (p* = 28.6%). R is
   calibrated from the plant's own records, never assumed.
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
   afterwards. *Suspending intake chlorination never waives the plant's toxin barrier or
   toxin-monitoring obligation — it is paired with them, not a substitute (ledger #11 / G-n).*

**Oxidative lysis (chlorination, copper, ferrate) is the rejected counterfactual** — the guide
states that broken cells release AOM and that **the AOM matters more than the intact cells**. The
levers the controller chooses among are conventional, documented plant stages (E29–E35), which is
why this is software rather than a hardware sale.

**The measured evidence — what we actually built and tested.** On California's own free public
data we trained and validated a bloom-onset model (HistGradientBoosting on one pier's daily
chlorophyll + temperature). On a **572-day unseen holdout** it ran at **73.9% precision /
61.5% recall** (ROC-AUC 0.899), caught **10 of 10 majors (peak ≥35 µg/L)**, gave a median **10-day** first
warning, and its act-now tier was right **73% of the time (8/11 episodes)**; one sudden-onset major
was missed and the measured ceiling on this data is 73.9% at ≥61.5% recall (no threshold does better). We then transplanted the same method
into a **satellite-only replication over Gulf water** and got an honest **no-skill result** — after
masking the 31% of the box that was land pixels, the holdout AUC was **0.545**, *below* the
**0.614 persistence baseline**, so **no satellite product is load-bearing: the intake fluorometer is
the sensor that matters.** The full ledger of measured numbers — and the nulls (wind, precipitation,
clarity/turbidity, extra channels, offshore-transport features — all rejected) — lives in
`machine learning/`.

**Evidence status, all of it.** TEP as the primary RO foulant (peer-reviewed), TEP passing
pretreatment (full-scale plant data), DAF as the standard algal-water pretreatment (Ghallilah,
Ras Al Khaimah, built for red tides), UF in-line coagulation as a bloom-mode fix (Evides
Oosterschelde), the Shuqaiq 2021 and 2008–09 Gulf events (peer-reviewed) — all verified and
graded in `research/EVIDENCE_LEDGER.md`. **What is not proven: that our controller improves
outcomes.** That requires one plant's records and a pilot, and we say so.

**The ask.** One plant, one dataset: 12–24 months of production, dosing, CIP and turbidity
records. We will return a retrospective on what their last bloom actually cost, free, under NDA —
and only then discuss a paid pilot. Money asked for at this stage: prize/grant funding to cover
~$150–600 of compute and the team's travel, not a product sale.

**The honest ceiling.** The current ladder *(ESTIMATED)* is a **free retrospective audit → a
Monitor subscription → a success fee per validated catch → a fleet licence**, anchored on the
plant's own **coagulant spend (1–2% of its chemical budget)**; an unprepared event is modelled at
**~897k SAR**. A handful of Gulf plants is a ≈ $0.5–1.0M ARR business — real, fundable, and small;
we present the smaller ceiling proudly, not apologetically. We would rather be precise than
impressive.

**Why this team can do it.** Everything is software on open satellite data plus the plant's own
exports: ingestion, an explainable cost model, a deterministic controller with tests, a dashboard
now **live and public at bloom-shield.com** (a landing page plus the operational `/Live` plant
panel with Overview / Map / Bloom history / Plant view), and a measurement protocol pre-registered
before we see any data. The physics that would have required a lab has been ruled out and documented rather than
quietly dropped.
