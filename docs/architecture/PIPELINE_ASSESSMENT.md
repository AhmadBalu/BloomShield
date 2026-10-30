# Architecture assessment — "satellite + in-situ sensors → hydrodynamic model → plant action"

**Proposed pipeline (founder, 2026-10-17):**
1. **Sensing:** satellite + fluorometers + turbidity + eDNA
2. **Hydrodynamic ocean model:** currents, wind, tide, bathymetry
3. **Desalination plant:** in-situ risk & action plan

**Verdict:** the architecture is **correct** — it is essentially the operational HAB stack that NOAA
and Copernicus already run (observe → model transport → serve a user). Inventing it independently is
a good sign. But the three layers are **not equally mature for us**, and one of them should be
**consumed rather than built**.

---

## Layer 1 — Sensing: split it, because its two halves are opposites

**1a. Satellite — context and patch-tracking, never detection.**
Measured at Tampa Bay: **AUC 0.651** for same-day detection (PR-AUC 0.197 against a 10.4% base rate),
decaying to 0.584 at a 7-day lag, with only **21% of box pixels valid** on an average day. Tampa Bay
is Case-2 (turbid, CDOM-rich) water, the worst case for ocean colour.
→ **Correct role:** produce the **initial patch mask** for a Lagrangian drift (this is exactly how
NOAA's Lake Erie HAB Tracker works). Not a detection product at plant scale.

**1b. In-situ — the strong half, and the cheapest ask we have.**
- **Turbidity and SDI are conventional at SWRO intakes — but we have NOT confirmed that any given
  plant records them at the intake.** Treat this as a hypothesis to test in the free SCADA audit, not
  as a fact to assert. **Where** a plant's records do include them, our data ask needs **no new
  hardware** — only access to logs it keeps. That conditional is the wedge.
- Caveat: turbidity also responds to sediment resuspension and storms, so it is not algae-specific.
  But it *is* the fouling-relevant signal — which is what the plant is actually buying protection
  from.
- **Fluorometers** add a continuous chlorophyll record → this is what fixes the **cadence wall**
  (Tampa's label comes from weekly grab samples, which cannot resolve synoptic forcing at all; that
  is why wind is invisible there).

**1c. eDNA — a confirmation channel, not an operational signal.**
Sensitive and early, but laboratory-based with a real turnaround, and it estimates *presence*; only
PMA-treated intracellular DNA estimates **viable** cells
(https://www.sciencedirect.com/science/article/pii/S1568988324001586). Grounded cost anchor: a
30-sample biodiversity metabarcoding package is **$7,500 ≈ $250/sample** (CALeDNA,
https://ucedna.com/nps-costs-biodiversity). Useful for *confirming* and for research; wrong for a
7-day warning loop.

**1d. The upgrade path: IFCB.** Species-level labels at high frequency — the one instrument that
fixes cadence *and* label type together. Capital instrument, price on application (McLane Labs,
https://mclanelabs.com/imaging-flowcytobot/); NOAA has it in operational transition. Best positioned
as a **partner/university asset**, not a purchase.

## Layer 2 — Hydrodynamic model: don't build it, consume it

This is the one layer I would change.

- **Pragmatic path (recommended):** **CMEMS currents** (`cmems_mod_glo_phy_*`, 0.083° ≈ 9 km, daily,
  assimilated) + CMEMS wind → drive **OpenDrift** or **Parcels** with a diffusion term. Free, already
  credentialled, runs on a laptop, and it is precisely the NOAA Lake Erie pattern: satellite patch in,
  1–5 day drift cone out.
- **What building would require:** a ROMS-class regional model with HPC, expertise and *validation
  data* (drifters/ADCP). Feasible — a **published, skill-assessed ROMS hindcast already exists for the
  Arabian Gulf and the Sea of Oman** (JGR Oceans 2015,
  https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2015JC011038) — but it is a research
  programme, not a December deliverable.
- **Commodity inputs:** bathymetry (GEBCO, free), tides (TPXO/FES).
- **Scale caveat, stated plainly:** the Gulf is shallow and tide-dominated, and a 9 km global grid
  cannot resolve harbour-scale (~1 km) transport. The drift cone is **regional-scale, not
  intake-scale**. Any slide that shows it arriving at a particular intake overstates it.

## Layer 3 — Plant: in-situ risk & action plan

This is our product and our strongest layer: the cost-loss rule (p\* ≈ 9%), the state machine, and the
industry-standard five response options. **It is buildable now**, and it is the only layer we own
end-to-end. It needs the plant's record — which is Layer 1b's ask.

---

## Three corrections to the design as drawn

**1. Do not fuse the layers into one model.** I measured fusion, twice: adding satellite, physics,
nutrients and wind to the in-situ baseline gave ΔAUC **+0.001, −0.018, −0.049, −0.009** — everything at
or below zero. The correct design is **staged use**: sensing → *detection/tracking*, model →
*transport*, plant → *decision*. Each layer used for what it is good at, not blended.

**2. This is two products, not one — keep them separate.**

| | layers used | status |
|---|---|---|
| **Product A — onset risk** | 1b (in-situ) + 3 | **validated**: AUC 0.941 v 0.824 persistence at Tampa Bay |
| **Product B — movement** | 1a (satellite patch) + 2 + 3 | **unvalidated**; honest only as a nowcast cone for a *visible* bloom |

A does **not** need Layer 2 at all. Keeping them apart is what prevents promising B while only A is
proven — the exact failure mode this project has documented and retracted before.

**3. Every layer needs its own ground truth, or it is a diagram rather than a system.**
- Action layer → the **intake record** (turbidity, SDI, CIP, dosing)
- Sensing layer → **cell counts** (FWC/REPHY-style)
- Transport layer → **drifters / ADCP** — the one dataset we do not have and cannot fake

---

## Cost and effort tiers (grounded where a source exists)

| component | tier |
|---|---|
| turbidity / SDI at the intake | **expected at most SWRO intakes, unconfirmed per site** — where present, the ask is data, not hardware |
| fluorometer | commodity commercial sensor (In-Situ Aqua TROLL class) |
| eDNA | **≈ $250/sample** metabarcoding package (CALeDNA 30-sample tier) |
| IFCB | capital instrument, **price on application** (McLane Labs) |
| CMEMS + OpenDrift | **free**, runs on a laptop |
| regional ROMS model | HPC + specialist FTE (research programme) |

## Recommended build order

1. **Layer 1b + Layer 3 = Product A.** Already validated; this is the pitch.
2. **Layer 2 via CMEMS + OpenDrift = Product B prototype**, demonstrated on one *real* tracked bloom
   (e.g. the 2018 Florida red tide, or a Gulf event), so the movement claim becomes a demonstration
   instead of a diagram.
3. **IFCB / eDNA = the phase-two ask**, named concretely in the data request.

**For the deck:** this pipeline is a credible architecture and a judge will recognise it — label every
box honestly as **validated / consumed / proposed**, and say out loud that Layer 2 is consumed rather
than built. That is the difference between a diagram and an engineering plan.
