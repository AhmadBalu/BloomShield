# BloomShield v4 — Literature Review
## Re-verified evidence base (Oct 10, 2026) — with the two corrections v3 needed

**Rule:** no invented citations; weak evidence is labelled weak; anything unverified is marked
UNVERIFIED and must not be quoted in a deck. Every row here also appears, graded, in
`../research/EVIDENCE_LEDGER.md`.

---

## 1. TEP is a primary RO biofoulant (the founding claim) — re-verified

| Source | Claim | Strength |
|---|---|---|
| **Meng et al. 2020**, *The role of transparent exopolymer particles (TEP) in membrane fouling: a critical review*, **Water Research 181:115930** (DOI 10.1016/j.watres.2020.115930) | TEP — gel-like particulate acidic polysaccharides formed by crosslinking — is primarily responsible for membrane (bio)fouling; described as "an ignored determinant" not yet addressed seriously in design/operation | **A — verified this round** |
| **Berman/Adom full-scale study**, *Transparent exopolymer particles: potential agents for organic fouling and biofilm formation in desalination and water treatment plants* (Adom plant, Ashkelon, 300,000 m³/d) | Pretreatment lowered chlorophyll and SDI by **~90%** relative to intake but TEP by only **~30%**; TEP deposited on clean surfaces within hours and preceded bacterial colonisation | **A — verified this round; the strongest single number we have** |
| Meng et al. 2016/2013 TEP precursor studies (*Water Research* / PMC4726276; PubMed 23703325) | TEP precursors (<0.4 µm) can pass conventional/low-pressure pretreatment and re-assemble under shear at the RO surface | **A** |
| *Biofouling in capillary and spiral wound membranes facilitated by marine algal bloom*, Sci. Total Environ. (2017) | Algal organic matter accelerates conditioning-film → attachment → biofilm; granular media breakthrough is likely (pores ~150 µm) | **A** |

**Gap (still open, but narrowed):** the Gulf/Red-Sea TEP evidence is real but thin. See §3.

---

## 2. What a bloom actually costs an operator — re-verified, and corrected

| Source | Claim | Strength |
|---|---|---|
| **CNN (Sep 4, 2026)**, BBC, *Algae bloom that crippled Israel's desalination plants* | Microalgae bloom ~100 km × 7 km, origin Nile Delta; **5 of 6** Israeli coastal SWRO plants shut down; the six supply >60% of national drinking water | **B — verified** |
| **Calcalist (Oct 2026)**, *Israel spent $15 million on desalination membranes that may not be needed* | State bought ~NIS 45M ($15M) of membranes as insurance; **"so far, no such deterioration has been observed"**; weeks later Ashkelon/Ashdod down or reduced (Ashdod 66%, Sorek B 60%, Palmachim 85%) | **B — verified. THIS CORRECTS v3's framing** |
| **IsraelFM/TPS (Sep 6, 2026)** | Government approved tens of thousands of replacement membranes at ~$400/unit to restart Ashdod | **B — verified** |
| Calcalist (Sep 2026) | Emergency response was **aerial dispersal of copper-containing material** off Ashkelon (algicidal); results never published | **B — verified** |
| **Richlen et al. 2010**, *The catastrophic 2008–2009 red tide in the Arabian Gulf region…*, **Harmful Algae** | *Cochlodinium polykrikoides*, Aug 2008 – Mar 2009, first documented in the Arabian Gulf; >650 t fish deaths; plants shut for weeks–months; authors call for monitoring **and technology to prevent desalination plant closures** | **A/B — verified** |
| Industry analysis (Genesis Water Technologies) | SWRO OPEX: membrane replacement **5–10%**, chemicals **5–15%** | **C — industry estimate, re-verify before quoting** |
| WaterWorld (algal attacks) | One plant reported 100% RO membrane replacement after severe biofouling | **C — industry press; keep, but not as the headline** |

**Net correction:** the verified loss is **lost production + turbidity/pretreatment overload +
chemical spend**. Membrane destruction is a documented historical risk (2008–09, WaterWorld)
but was explicitly **not observed** in the best-documented modern event. v4's headline follows
the evidence, not the drama.

---

## 3. Gulf / Red Sea specificity — the gap from v3 is now partially closed

| Source | Claim | Strength |
|---|---|---|
| **Li et al. 2016**, *Evaluation of potential particulate/colloidal TEP foulants on a pilot scale SWRO desalination study*, **Desalination 383** (KAUST; DOI 10.1016/j.desal.2016.01.017) | Red Sea SWRO pilot: TEP in RO feed proportional to flux decline and TEP deposition; notes 2008 Gulf shutdowns (months) attributed to pretreatment clogging / TEP; residual iron and phosphorus antiscalant may worsen biofouling | **A — verified; closes most of the v3 gap** |
| Subsurface intake study, Red Sea/Jeddah (PubMed 26497939) | Well/subsurface intakes removed nearly all algae, up to 99% of bacteria, 84–100% of the biopolymer NOM fraction, and a high share of TEP vs surface seawater → intake choice materially changes membrane fouling load | **A — verified** |
| *Marine bacterial TEP and TEP precursors: characterization and RO fouling potential* (S0011916415300941) | Marine bacteria also produce TEP/TEP precursors; bacterial TEP has more protein than algal TEP; both can foul RO | **A** |

**Caveat to state in the deck:** none of these is a *Saudi plant-level bloom-vs-cost time
series*. That specific dataset does not exist in public — it is exactly the M1/G1 ask.

---

## 4. Pretreatment options that are actually proven

| Source | Claim | Strength |
|---|---|---|
| **Ghallilah SWRO, Ras Al Khaimah** (WaterWorld 2015; Aquatech/FEWA; 68 Ml/d) | DAF was **specifically included in the design** to handle red tides; plant "open for business" through blooms | **A/B — verified** |
| **González-Galvis & Hérard**, *Comparison of dissolved air flotation and ballasted sedimentation for the treatment of an algal impacted water*, **Desal. Water Treat. 245 (2022) 45** | DAF is considered better than conventional gravity settling for algal-laden waters | **A — verified** |
| SWRO pretreatment DAF review (2026, *J. Water Process Eng.*-type; S2213343726029209) | DAF "widely adopted to mitigate the impact of algal blooms" and to protect downstream processes from turbidity/SS peaks | **A/B — verified as existing** |
| **Evides Oosterschelde** (Netherlands), *Three years operational experience with ultrafiltration as SWRO pre-treatment during algal bloom* (Desal. Water Treat. 2013; open-science.unesco.org record) | During a bloom, UF required **in-line coagulation with ferric chloride**; 2010 dosing in the buffer tank was **unstable, needing 1–4 mg Fe/L**; the 2011 bloom was handled after moving coagulation in-line | **A/B — verified in substance.** The "**0.4–0.8 mg Fe/L**" figure carried in v3 is **UNVERIFIED — do not cite it** |
| UF + in-line coagulation "major review" conclusion (v3 claim) | — | **UNVERIFIED — do not cite until located** |

---

## 5. Scale constraint that killed v2's physics (carried forward)

| Source | Claim | Strength |
|---|---|---|
| US10399867B2 / US9670477B2 and acoustophoretic reviews | Best documented acoustophoretic channels ~400–700 mL/min; intermediate-scale ~1–10 mL/min | **B (patents/literature, not re-verified this round)** |

**Ramification (unchanged):** plant-scale acoustic treatment of a slipstream requires ~1,000
parallel channels. v4 does not treat water mass; it moves a tap and a dose.

---

## 6. Forecasting is real but commodity — **with a correction**

| Source | Claim | Strength |
|---|---|---|
| **Lin, Pierson & Mesman 2023**, *Prediction of algal blooms via data-driven machine learning models: an evaluation using data from a well-monitored mesotrophic lake*, **Geosci. Model Dev. 16:35–53** | GBR/LSTM can predict algal bloom dynamics and beat a process-based model in a **freshwater mesotrophic lake** | **A (paper) / C (relevance to us)** |
| CMEMS/IEO (Spain), ASIMUTH (Ireland) | Operational HAB forecasting services already exist for aquaculture/coastal users | **B — operational** |

**Correction:** v3 quoted "onset TPR 45–60%" and attributed it to Lin et al. That figure is
**not in the paper**, and the paper is about a freshwater lake, not marine HAB onset. v4 states
instead: *"data-driven bloom forecasting is feasible and skill-limited, demonstrated on
freshwater systems; we hold no verified marine-HAB accuracy figure."* Mis-citing a number is
exactly the failure mode domain judges punish.

---

## 7. Prior art / IP flags (unchanged, still not re-verified this round)

| Anchor | Why flagged |
|---|---|
| CN107986412B (modified clay HAB mitigation) | Formulation likely patent-covered — not our play |
| US10399867B2 (ultrasonic algae control, ~2037) | Patented — not our play |
| WO2013055207A1 (LG Sound, ceased) | Patent ceased; company/tech still active |
| Copernicus data + ML forecasting | Open / non-encumbering |
| **FCI-as-a-metric + response sequencing** | **Our claimed contribution; graded D/X — nobody found doing it** |

---

## 8. To-verify shortlist (v4)
1. A Saudi/Gulf **plant-level** TEP series or bloom-cost series (the M1 ask).
2. The Evides bloom-mode dose figure (replace the unverified 0.4–0.8 mg Fe/L with a citable one).
3. The "UF + in-line coagulation" review that v3 cited without a full reference.
4. Any published marine-HAB forecast skill figure (to replace the retracted 45–60%).
5. Whether copper-based algicide spraying (Israel, Sept 2026) has any published effect data —
   relevant to our no-oxidant argument and to regulators.
