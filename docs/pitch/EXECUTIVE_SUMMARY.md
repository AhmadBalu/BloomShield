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

**Why the current tools don't fix it.** Bloom forecasts are free and already exist (CMEMS and
national services). What does not exist is the layer that answers the operator's actual question
during those days: *what is this going to cost me, what do I do first, and did it work?* Meanwhile
the plant's own pretreatment is measurably bad at the fouling driver: at the Adom plant
(Ashkelon, 300,000 m³/d) conventional pretreatment removed ~90% of chlorophyll and SDI — and only
**~30% of TEP**, the polysaccharide that actually fouls RO membranes.

**What BloomShield is.** A software layer — no hardware, no chemicals — that:
1. Turns a bloom signal into a **Fouling-Cost Impact (FCI)** number in riyals, with an error band;
2. Recommends and sequences the response — depth-selective draw → gentle coagulation + DAF →
   UF with in-line coagulation — with a hard **no-oxidant** guardrail, because lysing cells
   releases more of the foulant;
3. Produces an auditable **record** of what happened, what it cost, and what was recommended —
   the artefact finance and regulators ask for after an event.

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
