# BloomShield v4 — Literature Review
## Re-verified evidence base (Oct 10, 2026) — the two corrections v3 needed, plus the industry reference text mined Oct 11

**Rule:** no invented citations; weak evidence is labelled weak; anything unverified is marked
UNVERIFIED and must not be quoted in a deck. Every row here also appears, graded, in
`../research/EVIDENCE_LEDGER.md`.

**Doc-set revision:** v4.5 (Oct 12, 2026). The `v4.1`/`v4.2` labels below are historical change markers (when each correction landed), kept as a record.

> **v4.5 note (de-foreignisation).** Foreign, single-country source rows were removed: the
> opening event is now **Shuqaiq, Red Sea, Saudi Arabia, Aug 2021** (E28), supported by the
> **2008–09 Arabian Gulf** record (E5). The full-scale 300,000 m³/d TEP study (**A**) is kept —
> only its site attribution is now generic (EVIDENCE_LEDGER §8 C19).

---

## 1. TEP is a primary RO biofoulant (the founding claim) — re-verified

| Source | Claim | Strength |
|---|---|---|
| **Meng et al. 2020**, *The role of transparent exopolymer particles (TEP) in membrane fouling: a critical review*, **Water Research 181:115930** (DOI 10.1016/j.watres.2020.115930) | TEP — gel-like particulate acidic polysaccharides formed by crosslinking — is primarily responsible for membrane (bio)fouling; described as "an ignored determinant" not yet addressed seriously in design/operation | **A — verified this round** |
| **Berman et al., full-scale study**, *Transparent exopolymer particles: potential agents for organic fouling and biofilm formation in desalination and water treatment plants* (a full-scale 300,000 m³/d Mediterranean SWRO plant; site described generically — see EVIDENCE_LEDGER §8 C19) | Pretreatment lowered chlorophyll and SDI by **~90%** relative to intake but TEP by only **~30%**; TEP deposited on clean surfaces within hours and preceded bacterial colonisation | **A — verified this round; the strongest single number we have** |
| Meng et al. 2016/2013 TEP precursor studies (*Water Research* / PMC4726276; PubMed 23703325) | TEP precursors (<0.4 µm) can pass conventional/low-pressure pretreatment and re-assemble under shear at the RO surface | **A** |
| *Biofouling in capillary and spiral wound membranes facilitated by marine algal bloom*, Sci. Total Environ. (2017) | Algal organic matter accelerates conditioning-film → attachment → biofilm; granular media breakthrough is likely (pores ~150 µm) | **A** |

**Gap (still open, but narrowed):** the Gulf/Red-Sea TEP evidence is real but thin. See §3.

---

## 2. What a bloom actually costs an operator — re-verified, and corrected

| Source | Claim | Strength |
|---|---|---|
| **Shuqaiq, Red Sea, Saudi Arabia — Aug 2021** (*Desal. Water Treat.* 252 (2022) review) | Bloom at the Shuqaiq intake (fish kills, reddish-brown discoloration, odour); **RO production suspended**; **~28% of total daily production lost**; pumping to the Asir and Jazan regions cut **30%**; cause = **pretreatment clogging and unacceptable feedwater quality (high SDI)** | **A — verified. This is the lead case (E28)** |
| **Richlen et al. 2010**, *The catastrophic 2008–2009 red tide in the Arabian Gulf region…*, **Harmful Algae** | *Cochlodinium polykrikoides*, Aug 2008 – Mar 2009, first documented in the Arabian Gulf; >650 t fish deaths; plants shut for weeks–months; authors call for monitoring **and technology to prevent desalination plant closures** | **A/B — verified** |
| Industry analysis (Genesis Water Technologies) | SWRO OPEX: membrane replacement **5–10%**, chemicals **5–15%** | **C — industry estimate, re-verify before quoting** |
| WaterWorld (algal attacks) | One plant reported 100% RO membrane replacement after severe biofouling | **C — industry press; keep, but not as the headline** |

**Net correction:** the verified loss is **lost production + turbidity/pretreatment overload +
chemical spend**. Membrane destruction is a documented historical risk (2008–09, WaterWorld),
but in the plant-level events we hold the recorded cause was pretreatment clogging and
feedwater quality — **not** membrane failure (E28, E4). v4's headline follows the evidence, not
the drama.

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

## 5. The industry's own reference text — mined this session

Two authoritative sources were mined directly this round (not via summaries). Both are recorded,
page-cited and graded in `../research/EVIDENCE_LEDGER.md` (E30–E37) and expanded with page-level
quotations in `../research/RESPONSE_OPTIONS.md`; citations below use the guide's own page numbers.

### 5a. IOC/UNESCO–IDA Guide No. 78 (2017), Chapter 9 — "Algal biomass pretreatment in SWRO"

**Dixon, Boerlage, Voutchkov, Henderson, Wilf, Zhu, Tabatabai, Amato, Resosudarmo, Pearce,
Kennedy, Schippers & Winters**, *Harmful Algal Blooms (HABs) and desalination: a guide to impacts,
monitoring and management*, IOC Manuals and Guides No. 78, UNESCO-IOC / International Desalination
Association (2017), 268 pp. Grade **B** — a **consensus manual**, not peer-reviewed primary
literature. It is the industry's own reference manual, written by the pretreatment practitioners
themselves, so it is *high-authority* B (regraded from A in v4.2 after hostile review).

| Source (§) | Claim | Strength |
|---|---|---|
| Guide Ch. 9 §9.11, p. 307 | **Avoiding chlorination–dechlorination during a bloom prevents downstream fouling:** "While chlorination will destroy HAB cells, broken cells will release AOM, causing downstream fouling. The AOM is more important in terms of negative impacts than the intact cells, which are more easily removed during pretreatment" | **B — verified this round. The no-lysis design rule, stated as industry consensus** |
| Guide Ch. 6 §6.2 p. 200, §6.6 p. 199; Ch. 8 §8.3 p. 228 | **The no-lysis rule has a public-health justification, not only a fouling one.** Chlorine lyses cells and releases AOM *and* intracellular toxins; "**Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**" Suspending intake chlorination retains toxins intracellularly and allows "*intracellular toxin removal upstream of the RO step*" | **B — added v4.2 (E39). Three independent locations agree. Closes the "public-health gap" objection to the no-lysis rule** |
| Guide Ch. 7 §7.3.3 p. 210; Ch. 8 §8.3 p. 228 | **The limit on the above:** oxidants *do* degrade some toxins — ozonation significantly reduced but did not eliminate brevetoxin (above commercial oxidant levels); distribution chlorination adds a barrier for e.g. saxitoxin | **B — added v4.2 (E40). Lysis-avoidance is the better default, not a toxin-control strategy** |
| Guide Ch. 9 §9.5.4/§9.5.6, pp. 277–278 | Seawater DAF practical algal removal is **40–50%** ("can be as low as 40%") vs freshwater 90–99%; up to 99% only with optimised coagulation-flocculation; full-scale seawater experience "very limited"; seawater needs ~30% more pressure or ~20% more recycle | **B** |
| Guide Ch. 9 §9.6.1/§9.6.6 | Coagulation + granular media filtration is "the most commonly used source water pretreatment process for SWRO desalination plants today"; algal removal 20–90%+; TOC 20–30% single-stage, 40–60% two-stage; first stage 60–80% of solids, second >99%; **UF 99%+ vs dual media 74% for algae** (Gustalli et al. 2013) | **B** |
| Guide Ch. 9 §9.8.5, p. 296 | UF bloom-mode stabilised by coagulation at **0.5–1.5 mg Fe/L**; HAB cells removed >99%; >80% biopolymer removal needs **5–10 mg Fe/L** (extra cost, sludge complexity); "shear stress and pressure can damage cells and cause a release of AOM"; large cells (_Noctiluca_) plug UF fibres | **B** |
| Guide Ch. 9 §9.10.6–9.10.7, pp. 306–307 | At severe algal concentrations operators reduce capacity or **shut down the RO**; suspend chlorination–dechlorination; a non-oxidizing biocide (**DBNPA**) to the RO may be considered; CIP afterwards (pH 12 for biofilm, ~2% citric acid for iron). Lowering flux/recovery gives only minor benefit — **optimising pretreatment is the better lever**. The suspend-chlorination advice is paired with the plant's toxin barrier and toxin monitoring — never a substitute (ledger #11 / G-n) | **B** |
| Guide Ch. 6 §6.6, p. 199 | Subsurface intakes act as engineered pretreatment, eliminating algae, a high share of bacteria and a significant share of NOM including sticky biopolymers; "it is likely that most of the subsurface intake systems would allow a SWRO plant to operate continuously during a bloom without interruption"; but motile and diel-migrating species move through the water column, so a fixed deep intake is not a guarantee | **B** |
| Guide Ch. 7 §7.4, p. 214 | Most bloom prevention/control is beyond the operator's control and "remain[s] experimental or [is] practical only on a small scale"; copper sulfate is "cell lysis but little toxin degradation"; "high costs will likely prohibit the frequent use of these methods" | **B** |

> **The finding that validates the thesis:** the guide states the core BloomShield rule unprompted,
> in its own words — **broken cells release AOM, and the AOM matters more than the intact cells**.
> That is the no-lysis design rule as industry consensus, and it makes "kill the bloom" the
> *documented* standard error rather than a straw man.
>
> **And it is not a fouling argument alone** (added v4.2, E39): the same rule has an explicit
> **public-health** justification — *"Retaining toxins inside the algal cells will improve their
> removal in SWRO pretreatment processes"* (Ch. 6 §6.2, p. 200), *"retain toxins intracellularly"*
> (§6.6, p. 199), *"intracellular toxin removal upstream of the RO step"* (Ch. 8 §8.3, p. 228).
> Three independent locations. The limit is stated with equal force at E40: oxidants degrade some
> toxins, so no-lysis is the better **default**, not a toxin-control strategy.

**The industry-standard five response options** (the operators' own menu, read off the guide):

1. **Avoid** — subsurface / beach-well intake (the single best-evidenced option; structural, capex-framed; Missimer et al. 2013 = ledger E29).
2. **Separate, gently** — coagulation + DAF (the guide's preference for heavy-cell blooms; low shear).
3. **Separate, conventionally** — coagulation + granular media filtration (the most widely installed SWRO pretreatment in the world).
4. **Polish** — coagulation + UF/MF (bloom-mode dose 0.5–1.5 mg Fe/L; targets the dissolved-AOM residual).
5. **Contain and re-tune** — throttle/pause + suspend chlorination + DBNPA + CIP. *Suspending chlorination is paired with the plant's toxin barrier and toxin monitoring — never a substitute for them (ledger #11 / G-n).*

Full detail, page-level citations and the "what is **not** a solution" list (velocity caps,
microstrainers, cartridge filters, oxidants, copper sulfate) are in
`../research/RESPONSE_OPTIONS.md`.

### 5b. Neumann et al., IDRA World Congress 2024 — the one-year SWRO pilots

**Neumann et al.**, *"Advantages of ultrafiltration as pretreatment for SWRO during seasonal organic
load variations and algae bloom,"* IDRA World Congress 2024, Abu Dhabi (REF: IDRAWC24-Neumann),
DuPont Water Solutions; two one-year pilot campaigns — **Sohar Industrial Port (Oman)** and
**Jamnagar (India)**. Grade **B** — vendor-authored, with named sites and raw data (regraded from
B/A to B in v4.2 after hostile review: a vendor conference paper is not independent).

| Source | Claim | Strength |
|---|---|---|
| Neumann et al., IDRA WC 2024 | Severe bloom (chl-a baseline <100, outliers <250 µg/L) made UF **non-sustainable even at reduced flux and recovery**; switching on **in-line coagulation at 0.5 mg/L Fe³⁺ stabilised permeability above 300 L/(m²·h·bar)** in the dosed line while the undosed line collapsed | **B — verified** |
| Neumann et al., IDRA WC 2024 | Jamnagar (pre-coagulation → DAF → coarse sand → UF) achieved **COD removal 70–90%, filtrate turbidity <0.1 NTU, SDI <3**, and UF gave **0.2 bar lower RO differential pressure** than GMF | **B — verified** |
| Neumann et al., IDRA WC 2024, Fig. 3 | Chl-a impact categories for a warm-coast SWRO site: **I <1, II <10, III (bloom) <20** (outliers <100), **IV (severe) <100** (outliers <250) µg/L | **B — verified. Usable as a load-index banding anchor** |

**Why both sources matter for the framing.** The guide is the *consensus on what to do*; the pilot
is the *full-scale ceiling on how far UF alone holds*. Together they define the response menu the
forecast-aware adaptive controller sequences, and they supply the chl-a banding (I–IV) that lets the
decision layer speak in the plant's own load units rather than in chlorophyll alone.

---

## 6. Scope: no physical treatment device

**Ramification:** v4 does not treat water mass — it moves a tap and a dose. No device is proposed
(E15, a scope rule).

---

## 7. Forecasting is real but commodity — **with a correction**

| Source | Claim | Strength |
|---|---|---|
| **Lin, Pierson & Mesman 2023**, *Prediction of algal blooms via data-driven machine learning models: an evaluation using data from a well-monitored mesotrophic lake*, **Geosci. Model Dev. 16:35–53** | GBR/LSTM can predict algal bloom dynamics and beat a process-based model in a **freshwater mesotrophic lake** | **A (paper) / C (relevance to us)** |
| CMEMS/IEO (Spain), ASIMUTH (Ireland) | Operational HAB forecasting services already exist for aquaculture/coastal users | **B — operational** |

**Correction:** v3 quoted "onset TPR 45–60%" and attributed it to Lin et al. That figure is
**not in the paper**, and the paper is about a freshwater lake, not marine HAB onset. v4 states
instead: *"data-driven bloom forecasting is feasible and skill-limited, demonstrated on
freshwater systems; we hold no verified **third-party or Gulf** marine-HAB accuracy figure — our own
measured skill is an **onset** model on California data (AUC 0.887)."* Mis-citing a number is
exactly the failure mode domain judges punish.

**The narrower, defensible claim (v4.1; re-scoped v4.3).** Prediction is *not ours to sell*. The 35
smart buoys across ~3,500 km of coast (E25) and the satellite→drone→buoy→lab stack (E26) are **NCEC
environmental/pollution monitoring, not intake instruments**, and whether their data reaches
SWCC/SWA intake or operations teams is **not established** by any located source. The claim that
SWCC, ACWA Power and TAQA run AI intake-quality models predicting blooms and high-turbidity events
**24–72 h ahead** rests on a **single secondary source and must not be stated as fact** (E27(a),
grade C; forbidden claim #14) — operator-side intake forecasting is **our inference (D)**, not a
documented capability (E27(b)). On the measured evidence, in-situ intake data is the load-bearing
input and no free satellite product carries the onset signal; we therefore never pitch forecasting
as novel, and equally never assert an operator-side forecast we have not verified. An independent prior-art check **falsified the "unoccupied space" claim** (ledger E21 retracted; C18):
**SEAWATCH® (Fugro)** already sells 7-day desalination intake forecasts and states pretreatment
(DAF, dosing) "can be activated before the event arrives", and **Spectromarine** already sells
"predictive biofouling control ... decision enablement" — both vendor material (grade **C**);
**Luhede et al. 2025** already applies the act/wait cost threshold, to a shellfish fishery (grade
**A**). What survives is only a **domain transfer (grade D)** — applying cost-loss decision theory
at an SWRO intake with a no-lysis response menu — and it is **not a moat**. The decision rule and
buildability conditions are in `../feasibility/FEASIBILITY.md` §3 and the response menu in
`../research/RESPONSE_OPTIONS.md`.

**The decision rule's validity condition.** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal
error in both costs cancels: the modelled 'act at ~10%' default (`R = 10`, `p* ≈ 9%`) holds **only
while R ≥ 9** (at R = 2.5 the same rule says **WAIT** on a 10% signal, p* = 28.6%). It is
**MODELLED** (grade D), not measured — no plant data exists to calibrate `R`, which is exactly the
§9.1 ask. The controller's output is **advisory** (human-in-the-loop) and does not control the
fouling load.

---

## 8. Prior art / IP flags (unchanged, still not re-verified this round)

| Anchor | Why flagged |
|---|---|
| CN107986412B (modified clay HAB mitigation) | Formulation likely patent-covered — not our play |
| Copernicus data + ML forecasting | Open / non-encumbering |
| **FCI-as-a-metric + response sequencing** | **NOT novel — prior art exists.** An independent check falsified the "unoccupied space" claim: **SEAWATCH®/Fugro** sells desalination intake forecasts with pre-event DAF/dosing activation; **Spectromarine** sells "predictive biofouling control"; **Luhede et al. 2025** already applies the act/wait cost threshold (to a fishery). Our contribution is a **domain transfer (grade D)** only — see `../research/DECISION_LAYER_PRIOR_ART.md` and ledger E21 (retracted) / C18 |

---

## 9. To-verify shortlist (v4.1)
1. A Saudi/Gulf **plant-level** TEP series or bloom-cost series (the M1 ask). *Also the one input
   that would let us replace every modelled decision threshold with a calibrated one.*
2. The Evides bloom-mode dose figure (replace the unverified 0.4–0.8 mg Fe/L with a citable one).
3. The "UF + in-line coagulation" review that v3 cited without a full reference.
4. Any published marine-HAB forecast skill figure (to replace the retracted 45–60%).
5. Whether any published effect data exists for oxidant/algicide use during a bloom —
   relevant to our no-oxidant argument and to regulators.
