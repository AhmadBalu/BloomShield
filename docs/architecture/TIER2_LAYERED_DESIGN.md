# BloomShield v3 — Tier 2: Layered Bloom Mitigation Design
## Corrected per operator-grade review (DAF, not settler)

**Date:** Oct 9, 2026 · **Status:** v3 · **Supersedes:** the "Settle-Intact inclined-plate" front-runner

---

## 0. What changed and why (honest corrections)

| Earlier claim | Correction | Source |
|---|---|---|
| Inclined-plate settler is the front-runner | **DAF is the industry standard for algal water; use DAF** | Desal. Water Treat. 2022 ("DAF better than conventional gravity settling for algal-laden waters"); Ghallilah SWRO (RAK) designed for red tide with DAF (WaterWorld/Aquatech) |
| "Never kill a cell → no TEP ever" | **Overstated.** Bloom water already carries dissolved/colloidal TEP; coagulation captures only *part*. Principle survives as "**avoid ADDING lysis**," not "zero TEP." | TEP/AOM literature; ferrate studies |
| Kill-free is enough | Add the real design rule: **gentle coagulation, NO oxidant, low-shear flocculation, then DAF** | Ferrate/chlorine pre-oxidation = oxidant = lytic route we reject |
| Single physical device | **Layered two-stage system**: depth selection + (gentle coag + DAF), with UF as backup | Agreed with operator review |

---

## 1. The layered Tier 2 architecture

```
                    ┌─────────────────────────────────────────────┐
   TIER 1 BUOY ─────┤ profiles water column → which depth is clean │
   (sensing)        └───────────────────┬─────────────────────────┘
                                        │ depth recommendation
                    ┌───────────────────▼─────────────────────────┐
   STAGE 1 ─────────┤  DEPTH SELECTION (adjustable intake)         │
                    │  • draw the clean layer; bloom stays out     │
NP: needs site stratify│ • only works if the water column stratifies  │
                    └───────────────────┬─────────────────────────┘
                                        │ if bloom still unavoidable
                    ┌───────────────────▼─────────────────────────┐
   STAGE 2 ─────────┤  GENTLE COAGULATION + DAF                    │
                    │  • coagulant (no oxidant) → low-shear floc   │
                    │  • DAF floats cells + part of TEP out        │
                    │  • NO chlorine / NO ferrate (avoid lysis)    │
                    └───────────────────┬─────────────────────────┘
                                        │
                    ┌───────────────────▼─────────────────────────┐
   BACKUP ──────────┤  UF + IN-LINE COAGULATION (if plant has UF)  │
                    │  • strongest per reviews; lowest chemicals   │
                    │  • our system tells plant WHEN to switch mode│
                    └─────────────────────────────────────────────┘
```

## 2. Stage 1 — Depth selection (avoidance)
- Mechanism: the buoy profiles the water column (chlorophyll/turbidity/temp vs depth); the controller recommends/drives the **adjustable-depth intake** to draw the cleanest layer.
- Evidence: MODIS Arabian-Gulf work detected **vertical migration + horizontal movement** of blooms → supports anticipating operating strategies and intake locations (NASA/MODIS, user-cited — *the exact paper is not yet pinned; do not cite it in a deck until it is*).
- **NP: only works if the site stratifies.** In well-mixed shallow water the whole column is affected → cannot be the only defence (documented caveat).

## 3. Stage 2 — Gentle coagulation + DAF (the main mitigation)
- Mechanism: coagulant flocculates cells; DAF bubbles float the floc to the surface and skim it off, **removing cells + part of the TEP**.
- Why DAF over settling: algal cells are **small and often buoyant** → floating them out beats settling. (Dissolved-air flotation is the industry standard for algal-laden water — E10.)
- **The lysis-avoidance rule (our principle, corrected):**
  - ✅ gentle coagulation (Fe/Al), **low-shear** flocculation
  - ❌ **no chlorine pre-oxidation, no ferrate** — these ARE oxidants that lyse cells (they achieve 100% removal by killing — the route we reject)
  - ⚠️ DAF bubbles/mixing cause *some* shear damage — mitigate with low-shear design, but accept it's not perfectly non-lytic
- Honest scope: removes **cells + part of the TEP**. The TEP *already dissolved* in bloom water is a separate problem (see UF backup).

## 4. Backup — UF + in-line coagulation
- Evidence (Evides Oosterschelde demo, Desal. Water Treat.): during blooms **TEP was the major UF foulant**; **in-line coagulation at the UF feed-pump suction** restored stable operation at **low chemical consumption** vs intermediate floc/sed stages (E11; the 1–4 mg Fe/L buffer-tank figure, not the retracted E22 dose).
- Most plants already have UF/MF → our product **tells them when to switch dosing/mode**, no hardware replacement.
- A major review concluded UF + in-line coagulation is often better — stable operation, lower chemical use (E11).

---

## 5. Where BloomShield (CS) actually sits — the "brain"

We do **not** build DAF or UF units (needs wet-lab + plant). We build the **controller** that orchestrates known unit processes:

| Decision | Input | Output |
|---|---|---|
| Which intake depth | Buoy water-column profile + bloom forecast | Depth-selector setpoint |
| When to pre-dose coagulant | Live/sensor chlorophyll + buoy alert | Dosage & timing |
| When to switch pretreatment mode | Bloom severity classification | DAF vs UF-inline mode + setpoints |

- **IP-clean:** orchestrating published unit processes + a novel decision metric → patent-free software.
- **Validatable in simulation** (no wet-lab): replay historical bloom + plant data through the control logic.

## 6. Honest residual risks
1. **Stratification dependency** (Stage 1 dead in mixed water).
2. **TEP already dissolved** isn't removed by cell removal — may need the UF/coag path.
3. **DAF shear** = mild lysis possible; not perfectly zero-lyse.
4. **Gulf-specific data** still unproven (TEP dominance, bloom-fouling correlation) — the M1 plant-data gate.
5. Hardware depth-selector may not exist at some plants (spec only, not build).

## 7. File lineage
- Supersedes the "Settle-Intact inclined-plate" front-runner (this session).
- Companion: `../problem/PROBLEM_STATEMENT.md`, `../lit/LITERATURE_REVIEW.md`, `../feasibility/FEASIBILITY.md`.
