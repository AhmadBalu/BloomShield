# BloomShield v3 — Tier 2: Layered Bloom Mitigation Design
## Corrected per operator-grade review (DAF, not settler)

**Date:** Oct 9, 2026 · **Doc revision:** v3 — this document's own last-revised marker · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Supersedes:** the "Settle-Intact inclined-plate" front-runner

---

## 0. What changed and why (honest corrections)

| Earlier claim | Correction | Source |
|---|---|---|
| Inclined-plate settler is the front-runner | **DAF is the industry standard for algal water; use DAF** | Desal. Water Treat. 2022 ("DAF better than conventional gravity settling for algal-laden waters"); Ghallilah SWRO (RAK) designed for red tide with DAF (WaterWorld/Aquatech) |
| "Never kill a cell → no TEP ever" | **Overstated.** Bloom water already carries dissolved/colloidal TEP; coagulation captures only *part*. Principle survives as "**avoid ADDING lysis**," not "zero TEP." | TEP/AOM literature; ferrate studies |
| Kill-free is enough | Add the real design rule: **gentle coagulation, NO oxidant, low-shear flocculation, then DAF** | Ferrate/chlorine pre-oxidation = oxidant = lytic route we reject |
| Single physical device | **Layered two-stage system**: depth selection + (gentle coag + DAF), with UF as backup | Agreed with operator review |
| Menu omitted GMF; intake framed as depth-selection | **Industry-standard five**: subsurface intake (strong) → coag+DAF → coag+GMF → coag+UF → contain; oxidative lysis rejected | IOC/UNESCO–IDA Guide No. 78 Ch. 9 (E30–E35) |
| Forecast used only implicitly | **Forecast-aware controller**: consume {lead time, P, confidence}; decide ACT/WAIT via `p > p* = 1/(1+R)` | E25/E27; `CONTROLLER_SPEC.md` §3e |
| Retracted 0.4–0.8 mg Fe/L in the UF line | **Corrected**: in-line coagulation stabilises UF at 0.5–1.5 mg Fe/L (verified); 5–10 mg Fe/L for >80% biopolymer removal | E33 (E22 retracted — do not cite) |

---

## 1. The layered Tier 2 architecture

```
   FORECAST (input) ─┤ {lead time, P(bloom reaches intake), confidence} │  <- consumed, not ours
   (E25/E26/E27)     └───────────────────┬─────────────────────────────┘
                                        │
                    ┌───────────────────▼─────────────────────────┐
   TIER 1 BUOY ─────┤ profiles water column → which depth is clean │
   (sensing)        └───────────────────┬─────────────────────────┘
                                        │
                    ┌───────────────────▼─────────────────────────┐
   ① AVOID ──────────┤ SUBSURFACE / BEACH-WELL INTAKE (strong form) │
                    │  draw through sand/alluvium: algae ~gone,     │
                    │  biopolymers ~eliminated, opex -5..-30% (E29) │
   WEAK FORM: depth-select intake — VOID in mixed water; motile /  │
   diel-migrating species move through the column (E36)            │
                    └───────────────────┬─────────────────────────┘
                                        │ if bloom still unavoidable
                    ┌───────────────────▼─────────────────────────┐
   ② SEPARATE (gentle)┤ GENTLE COAGULATION + DAF                   │
                    │  low-shear, NO OXIDANT; cells float out INTACT│
                    │  NO chlorine / NO ferrate (avoid lysis)       │
                    │  seawater removal ONLY 40-50% (E31)           │
                    └───────────────────┬─────────────────────────┘
                                        │
                    ┌───────────────────▼─────────────────────────┐
   ③ SEPARATE (conv.)┤ COAGULATION + GRANULAR MEDIA FILTRATION     │
                    │  most common SWRO pretreatment today (E32)    │
                    └───────────────────┬─────────────────────────┘
                                        │ dissolved/colloidal residual
                    ┌───────────────────▼─────────────────────────┐
   ④ POLISH ─────────┤ UF/MF + IN-LINE COAGULATION (if plant has UF)│
                    │  >99% cells at 0.5-1.5 mg Fe/L (E33); shear  │
                    │  can RELEASE AOM; Noctiluca plugs fibres      │
                    └───────────────────┬─────────────────────────┘
                                        │ only if forced
                    ┌───────────────────▼─────────────────────────┐
   ⑤ CONTAIN ────────┤ THROTTLE / STOP · suspend chlorination ·     │
                    │  DBNPA · CIP after (pH 12 / ~2% citric) (E35)│
                    │  (paired with toxin barrier + monitoring)    │
                    └─────────────────────────────────────────────┘
```

The five are the industry's own ranking (IOC/UNESCO–IDA Guide No. 78, Ch. 9; see
`../research/RESPONSE_OPTIONS.md`, ledger E30–E37). BloomShield builds none of the unit
processes — it sequences them, and the **forecast-aware decision layer** decides when.

**The input layer, measured (added v4.10).** The load-bearing input is the **intake chlorophyll-a
probe + thermistor** — the one-pier daily package on which the champion onset model was measured
(572-day unseen holdout: **69.4% precision @ 55.8% recall, ROC-AUC 0.887, PR-AUC 0.557**; 6 of 8 major blooms at the never-miss tier
majors caught, first warning ~7–12 days; one sudden-onset major missed; `machine learning/`).
Satellite is **display/context** and **must be land-masked** before any box-mean or detector. The
**free-sensor sweep is closed** (wind, precipitation, Kd490, SPM, SMOS salinity all tested and
rejected). Sensors die **channel-by-channel and silently** (Newport's chlorophyll channel blank
since 2026-08-11 while its thermistor reports) → **redundancy + channel monitoring required.**

## 2. ① Avoid — subsurface intake (strong form) vs depth selection (weak form)
- **Strong form — subsurface / beach-well intake:** draw seawater *through* sand and alluvial material: it is intake **and** first pretreatment. Nearly all algae removed, >90% bacteria, biofouling biopolymers virtually eliminated, SWRO opex −5 to −30% (E29). **But:** it is a capital project with site-specific hydrogeology and possibly limiting capacity — not a lever a controller can throw at 03:00.
- **Weak form — depth-selective draw (below):** the buoy profiles the water column; the controller recommends/drives the **adjustable-depth intake** to draw the cleanest layer. It is the free operational lever, but it is *conditional*.
- Evidence: MODIS Arabian-Gulf work detected **vertical migration + horizontal movement** of blooms → supports anticipating operating strategies and intake locations (NASA/MODIS, user-cited — *the exact paper is not yet pinned; do not cite it in a deck until it is*).
- **NP: only works if the site stratifies.** In well-mixed shallow water the whole column is affected → **void in mixed water**, so it cannot be the only defence. The guide also notes that **motile and diel-migrating species move through the water column**, so even a fixed deep intake is not a guarantee (Ch. 6 §6.6, E36).

## 3. Stage 2 — Gentle coagulation + DAF (the main mitigation)
- Mechanism: coagulant flocculates cells; DAF bubbles float the floc to the surface and skim it off, **removing cells + part of the TEP**.
- Why DAF over settling: algal cells are **small and often buoyant** → floating them out beats settling. (Dissolved-air flotation is the industry standard for algal-laden water — E10; the guide calls it "a good choice for cell removal in areas likely to experience heavy algal blooms," E30.)
- **The number that matters (honest limit):** in seawater, practical DAF algal removal is only **40–50% — as low as 40%**, versus **90–99%** in freshwater; up to 99% only with optimised coagulation, and full-scale seawater DAF experience is explicitly **"very limited"** (E31). Seawater also needs ~30% more pressure or ~20% more recycle ("salting out").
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

## 4b. ③ Separate, conventionally — coagulation + granular media filtration (GMF)
- Mechanism: coagulation + flocculation + filtration through granular (dual-media) beds — the workhorse path.
- Evidence: this is **"the most commonly used source water pretreatment process for SWRO desalination plants today"** (E32, Ch. 9 §9.6.1). Algal removal **20–90%+** depending on species/size; TOC reduction **20–30%** single-stage dual media and **40–60%** with a deep two-stage system; first (coarse) stage removes **60–80%** of total solids, second stage **>99%**. UF beats dual media on algae: **99%+ vs 74%** (Gustalli et al. 2013, E32).
- **Why it belongs in the menu:** it is the dominant installed SWRO pretreatment on earth. The earlier menu omitted it; it is now stage ③.

## 4c. ⑤ Contain — throttle / stop the intake, then re-tune the train
- Mechanism: at severe load, reduce capacity or **shut down the RO** to avoid severe, somewhat irreversible fouling; **suspend chlorination–dechlorination**; consider a **non-oxidizing biocide** (e.g. **DBNPA**) to the RO; **CIP afterwards** — pH 12 alkaline for biofilm, ~2% citric acid for iron (E35, Ch. 9 §9.10.6–9.10.7). **Suspending chlorination is paired with the plant's toxin barrier and toxin monitoring — never a substitute for them (ledger #11 / G-n).**
- **Honest limit:** lowering flux/recovery gives only **minor** benefit — "a better result may be obtained by optimizing the pretreatment" (E35). Containment is the last resort, not a strategy; the FCI engine shows its production-loss cost explicitly.

## 4d. The decision that ties it together — forecast-aware ACT/WAIT
The controller does not simply climb the stages. On a forecast alert (`{lead time, P, confidence}`,
e.g. *"bloom expected in ~8 h, P = 62%"*) it enters **LEAD-TIME** and pre-positions, and each
action is gated by the expected-value rule:

```
ACT when   p  >  p* = 1 / (1 + R),     R = (C_hit - C_mit) / C_fa
worked default:  C_hit - C_mit = 250,000 SAR,  C_fa = 25,000 SAR  →  R = 10,  p* ≈ 9%
```

Cheap reversible actions (a low-dose pre-dose) fire at a *much* lower `p` than expensive,
hard-to-reverse ones (throttling the intake): thresholds are per action, set by that action's own
`C_fa` (`FCI_MODEL.md` §6b; `CONTROLLER_SPEC.md` §3e–§3g).

**Threshold validity.** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal error in both costs
cancels: the worked 'act at ~10%' holds **only while R ≥ 9** (at R = 2.5 the same rule says **WAIT**
on a 10% signal, p* = 28.6%). `R = 10`, `p* ≈ 9%` are **MODELLED** (SIMULATED) defaults, not
measured — the project has no plant data to calibrate them. The controller's advice is **advisory**
(human-in-the-loop) and does not control the fouling load.

---

## 5. Where BloomShield (CS) actually sits — the "brain"

We do **not** build DAF or UF units (needs wet-lab + plant). We build the **controller** that orchestrates known unit processes:

| Decision | Input | Output |
|---|---|---|
| Which intake depth | Buoy water-column profile + bloom forecast | Depth-selector setpoint |
| When to pre-dose coagulant | Live/sensor chlorophyll + buoy alert | Dosage & timing |
| When to switch pretreatment mode | Bloom severity classification | DAF vs GMF vs UF-inline mode + setpoints |
| **Whether to act at all, and when** | forecast `{lead time, P, confidence}` + `C_hit/C_mit/C_fa` | **ACT/WAIT** per action (`p* = 1/(1+R)`); LEAD-TIME preparation checklist |

- **IP-clean:** orchestrating published unit processes + a novel decision metric → patent-free software.
- **Validatable in simulation** (no wet-lab): replay historical bloom + plant data through the control logic.

## 6. Honest residual risks
1. **Stratification dependency** (Stage 1 dead in mixed water).
2. **TEP already dissolved** isn't removed by cell removal — may need the UF/coag path.
3. **DAF shear** = mild lysis possible; not perfectly zero-lyse.
4. **Gulf-specific data** still unproven (TEP dominance, bloom-fouling correlation) — the M1 plant-data gate.
5. Hardware depth-selector may not exist at some plants (spec only, not build).
6. **Forecast feed absent / stale / ungraded** → the alert layer degrades to plant observations and says so; the decision layer still runs on surrogate-supported `p`, with no forecast-accuracy claim.
7. **GMF is missing from some plants' trains** → the controller must filter modes by plant configuration (guardrail G-b) and must not recommend kit the plant lacks.

## 7. File lineage
- v4 (Oct 11, 2026): the layered design is now the **industry-standard five** (subsurface intake ·
  coag+DAF · coag+GMF · coag+UF · contain), with a **forecast-aware expected-value decision layer**
  on top — aligned to `../research/RESPONSE_OPTIONS.md` and `CONTROLLER_SPEC.md` §3d–§3g.
- Supersedes the "Settle-Intact inclined-plate" front-runner (this session).
- Companion: `../problem/PROBLEM_STATEMENT.md`, `../lit/LITERATURE_REVIEW.md`, `../feasibility/FEASIBILITY.md`.
