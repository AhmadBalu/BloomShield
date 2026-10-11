# BloomShield v3 — Mitigation Redesign (v3.1)
## "Don't kill the bloom. Divert, capture, polish."

**Date:** Oct 9, 2026 · **Status:** v3.1 redesign · **Supersedes the framing in:** TIER2_LAYERED_DESIGN.md

---

## 1. The reframe (what changed and why)

| Old objective | New objective |
|---|---|
| Remove/kill the algae | **Minimise the TEP that reaches the RO membrane** |

Because the research is now clear on two things:
1. **TEP — not the cells — is the primary RO foulant** (Meng 2020; Bar-Zeev & Passow).
2. **Killing cells RELEASES more TEP.** So the standard "kill the bloom" instinct is
   self-defeating — it protects the intake and poisons the membrane.

Therefore the mitigation is not a killer. It is a **three-stage train under a control
loop that never adds lysis.**

> **One line:** divert the bloom, capture the cells *intact*, polish out the dissolved
> fraction — and never dose an oxidant.

---

## 2. The train

```
0. CONTROL  ── the brain (the ONLY thing we build)
   sense: fluorescence-EEM + UV254 + turbidity + chlorophyll   (TEP SURROGATES)
   decide: dose / depth / mode from live surrogate + forecast
   act: intake-depth valve · coagulant pump · DAF recycle · UF mode
   report: surrogate TEP in→out + fouling-$ avoided

1. INTERCEPT ── depth-selective intake  (AVOID)
   draw the cleanest layer; the bloom stays out of the plant.
   NP: needs site stratification (does not work in well-mixed water).

2. CAPTURE  ── gentle coagulation + DAF  (CELLS + PARTICULATE TEP)
   low-dose Fe/Al at optimal pH, LOW SHEAR, NO OXIDANT.
   cells float out INTACT; particulate TEP captured.
   (DAF > gravity settling for algal-laden water.)

3. POLISH   ── dissolved/colloidal fraction  (THE GAP)
   UF with IN-LINE coagulation at the feed-pump suction (0.4–0.8 mg Fe/L, Evides)
     → captures p-TEP fully, c-TEP partly.
   optional adsorptive polish (anion-exchange / MIEX-type) for precursors
     → research frontier; flag as unproven.
```

---

## 3. Honest novelty (what is ours vs the world's)

| Element | Status |
|---|---|
| Coagulation, DAF, UF unit ops | **Proven kit — not ours.** We orchestrate them. |
| Real-time optical TEP *surrogate* sensor | **Not novel** — fluorescence-EEM + IoT sensors exist (e.g. SpectroMarine; Saudi pilot at Jubail). We USE them. |
| Direct online TEP measurement | **Does not reliably exist** (salinity corrupts staining; online methods still need field validation). We do NOT claim it. |
| **Control logic + lysis-avoidance objective + surrogate→action mapping** | **Novel-ish, IP-clean.** This is our actual contribution. |

**Rule we hold:** we never claim a TEP sensor, and never claim "zero TEP."

---

## 4. What we actually build & demo

| Build | Scope | Which team can do it |
|---|---|---|
| **Control cabinet** | software + surrogate sensor + dosing pump + valve relay + dashboard | **CS — fully** |
| **Bench mini-rig** | fluorescence in/out + coag jar + mini-DAF + UF cell → show surrogate TEP dropping **with no oxidant** | **CS + cheap hardware** |
| Plant train (depth tap, DAF, UF) | spec only | needs the plant |

The mini-rig is the **physical artifact** a water hackathon judge can watch act:
bloom-green in → gentler coag → cells float intact → clear out, sensor-logged.

---

## 5. Why this beats the earlier "settle-intact" version
- It targets the **actual foulant (TEP)**, not a proxy (cells).
- It **owns the gap** no incumbent does: dissolved/colloidal TEP, and the *control* of it.
- It stays **plant-scale-correct** (divert/polish a stream; don't fight m³/s).
- It is **IP-clean and CS-buildable** (control + system integration, not chemistry).
- It keeps the one true safety rule: **no oxidant → no added lysis.**

---

## 6. Risks (stated plainly)
| Risk | Severity | Mitigation |
|---|---|---|
| TEP not directly measurable → we rely on surrogates | High | validate surrogate↔fouling correlation on one plant's data |
| Dissolved-TEP polish (step 3) is the weakest link | Medium | UF+in-line-coag is proven; adsorption flagged unproven |
| Depth selection needs stratification | Medium | fall back to capture+polish in mixed water |
| Whole thing still needs one plant's data (M1 gate) | High | the intro / data request |

---

## 7. Lineage
- Supersedes the "depth-select + gentle coag/DAF" framing in `TIER2_LAYERED_DESIGN.md`
  by adding the **POLISH** stage and the **surrogate-control** core.
- Companion: `../lit/LITERATURE_REVIEW.md`, `../problem/PROBLEM_STATEMENT.md`.
