# BloomShield v4 — Evidence Ledger
## Every claim → source → grade → what we are forbidden to say

**Date:** Oct 10, 2026 · **rev. v4.9, Oct 13, 2026** · **Grading:** **A** peer-reviewed/primary and verified this round ·
**B** credible institutional/news, verified this round · **C** secondary/industry, plausible but
unverified · **D** our own reasoning (hypothesis) · **X** unverified/unknown — never quote as fact

> **Revision note.** The `rev.` in the header tracks the **doc set** (v4.9, Oct 13, 2026); the ledger
> **body** was last content-revised at **v4.7** on the same date. The `v4.1`/`v4.2`/`v4.3` references
> below are historical correction-ledger markers, kept as a record. (Figure 06 carries the v4.7 body
> label on purpose.)

> **v4.7 note (photo-based bloom identification).** **E53** added for the P5 component —
> **photo-based bloom identification (community / fisher reporting + image classification)** — a
> **design proposal, NOT built**, graded **D** for the design and cross-referencing
> `../research/IMAGE_DETECTION_PRIOR_ART.md` for any external classifier claim. Forbidden claim
> **#16** added so no accuracy figure of ours can be quoted and no photo taxon call can be
> presented as a laboratory confirmation. Consistency checker ceiling raised to **E53**.

> **v4.8 note (fisher intake channel).** **E54** added for the **fisher intake channel** — how a
> photo travels from a boat at sea to the plant. The channel pattern is **occupied** (EPA
> bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, Mote CSIC, PICES-MAFF FishGIS, Gigila/Vanuatu —
> catalogued in `../research/FISHER_REPORTING_PRIOR_ART.md`) and **we claim no novelty for it**;
> only the **integration into an SWRO intake decision** is ours, grade **D**. The governing
> finding: **fishers are validated at WHERE and WHEN, not at WHAT** — no located study validates
> taxon identification from a fisher's field photograph. Forbidden claim **#17** added.
> Consistency checker ceiling raised to **E54**. Channel spec:
> `../architecture/FISHER_INTAKE.md`.

> **v4.9 note (2026-10-13) — photo-based bloom identification REMOVED.** By founder decision,
> the **photo-based bloom identification / fisher-reporting feature is removed from the project**
> — it is no longer part of any product surface (P5 deleted; the ladder returns to P0–P4), and
> the companion documents (`../architecture/DETECTION_LAYER.md`,
> `../architecture/FISHER_INTAKE.md`, `IMAGE_DETECTION_PRIOR_ART.md`,
> `FISHER_REPORTING_PRIOR_ART.md`) were deleted (git history preserves them). **E53 and E54 are
> struck as RETRACTED/RETIRED v4.9** below — entry numbers kept so cross-references resolve; do
> not cite or reinstate. Forbidden claims **#16 and #17 remain in force**: no working classifier
> exists and no fisher programme exists, which is now true for the more basic reason that the
> feature is gone.

> **v4.2 note.** A hostile-review round (see `../critique/`) found four defects, all fixed here:
> **(1)** guide-sourced entries were over-graded — a consensus manual is **B**, not A (E30–E36
> regraded); **(2)** the no-lysis rule was presented as a fouling argument only, omitting the
> **toxin** justification that the guide itself gives — added as **E39**, with its own honest limit
> as **E40**; **(3)** forbidden-claim **#11** added so we cannot claim lysis-avoidance removes the
> toxin barrier; **(4)** the demo hard-coded an undocumented `C_hit` — now derived and documented.

> **v4.3 note (Oct 12, 2026).** A second research pass extended the ledger and fixed one
> mis-framing. **(1)** E25 and E27 overstated HAB **forecasting that reaches plant operators** —
> the 35 buoys are **NCEC environmental/pollution monitoring**, not intake instruments, and no
> located source establishes that their data reaches SWCC/SWA intake teams; both entries are
> re-scoped (§6, C15). **(2)** Eleven new entries (E41–E51) document the operator-side picture:
> SWCC's installed pretreatment and the **DAF-bypass** operating pattern; the 2008–09 driver for
> regional DAF/UF adoption; SWA's own AI strategy and its capital-project procurement (SWA is the
> regulator, not the software buyer — the buyers are the plant operators/developers); KAUST's adoption-maturity
> assessment; a regional EO/ML forecasting paper that already occupies the forecast layer; the
> ferrate/oxidant literature; and the team's own measured Fujairah chlorophyll record.
> **(3)** Forbidden claims **#12–#14** added (buoys ≠ intake forecasting; NCEC data ≠ SWCC
> operations; the "24–72 h AI model" claim is not verified).

> **v4.5 note (de-foreignisation).** Foreign, single-country source material was removed from
> every project material, and the problem evidence re-anchored on the **regional** record. **(1)**
> The headline event and its sources — a foreign coastal shutdown series and the foreign
> replacement-membrane stockpile spun out of it — were removed; **E6, E7, E8 are retired**
> (rows kept for the record, never cited). **(2)** The lead case is now **E28 — Shuqaiq, Red Sea,
> Saudi Arabia, Aug 2021**, supported by **E5 — 2008–09 Arabian Gulf**; **E20** is re-sourced to
> those two. **(3)** The full-scale 300,000 m³/d TEP finding (**E2**) is **kept as a finding** but
> its site is now described generically (see §8 C19); the peer-reviewed citation is retained.

---

## 1. Ledger

| # | Claim | Source | Grade | Status |
|---|---|---|---|---|
| E1 | TEP is a primary cause of RO (bio)fouling; formed from crosslinked acidic polysaccharides | Meng et al. 2020, *Water Research* 181:115930 | **A** | verified this round |
| E2 | Conventional full-scale pretreatment removes ~90% of chlorophyll/SDI but only ~30% of TEP | **Full-scale 300,000 m³/d Mediterranean SWRO plant study** — Berman et al., *Desal. Water Treat.* (peer-reviewed; site described generically — see §7 C19) | **A** | verified this round |
| E3 | Algal organic matter accelerates biofilm onset on RO membranes | *Sci. Total Environ.* (2017) | **A** | verified this round |
| E4 | TEP in RO feed correlates with flux decline; 2008 Gulf shutdowns attributed to TEP/pretreatment clogging | Li et al. 2016, *Desalination* 383 (KAUST) | **A** | verified this round |
| E5 | 2008–09 Arabian Gulf *C. polykrikoides* bloom: weeks–months of plant shutdowns, >650 t fish deaths | Richlen et al. 2010, *Harmful Algae* | **A/B** | verified this round |
| E6 | *(number retired v4.5)* — this entry described a **foreign, single-country** desalination shutdown event. The event and its sources were removed from every project material; the regional anchors are **E5** (2008–09 Arabian Gulf) and **E28** (Shuqaiq 2021). Do not cite or reinstate. | — | **RETIRED v4.5** | removed in the v4.5 de-foreignisation sweep |
| E7 | *(number retired v4.5)* — this entry carried a **replacement-membrane stockpile** figure from a foreign utility. The claim is **not used anywhere** in the project (it was never a supported membrane-loss claim) and was removed with the event in E6. | — | **RETIRED v4.5** | removed in the v4.5 de-foreignisation sweep |
| E8 | *(number retired v4.5)* — this entry described a **foreign emergency algicide action**. Removed with the event; the no-lysis argument stands on the guide's own consensus (E30, E39) and does not need it. | — | **RETIRED v4.5** | removed in the v4.5 de-foreignisation sweep |
| E9 | DAF was included in Ghallilah (RAK, 68 Ml/d) design specifically for red tides | WaterWorld/Aquatech/FEWA | **A/B** | verified this round |
| E10 | DAF outperforms conventional gravity settling for algal-laden water | *Desal. Water Treat.* 245 (2022) 45 | **A** | verified this round |
| E11 | UF as bloom-mode pretreatment required in-line ferric coagulation; buffer-tank dosing unstable at 1–4 mg Fe/L (2010), fixed by going in-line | Evides Oosterschelde, 3-year campaign | **A/B** | verified this round |
| E12 | Subsurface/well intakes sharply cut algae, bacteria, biopolymer NOM and TEP vs surface intake (Jeddah, Red Sea) | Subsurface intake study, PubMed 26497939 | **A** | verified this round |
| E13 | Data-driven bloom forecasting is feasible but skill-limited; demonstrated on a freshwater mesotrophic lake | Lin, Pierson & Mesman 2023, *GMD* 16:35–53 | **A (paper) / C (relevance)** | verified this round |
| E14 | Operational HAB forecast services already exist (CMEMS, IEO, ASIMUTH) | provider documentation | **B** | carried from v3, not re-verified |
| E15 | **Scope rule — no physical treatment device.** The project proposes no device that would be built, bought or sold; every lever the controller selects among already belongs to the plant. This is a **design scope decision (D), not an evidence claim**, so it needs no external citation | — (scope decision) | **D** | **withdrawn and replaced in v4.4** — the earlier physical-treatment-throughput entry was retired along with the topic it concerned |
| E16 | Saudi Arabia is the world's largest desalinated-water producer; capacity reported 7.5–9 M m³/day (NTP cites 4.6 → ~16 M m³/day production capacity) | vision2030.ai, Argaam/NTP 2025 report | **B/C** | industry/secondary — re-verify before quoting |
| E17 | Membrane replacement ≈ 5–10% of SWRO OPEX; chemicals ≈ 5–15% | Genesis Water Technologies | **C** | industry estimate |
| E18 | One plant reported 100% RO membrane replacement after severe biofouling | WaterWorld | **C** | industry press |
| E19 | Lysis-avoiding sequencing (no oxidant) leaves a lower TEP/fouling load than the oxidant route **at plant scale** | our synthesis of E1–E4 | **D** | hypothesis; needs pilot or counter-evidence |
| E20 | Response latency (not membrane destruction) is the dominant verified bloom cost | our synthesis of E5 + E28 | **D** | hypothesis, strongly suggested by evidence |
| E21 | ~~FCI as a sold metric; nobody sells bloom→fouling-cost translation with a response loop~~ | ~~our search found nothing~~ | **D** | **RETRACTED v4.4 — the novelty claim is falsified.** The claim that the space is unoccupied is false. The adjacent space is **occupied** and the occupants are named: **SEAWATCH® (Fugro)** sells 7-day desalination intake-water-quality forecasts and states pretreatment (DAF, chemical dosing) "can be activated before the event arrives — not as an emergency response", with a **live Jan-2025 Middle East desalination case study** (vendor material, grade **C**); **Spectromarine** sells "predictive biofouling control for SWRO" with SCADA/PLC integration and "decision enablement, not reporting" (vendor, grade **C**); **Luhede et al. 2025**, *J. Environ. Manage.* 373:123288 derives the same act/wait cost threshold (implied c/d ≈ 3/30 ≈ 10%) for a **shellfish fishery** (grade **A**); the **2026 Arabian Gulf/Sea of Oman EO/ML paper** occupies the regional forecast layer (grade **A/B**); **HABGuardAI** claims 2-week desalination-intake prediction (grade **C/X**). What survives is only a **DOMAIN TRANSFER (grade D)** — applying cost-loss decision theory at a SWRO intake with a no-lysis-constrained response menu — and it is **not a moat**: an incumbent can add it in a sprint. See §7 C18. |
| E22 | 0.4–0.8 mg Fe/L optimum at the UF feed-pump suction | v3, source not located | **X** | **RETRACTED** — do not cite |
| E23 | Marine HAB forecast onset TPR 45–60% | v3 attributed to Lin 2023 | **X** | **RETRACTED — mis-attribution; the figure is not in the paper** |
| E24 | One avoided shutdown day is worth $100k–270k | v2 deck, unsourced for our case | **X** | do not quote until sourced per plant |
| E25 | Saudi Arabia completed deployment of **35 smart monitoring buoys** across ~3,500 km of Red Sea + Arabian Gulf coastline (July 2026), **by the National Center for Environmental Compliance (NCEC)** as part of a **marine and coastal pollution-monitoring programme** — **environmental monitoring, not plant intake operations**. Whether NCEC buoy data feeds SWCC/SWA intake or operations teams is **not established** by any located source | Arab News 27 Jul 2026; The Saudi Times 26 Jul 2026; SPA (individual installations at Aseer, Jubail, Jeddah, Yanbu, Jizan) | **B** (that the buoys exist and are NCEC *environmental* monitoring) | **re-scoped in v4.3** — removes the earlier implication that Saudi HAB forecasting reaches plant operators. Do **not** present as an intake-forecasting asset (forbidden claim #12) |
| E26 | Saudi marine monitoring is an **integrated stack**: satellite detection → drone field verification → smart buoys → mobile-lab confirmation | Arab News (NCEC) | **B** | verified this round · **scope note (v4.3):** this is an **NCEC environmental** monitoring stack — it is *not* established to be an intake-forecasting service for plants (see E25, forbidden claims #12–#13) |
| E27 | **(a) Documented (operator-side intake forecasting):** the only located source is one secondary industry analysis (aiinarabia.com) claiming SWCC, ACWA Power and TAQA run AI models predicting HABs/high-turbidity **24–72 h ahead** and attributing part of their 2025 Rabigh/Jubail gains to them — **grade C, not verified**; no primary or operator confirmation was located. What *is* documented is intent and environmental monitoring — SWA's own AI strategy (E44) and NCEC's environmental buoys/stack (E25/E26) — neither of which is established to be an intake-forecasting feed. **(b) Our inference:** given SWCC's instrumented large SWRO plants (E41) and SWA's AI strategy (E44), operator-side intake forecasting is *plausible* but unproven — treat as an assumption, not a fact | aiinarabia.com (secondary); SWA 2025 report (E44); NCEC (E25/E26) | **C** (the 24–72 h claim) **/ D** (our inference) | **re-scoped in v4.3.** Do **not** state the 24–72 h AI-model claim as fact (forbidden claim #14); do **not** imply NCEC buoys or NCEC data provide intake forecasting (forbidden claims #12–#13) |
| E28 | Shuqaiq (Red Sea, Aug 2021): bloom caused fish kills + discoloration; RO production suspended; **~28% of total daily production lost**, pumping to Asir/Jazan cut 30% | *Desal. Water Treat.* 252 (2022) review | **A** | verified this round |
| E29 | **Subsurface intakes** (vertical/angle/radial wells, beach or seabed galleries) act as intake **and** pretreatment: SDI lowered **75–90%**, **nearly all algae removed**, >90% bacteria removed, TOC/DOC reduced, and **biopolymers + polysaccharides that cause organic membrane biofouling virtually eliminated**; SWRO **opex reduced 5–30%**, higher capex but life-cycle saving over 10–30 yr | Missimer et al. 2013, *Desalination* 322:37–51 (KAUST WDRC), doi:10.1016/j.desal.2013.04.021 | **A** | verified this round |
| E30 | **Industry consensus on pretreatment during HABs:** avoid chlorination–dechlorination (broken cells release AOM, and **AOM matters more than the intact cells**); DAF is preferred for heavy-cell blooms; GMF and UF handle lighter blooms with DAF upstream prudent for heavy ones; coagulation assists all three and removes AOM best | IOC/UNESCO–IDA Guide No. 78, Ch. 9 §9.11, p. 307 | **B** | verified this round · **regraded A→B (v4.2)**: the guide is the sector's consensus reference, not peer-reviewed primary literature. High-authority B. |
| E31 | **Seawater DAF practical algal removal is 40–50%** (as low as 40%), well below freshwater 90–99%; up to 99% only with optimised coagulation; full-scale seawater DAF experience "very limited"; seawater needs ~30% more pressure or ~20% more recycle | Guide, Ch. 9 §9.5.4/§9.5.6, pp. 277–278 (per Voutchkov 2013) | **B** | verified this round · **regraded A→B (v4.2)** — secondary even within the guide |
| E32 | **Coagulation + granular media filtration is the most commonly used SWRO pretreatment today**; algal removal 20–90%+; TOC 20–30% single-stage, 40–60% two-stage; first stage 60–80% of solids, second >99%; **UF 99%+ vs dual media 74% for algae** (Gustalli et al. 2013) | Guide, Ch. 9 §9.6.1, §9.6.6 | **B** | verified this round · **regraded A→B (v4.2)**; the 99%-vs-74% sub-claim rests on Gustalli et al. 2013 as cited within the guide |
| E33 | UF bloom-mode is stabilised by coagulation at **0.5–1.5 mg Fe/L**; **>99% cell removal**; >80% biopolymer removal needs **5–10 mg Fe/L**; shear/pressure can damage cells and *release* AOM; large cells (_Noctiluca_) plug fibres | Guide, Ch. 9 §9.8.5, p. 296 | **B** | verified this round · **regraded A→B (v4.2)** |
| E34 | **Full-scale pilot:** severe bloom (chl-a baseline <100, outliers <250 µg/L) makes UF non-sustainable even at reduced flux/recovery; **in-line coagulation at 0.5 mg/L Fe³⁺ restored permeability >300 L/(m²·h·bar)** while the undosed line collapsed; DAF+coarse media+UF gave **COD removal 70–90%**, filtrate turbidity **<0.1 NTU, SDI <3** | Neumann et al., IDRA WC 2024, Abu Dhabi (DuPont; Sohar + Jamnagar 1-yr pilots) | **B** | verified this round · **regraded B/A→B (v4.2)**: vendor-authored conference paper with named sites and raw data, but not independent |
| E35 | At severe blooms the consented operator actions are: reduce capacity; **shut down the RO**; **suspend chlorination**; add a non-oxidizing biocide (**DBNPA**) to the RO; CIP afterwards (pH 12 for biofilm, ~2% citric acid for iron). Lowering flux/recovery has only minor benefit — optimising pretreatment is the better lever. **Suspending chlorination is paired with the plant's toxin barrier and toxin monitoring — never a substitute for them (forbidden claim #11 / G-n).** | Guide, Ch. 9 §9.10.6–9.10.7, pp. 306–307 | **B** | verified this round · **regraded A→B (v4.2)** |
| E36 | Velocity caps "cannot detect the change in flow direction or swim away fast enough to avoid entrainment"; microstrainers foul with algae (shorter cycles); cartridge filters are protection only and "will most likely foul during or following a bloom" | Guide, Ch. 6 §6.6 p. 199; Ch. 9 §9.7, §9.9.1, §9.11 | **B** | verified this round · **regraded A→B (v4.2)** |
| E37 | Chl-a impact categories for a warm-coast SWRO site: **I <1**, **II <10**, **III (bloom) <20** (outliers <100), **IV (severe) <100** (outliers <250) µg/L | Neumann et al., IDRA WC 2024, Fig. 3 | **B** | verified this round |
| E38 | **Decision-rule default (our model):** ACT when `p > p*`, with `p* = 1/(1+R)`, `R = (C_hit − C_mit)/C_fa`; worked default `C_hit − C_mit = 250,000 SAR`, `C_fa = 25,000 SAR` ⇒ **R = 10, `p* ≈ 9%`** | our model (expected-value decision layer) | **D** | modelled default — calibrate from one plant's false-alarm vs hit records (`../feasibility/RETROSPECTIVE_PROTOCOL.md` §4b, test T8). **Validity condition:** `R` is a *ratio*, so an equal error in both costs cancels — the worked 'act at ~10%' default holds **only while R ≥ 9** (at R = 2.5 the same rule says **WAIT** on a 10% signal, p* = 28.6%); every figure is **MODELLED** (SIMULATED), not measured |
| E39 | **The no-lysis rule has a public-health justification, not only a fouling one.** Chlorine lyse algal cells and releases both AOM (sticky TEP) *and* intracellular toxins; "**Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**" Suspending intake chlorination during a bloom limits AOC generation, cell lysis and AOM release **and** retains toxins intracellularly | Guide, Ch. 6 §6.2 / §6.6, pp. 199–200; Ch. 8 §8.3, p. 228: "This allows **intracellular toxin removal upstream of the RO step** and thus less dependence on this process as a sole toxin removal mechanism" | **B** | **verified this round — three independent locations in the guide agree.** Closes the "public-health gap" objection: lysis-avoidance is a *toxin-barrier* argument, not a fouling convenience |
| E40 | **Counter-side, stated honestly: oxidants do degrade some toxins.** Ozonation lysed several marine HAB taxa and **significantly reduced — but did not eliminate — brevetoxin**, at oxidant levels far above commercial practice; distribution-system chlorination adds a barrier for some toxins (e.g. saxitoxin). Therefore lysis-avoidance does **not** remove the need for a toxin barrier | Guide, Ch. 7 §7.3.3, p. 210 (per Schneider et al. 2003; Oemcke et al. 2005); Ch. 8 §8.3, p. 228 (per Laycock et al. 2012) | **B** | verified this round — **this is the limit on E39**: no-lysis is the better default, not a toxin-control strategy on its own |
| E41 | **SWCC's flagship plant already owns bloom-grade pretreatment.** Ras Al Khair (SWCC flagship SWRO) runs **Enflo-DAF dissolved-air flotation + dual-media filtration** | IWA *Water Practice & Technology* 7(4), "SWRO pre-treatment design and operation using Enflo-DAF technology" | **A** | verified this round — peer-reviewed journal article describing an operating plant's design |
| E42 | **The DAF is bypassed by default.** At Al-Zawrah (FEWA, UAE) the DAF "is equipped with a bypass line and will be out of service during normal operation" — **DAF, flocculation and coagulation are engaged only during red-tide (HAB) periods** | IDA paper, "AL-ZAWRAH NEW 10 MIGD SWRO DESALINATION PLANT" | **B** | verified this round — industry-association technical paper on a named operating plant; **not** peer-reviewed primary literature |
| E43 | **The 2008–09 Gulf HAB drove regional DAF/UF adoption, and the sector names forecasting as the next step.** "Chronological analysis underscores the increasing trend in the operation of dissolved air flotation and ultrafiltration systems since severe HABs in the Middle East from 2008 to 2009"; the same review names the future direction as "intelligent monitoring and prediction of HABs" | *Desalination* 2022, "Fouling control in SWRO desalination during harmful algal blooms: A historical review and future developments" | **A** | verified this round — peer-reviewed review in a primary journal |
| E44 | **SWA has an explicit, published AI strategy.** A 2025 Saudi Water Authority report, "AI Applications in The Desalination Industry", calls AI integration "a vital step" | Arab News, 14 Sep 2026 (reporting the SWA report) | **B** | verified this round — institutional strategy reported in the press; **a news article is not grade A**, and the underlying report was not read directly |
| E45 | **KAUST's adoption-maturity assessment: the field sits between lab and routine deployment.** Najat Amin (KAUST PhD): "Most implementations today sit somewhere between well-validated laboratory models and site-specific pilot projects, rather than routine deployment." Prof. Noreddine Ghaffour (KAUST) names the obstacles — **cost/complexity of upgrading existing plants; legacy equipment "may not easily connect with modern AI tools"; the need for accurate, consistent data; and a shortage of specialists** who understand both AI and desalination. He predicts AI-driven plants "could handle most routine decision-making by the end of the decade, while engineers move into a supervisory role" | Arab News / KAUST-sourced reporting, 2026 | **B** | verified this round — named institutional experts on the record; expert assessment, not peer-reviewed findings |
| E46 | **Reported Jeddah example:** AI-based monitoring at a Jeddah desalination company reduced **power 7%**, cut **chemical use 15%**, and increased **production 8%** | Arab News / KAUST-sourced reporting, 2026 | **C** | verified this round only as *reported* — a single un-named company figure via press. Do **not** quote as our benchmark or as validated savings (forbidden claim #6) |
| E47 | **The forecast layer for this region is academically occupied.** "Earth Observation-Based Machine learning for operational forecasting of harmful algal blooms in the Arabian Gulf and Sea of Oman" (2026) is a regional EO/ML **operational** HAB-forecasting framework; our repo's `data/raw/gulf_oman/README.md` states the data box was "chosen to mirror the input set of" this paper | the 2026 paper; repo `data/raw/gulf_oman/README.md` | **A** (the paper) **/ D** (that it "occupies" our forecast layer) | verified this round — the paper is peer-reviewed; the occupancy conclusion is **our reasoning**. It is a reason to *consume* forecasts, **not** a licence to claim we forecast |
| E48 | **How SWA buys capital projects.** July 2026: SWA signed a landmark deal with US-based **Energy Recovery**, expected to contribute **SR137 million ($36.54M) to Saudi GDP by 2033** | Arab News, Sep 2026 | **B** (that the deal is reported) | verified this round as reported — evidence that SWA procures **capital projects** via large, named technology partnerships (i.e. **channel/distribution risk**). **SWA is the regulator and a capital-project client, not the buyer of operational software** — the buyers are the plant **operators/developers**, and **SWPC** tenders the PPP/IWP projects (a gate, not a buyer). The SR137M is a **projection**, not a verified outcome. Do not imply SWA/Energy Recovery endorsement (forbidden claim #9) |
| E49 | **2008–09 Gulf HAB scale (UNVERIFIED):** reports of **70+ plants driven offline**, losses **above $200,000 per plant per day**, and emergency water imports | HABGuardAI Substack, Jan 2026 (secondary/enthusiast) | **C — UNVERIFIED** | verified this round only as *circulated*; the source is a secondary enthusiast piece, **not** primary or a government record. **Must NOT appear on a slide without a primary source** (forbidden claim #10), and never paired with an ungraded savings figure |
| E50 | **The oxidant/ferrate route operates by lysis — supporting E39/E40, not contradicting them.** Alshahri et al. studied DAF + **liquid ferrate** (an oxidant) on algal organic matter (AOM) during bloom events in RO desalination — i.e. the oxidant path is a *lytic* AOM-mitigation strategy, consistent with the no-lysis default (E39) and its counter-limit (E40) | Alshahri et al. 2021, *Separation and Purification Technology* 256:117795 | **A** | verified this round — peer-reviewed journal; cited as **mechanism context**, not as a treatment we sell |
| E51 | **Our own measured asset (reproducible).** Copernicus CMEMS L3 multi-4 km daily chlorophyll-a for the Fujairah box (56.8–57.6°E, 24.8–25.6°N), 1998-01-01 → 2026-10-03: **6,714 valid days of 10,503 (63.9% coverage)**; bloom days >5 µg/L = **2.84% of observed days**, ~**3.13 events/year**, median event **1 day**; **every bloom day falls in Nov–Apr**, May–Oct records zero **at the >5 µg/L threshold**; record single-pixel max **63.1 µg/L (2003-03-06)**. Reproduce with `python3 data/scripts/bloom_event_stats.py` | Copernicus CMEMS L3 CHL (dataset); our extraction/computation | **A** (source dataset) **/ D** (our derived statistics) | verified this round — the dataset is authoritative; the statistics are **our own computation**, reproducible by the named script. A **measurable asset**, not a forecast |
| E52 | **Sensing hardware for SWRO monitoring is commercially occupied — we are not first.** **Spectromarine** sells optical water-quality sensing (chlorophyll α/β, phycocyanin, DOM, TOC, turbidity) with SCADA/PLC-historian integration and the positioning "decision enablement, not reporting", piloted 2023. Saudi Arabia runs its **own 35-buoy network across ~3,500 km** (E25) inside a satellite→drone→buoy→lab stack (E26). **What that means for P3:** we do not claim a novel sensor. The defensible P3 target is the **coverage gap** — plants and countries with no monitoring network — and P3 is sold as an *enabler for the prediction layer*, not as a standalone instrument. | Spectromarine (vendor, **C**); E25/E26 (state network, **B**) | **C** | added v4.6 with the P3 product line — states the limit before a judge does. **No sensor cost, margin or performance figure is held; P3 pricing is ESTIMATED and per-site.** |
| E53 | ~~Photo-based bloom identification (community / fisher reporting + image classification) — a design proposal, NOT built.~~ | ~~our design/integration reasoning~~ | ~~D~~ | **RETRACTED/RETIRED v4.9 — feature removed from the project (founder decision, 2026-10-13).** The photo-based bloom identification component is **no longer part of any product surface** (P5 deleted; ladder P0–P4); its spec and prior-art documents were deleted (git history preserves them). Entry number kept so cross-references resolve. **Do not cite or reinstate.** Forbidden claim **#16** stays in force: no working classifier exists and no accuracy figure of ours is measured. |
| E54 | ~~The fisher intake channel — how a photo travels from a boat at sea to the plant. A design proposal, NOT built.~~ | ~~our channel design~~ | ~~D~~ | **RETRACTED/RETIRED v4.9 — feature removed from the project (founder decision, 2026-10-13).** The fisher intake channel is **no longer part of any product surface**; its channel spec and prior-art documents were deleted (git history preserves them). Entry number kept so cross-references resolve. **Do not cite or reinstate.** Forbidden claim **#17** stays in force: no fishers are enrolled and no app is published. |
| E55 | **REPHY — the French national phytoplankton monitoring programme** (IFREMER), Atlantic/Channel + Mediterranean, **1987–2022, 592 stations**, species-level cell counts, a dedicated **harmful-indicator-species** parameter, chlorophyll a, temperature and salinity; open licence via SEANOE dataset 00361/47248. **Measured cadence: median gap between samples 14 days**; 167 stations carry 10+ years of monthly coverage; 26 stations exceed 400 sampling events. | SEANOE 00361/47248 (dataset); our extraction `data/scripts/build_rephy_extract.py` | **A** (the dataset) **/ D** (our cadence statistics) | verified by pulling the archive and re-deriving the statistics; 1,158,295 rows extracted. This is the European in-situ label source, and the first non-US one in the project. ⚠️ its dates are **DD/MM/YYYY** — see the method note in `case_studies/GLOBAL_INSITU_FEASIBILITY.md` §4. |
| E56 | **Cross-STATION learning works inside one monitoring programme.** Leave-one-station-out on REPHY (train on every station but one, test on the held-out station; site-relative monthly label; 85 held-out stations, 25,005 station-months, 5.1% bloom months): model **AUC 0.829** (median 0.845) versus a persistence null of **0.728**, beating persistence on **74 of 85** stations, mean gain +0.102. | our own computation, `data/scripts/global_monthly_transfer.py` | **D** | our derived result, reproducible by the named script. Says a pooled monthly risk screen is buildable; it is a *screen*, not an early warning. |
| E57 | **Cross-CONTINENT transfer is NOT demonstrated.** Train on Europe (REPHY chlorophyll) → test on North America (US WQP chlorophyll), one shared site-relative label: model **AUC 0.683** versus persistence **0.710** — the model **loses to the null**. The US side is data-limited: the national portal is broad but shallow (Florida 540,611 chlorophyll rows over 22,547 stations ≈ 24 samples/station), leaving only 6 stations with enough continuous monthly coverage (354 test station-months). | our own computation, `data/scripts/cross_continent_transfer.py`; WQP (US) for the test side | **D** | **negative and reported as such.** With 354 test rows the interval is wide, so the honest statement is "not demonstrated", not "disproved". Consistent in direction with the earlier no-label cross-site transfer (57.8% precision, `CASE_STUDY_CALIFORNIA.md` §4). |
| E58 | **Daily-resolution public in-situ bloom data exists only where a dedicated sensor network exists.** Measured across sources: SCCOOS pier **daily** (13 y); NERRS ~30 US reserves at **15-minute** resolution; FWC/FWRI Florida **near-daily in bloom season**; REPHY **fortnightly-to-monthly**; US WQP **irregular grab samples**. The Gulf has none. | source-by-source cadence measured in `case_studies/GLOBAL_INSITU_FEASIBILITY.md` §2; repository case studies | **D** (our measurement) over **A/B** sources | this is the constraint that answers "can we pool the world and predict": the **cadence** does not exist globally, and a 7-day warning cannot be built from a 14-day series. It re-states, with measurements, why the plant's own intake record is the load-bearing ask. |
| E59 | **Wind does not demonstrably add skill to a monthly bloom model.** Paired leave-one-station-out on the same 14 REPHY stations (≥80% wind coverage, 2015–2022 rows, CMEMS 10 m L4 wind reduced to monthly): without wind **AUC 0.771**, with wind **0.789** — **+0.018, 95% CI [−0.006, +0.041], includes zero**; wind helped on 8/14 stations. | our own computation, `data/scripts/rephy_wind_test.py` + `fetch_rephy_wind_cmems.sh`; CMEMS `cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H` | **D** | consistent in direction with the two earlier measurements (ERA5 wind degraded the California model; wind rejected in the Gulf work). Wind is context, not signal — it stays out of the feature set. |
| E60 | **Satellite-only bloom DETECTION fails at Tampa Bay even same-day, with no forecast required.** Satellite chlorophyll vs FWC *K. brevis* cell counts (1,515 matched days, 157 bloom days, 10.4% base rate): box-mean chl **AUC 0.651**, PR-AUC 0.197; box-max 0.607. Lagged (what a forecast has): 0.646 (1 d), 0.626 (3 d), **0.584** (7 d) — versus the in-situ model's **0.941** on the same site. Only **21%** of box pixels are valid on an average day. | our own computation, `data/raw/florida_tampa_hab/tb_oc_4km_multi.nc` + `tampa_daily_label.csv`; CMEMS ocean colour, FWC labels | **D** | consistent with the earlier Gulf satellite-only result (0.545 v 0.614 persistence, no skill). Satellites can see a large surface bloom; they cannot carry a detection product at plant scale. |
| E61 | **Bloom DIRECTION is not demonstrated, and the obvious test is a seasonal trap.** (a) Station arrival order at Tampa Bay tracks distance from the Gulf mouth with **r = +0.56** but **permutation p = 0.109** (9 stations) — suggestive, not significant. (b) Winds/currents projected on the onshore axis give p = 0.000 over all weeks, p = 0.007 restricted to Oct–Mar — but **within the same calendar month the effect is a coin flip (4/8 months for wind, 3/8 for current)** and the current anomaly is **1.2 cm/s ≈ 7.5 km/week**, ~5 weeks to cross a 40 km bay. | our own computation, `data/scripts/tampa_direction_test.py`; CMEMS currents `cmems_mod_glo_phy_my_0.083deg_P1D-m` + wind L4; FWC station network | **D** | the all-weeks comparison rediscovers the calendar because blooms are Oct–Feb. A direction product would need higher-frequency station data or a Lagrangian drift model with assimilated currents — and it is a different product from the onset warning. |

---

## 2. Forbidden claims (hard list — check the deck against this before every rehearsal)

1. ❌ Never claim a TEP sensor. Direct online TEP measurement does not reliably exist
   (salinity corrupts staining); we use **surrogates** and say so.
2. ❌ Never claim "zero TEP" or "removes all TEP." Bloom water already carries dissolved and
   colloidal TEP; coagulation captures only part of it.
3. ❌ Never claim membrane replacement will occur because of a bloom — the documented
   plant-level events show the loss was **production, chemicals and pretreatment overload**
   (E5, E28), with pretreatment clogging, not membrane failure, the recorded cause.
4. ❌ Never claim plant-scale physical treatment of bloom water. **We propose no device**
   (E15 is a scope rule, not an evidence claim). The method set is the plant's own levers.
5. ❌ Never claim a **day-level event-forecast accuracy** figure we cannot cite. Our own prediction is the **measured seasonal risk model** (reproducible, E51); the event forecast is a consumed input and its accuracy is not ours to quote. Stating the *seasonal* risk layer as our prediction is correct and required.
6. ❌ Never claim validated savings, %-removal or $ figures from a plant that has not given us
   data. Label SIMULATED / ESTIMATED, or do not show it.
7. ❌ Never claim the 0.4–0.8 mg Fe/L dose (E22) or the 45–60% TPR (E23).
8. ❌ Never claim a market size without a graded source.
9. ❌ Never claim regulatory approval or any implied endorsement (SWCC, SWA, universities) —
   we have introductions, not approvals.
10. ❌ Never state a number in a deck that does not appear in this ledger.
11. ❌ **Never claim the no-lysis rule removes the need for a toxin barrier or for toxin monitoring.**
    Lysis-avoidance retains toxins intracellularly so pretreatment removes them as particles (E39) —
    it does not remove, replace or downgrade the plant's toxin-control obligations. Any advice to
    suspend oxidant during a bloom must be accompanied by the toxin-barrier requirement, and the
    controller must never recommend against oxidant where a toxin-forming taxon is present without
    stating that requirement (guardrail **G-n**).
12. ❌ **Never imply the 35 smart buoys — or NCEC's monitoring stack — provide plant-intake
    forecasting.** They are **environmental/pollution monitoring** deployed by the National Center
    for Environmental Compliance (E25/E26), not intake instruments, and nothing located establishes
    that their data reaches SWCC/SWA intake or operations teams (E25, E27).
13. ❌ **Never imply NCEC environmental data is a forecasting input to SWCC operations.** Whether
    the environmental feed is plumbed into SWCC/SWA intake control is **not established** (E25,
    E27). Environmental monitoring existing is not the same as operator-side intake forecasting.
14. ❌ **Never state the "24–72 h AI intake-quality forecasting" claim as fact.** It rests on a
    single secondary industry article (E27, grade C) with no operator or primary confirmation; treat
    operator-side intake forecasting as **our inference (D)**, not a documented capability.
15. ❌ **Never claim the space is unoccupied — never claim our method-by-species selection or our
    cost-loss threshold is unsold, novel or without competition.** The adjacent space is **occupied** and the
    occupants must be named wherever the point is made: **SEAWATCH® (Fugro)** sells 7-day
    desalination intake-water forecasts and states pretreatment (DAF, chemical dosing) "can be
    activated before the event arrives — not as an emergency response" (vendor material, grade C);
    **Spectromarine** sells "predictive biofouling control for SWRO" with SCADA/PLC integration and
    "decision enablement, not reporting" (vendor, grade C); **Luhede et al. 2025** derives the same
    act/wait cost threshold for a shellfish fishery (grade A); the **2026 Arabian Gulf/Sea of Oman
    EO/ML paper** occupies the regional forecast layer (grade A/B); **HABGuardAI** claims 2-week
    desalination-intake prediction (grade C/X). The only surviving claim is a **DOMAIN TRANSFER
    (grade D)** — applying cost-loss decision theory at an SWRO intake with a no-lysis-constrained
    response menu — and it is **not a moat**, because an incumbent can add it in a sprint (E21, C18).
16. ❌ **Never claim we have a working bloom classifier.** No image model exists — the
    **photo-based bloom identification** component is a **design proposal, NOT built** (E53).
    **Never quote an accuracy figure we have not measured**, and **never present a photo taxon
    call as a laboratory confirmation.** Any classifier performance figure belongs to whoever
    published it, with their grade (the prior-art catalogue was removed with the feature
    in v4.9); a photo taxon call is an **unvalidated
    observation**. It is also never a substitute for the plant's toxin monitoring or its lab
    confirmation (E53).
17. ❌ **Never claim fishers identify taxa reliably, and never claim we have enrolled fishers or
    published an app.** The fisher intake channel is a **design proposal, NOT built** — no
    fishers are enrolled, no bot/app is published, no shore-station agreement exists (E54).
    **Never present a fisher photo as a laboratory confirmation** — the fisher is validated at
    **where and when, not at what**: no located study validates taxon identification from a
    fisher's field photograph, and the channel pattern is **occupied** (EPA bloomWatch, Bloomin'
    Algae, CyanoTRACKER, Mote CSIC, FishGIS — named, not claimed as novel). Only the SWRO-intake
    integration is ours, grade **D**; the automated taxon call remains unvalidated (E53,
    forbidden claim #16).

---

## 3. Corrections ledger (what v4 fixed from v3)

| v3 claim | v4 disposition |
|---|---|
| Membrane replacement as the flagship cost | **Demoted to second-order risk** — the documented plant-level events (E5, E28) are production and pretreatment events, not membrane events |
| 0.4–0.8 mg Fe/L Evides dose | **Retracted** (E22); use verified 1–4 mg Fe/L buffer-tank figure and the in-line fix (E11) |
| TPR 45–60% forecast accuracy | **Retracted** (E23); forecast skill stated qualitatively (E13) |
| Gulf TEP evidence "thin/absent" | **Closed** (E4, E12) — Red Sea SWRO + Jeddah intake data found |
| TEP dominance in Gulf SWRO unproven | **Partially closed**: pilot-level Red Sea evidence exists; plant-level Saudi time series still missing (open) |

---

## 4. Corrections ledger v4 → v4.1 (Oct 11, 2026)

The "gap we fill" claim was **wrong** and is corrected here.

| v4 claim | v4.1 disposition |
|---|---|
| "Bloom forecasts exist and are free, but nobody sells *what this bloom will cost you*" — implying prediction is the missing piece | **Corrected — and the correction itself was re-scoped in v4.3.** Prediction is *not ours to sell*: Saudi Arabia runs **35 smart buoys** across ~3,500 km of coast (E25) — but these are **NCEC environmental/pollution monitoring, not intake instruments**, and whether their data reaches SWCC/SWA intake teams is **not established**. The "SWCC, ACWA Power and TAQA run AI intake models predicting blooms 24–72 h ahead" claim (E27) rests on a **single secondary source (grade C)** and must **not** be stated as fact (forbidden claim #14). Do not pitch prediction as novel; equally, do not assert an operator-side forecast we have not verified. |
| "The gap is bloom→cost translation with a response loop" (E21, grade X) | **RETRACTED v4.4 — the "unoccupied space" premise was falsified by a prior-art check.** The adjacent space is occupied and the occupants must be named: **SEAWATCH® (Fugro)** forecasts desalination intake water quality 7 days out and pre-positions DAF/dosing; **Spectromarine** sells predictive SWRO biofouling control with SCADA integration and "decision enablement"; **Luhede et al. 2025** derives the identical act/wait cost threshold for a fishery (grade A). What survives is only a **domain transfer (grade D)** — cost-loss decision theory applied at an SWRO intake with a no-lysis-constrained response menu — and it is **not a moat** (an incumbent can add it in a sprint). See E21, §7 C18. |
| Physical treatment ruled out wholesale (E15) | **Kept as a scope rule.** No physical treatment option is offered and no device is proposed (E15, restated v4.4 as a design decision rather than an evidence claim). |
| Saudi market framed as "no monitoring" | **Corrected.** Saudi monitoring is mature (E25/E26); our buyer already has the data we would consume. This *helps* the sale (data exists) and *raises the bar* (they are not naive). Note the v4.3 scope limit: E25/E26 are **environmental** monitoring; the intake linkage is not established. |

> ⚠️ **Superseded in v4.3 (§6, C15).** The first two rows above leaned on E25/E27 as if Saudi HAB
> **forecasting reaches plant operators**. It does not follow: the 35 buoys are NCEC *environmental*
> monitoring (E25), and the "24–72 h AI intake models" claim is unverified (E27). The operative
> point — *prediction is not ours to sell* — survives; the premise that operators already receive
> intake forecasts does not.

---

## 5. Corrections ledger v4.1 → v4.2 (Oct 12, 2026)

A **hostile-review round** was run deliberately to falsify the project (`../critique/CRITIC_1…5`).
Five independent critics scored it 2–6.5/10 on their own dimension. These four defects were found
and are fixed here; the fifth is not fixable by writing.

| # | Defect found by review | v4.2 disposition |
|---|---|---|
| C9 | **Grade inflation.** Guide-sourced entries were graded **A**, but this ledger's own definition of A is "peer-reviewed/primary". The IOC/UNESCO–IDA Guide is a consensus manual, and E31 is secondary even within it. | **Regraded E30–E36: A → B** (E34 B/A → B). They remain *high-authority* B — the sector's reference manual — but the grader must not flatter its own sources. E29 (Missimer 2013, *Desalination*) stays **A**: genuinely peer-reviewed. |
| C10 | **The no-lysis rule was argued as fouling control only.** Critic 3 (utility risk) called this the single blocker to a signature: at a toxin-forming bloom we would be advising against the oxidant that is also a barrier-control lever, with the public-health side of the trade-off absent from every reviewed document. | **E39 added, and it is not a nuance — the guide is explicit in three places.** "Chlorine … may result in the lysis of algal cells and release of AOM … that can promote biofouling **or release of intracellular toxins. Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**" (Ch. 6 §6.2, p. 200) · "…reduce downstream fouling **and retain toxins intracellularly**" (Ch. 6 §6.6, p. 199) · "This allows **intracellular toxin removal upstream of the RO step** and thus less dependence on this process as a sole toxin removal mechanism" (Ch. 8 §8.3, p. 228). **The objection was answered by our own source and we had not written it down.** |
| C11 | **The counter-side was unstated**, which would have been over-correction in the other direction. | **E40 added:** oxidants *do* degrade some toxins — ozonation significantly reduced (did not eliminate) brevetoxin, and distribution chlorination adds a barrier for e.g. saxitoxin. Therefore no-lysis is the better **default**, not a toxin-control strategy. Forbidden-claim **#11** and guardrail **G-n** now enforce this. |
| C12 | **A hard-coded, undocumented number reached the UI.** `forecast.ts` set `cHitSar = 531,894`, which appears nowhere in the docs; only the *delta* (250,000) and `C_mit` (281,894) were documented. Critic 5 called it a contradiction of `FCI_MODEL.md` — **that part was overstated** (it is arithmetic-consistent), but the number was genuinely undocumented. | **Derivation now explicit in both places:** `C_hit = C_mit (281,894, FCI_MODEL §6 WATCH-time row) + the documented delta (250,000) = 531,894`. Documented in `FCI_MODEL.md` §6b and derived in code. |

**Not fixed by writing, and must not be presented as fixed:**

| # | Open defect | Honest status |
|---|---|---|
| C13 | **The modelled-number problem.** `p* ≈ 9%` is 250,000 ÷ 25,000 — both chosen. Critic 5's sensitivity test: a 2× error on both swings `p*` from **2.4% to 28.6%**, which *reverses* the headline claim whenever R < ~3. | **Cannot be closed by any edit.** It closes only with one plant's false-alarm and hit records. Until then every threshold is a **modelled default**, and the sensitivity must be shown wherever the threshold is shown — not just the point estimate. |
| C14 | **The claim was broader than the capable artefact.** Critic 1: the controller optimises a quantity it cannot measure, cannot control with its offered levers, and cannot verify. | **Capability scope narrowed** (see `../problem/PROBLEM_STATEMENT.md`): the product sells **response timing and avoided production loss**, not fouling control. Claim wording corrected across the doc set. |

---

## 6. Corrections ledger v4.2 → v4.3 (Oct 12, 2026)

A second research pass extended the ledger (**E41–E51**) and fixed one mis-framing.

| # | Defect found | v4.3 disposition |
|---|---|---|
| C15 | **Mis-framing: inferred operator-side forecasting was presented as documented.** E25 and E27 were worded so that Saudi Arabia's monitoring (35 buoys) and the "24–72 h AI intake models" implied **HAB forecasting that reaches plant operators**. The buoys are **NCEC environmental/pollution monitoring**, not intake instruments, and no located source establishes that NCEC data reaches SWCC/SWA intake teams; the 24–72 h model claim is a single secondary source. | **E25 re-scoped** (NCEC environmental monitoring; intake linkage not established) and **E27 split** into (a) documented vs (b) our inference; E26 given a matching scope note. Forbidden claims **#12–#14** added, and §4 flagged as superseded. The *conclusion* is unchanged — prediction is not ours to sell — but it no longer rests on an unproven premise. |
| C16 | **Operator-side picture was thin.** The ledger had little on what incumbent plants actually own and do, or how the buyer procures. | **E41–E51 added:** SWCC's installed DAF + dual-media filtration (E41) and the **DAF-bypass default** (E42); the 2008–09 adoption driver and the sector's own "intelligent monitoring and prediction of HABs" direction (E43); SWA's own AI strategy (E44); KAUST's adoption-maturity assessment and named obstacles (E45), with the reported Jeddah 7/15/8 example graded **C** (E46); the 2026 regional EO/ML operational-forecasting paper (E47); how SWA buys (E48); the unverified 2008–09 scale figure (E49); the ferrate/oxidant mechanism paper (E50); and our own measured Fujairah chlorophyll record (E51). |
| C17 | **Grade discipline re-checked** (a prior audit, C9, found a consensus manual graded A). | Grades assigned strictly: peer-reviewed journal articles and reviews → **A** (E41, E43, E50); IDA/IWA technical and institutional/press sources → **B** (E42, E44–E45, E48); a single reported company figure and a secondary enthusiast piece → **C** (E46, E49); our inference and our own derived statistics → **D** (E27b, the E47 occupancy conclusion, the E51 stats). **No news article is graded A.** |

**Scope note (unchanged, re-affirmed):** the product sells **response timing and avoided production
loss**, not fouling control (C14). E41/E42 document that the incumbent already owns bloom-grade
pretreatment and **bypasses it by default** — evidence for a **response-timing** decision layer,
not for a new physical device.

---

## 7. Corrections ledger v4.3 → v4.4 (Oct 12, 2026)

A targeted prior-art check **falsified** the project's surviving novelty claims.
Every such claim is retracted, the occupants are named, and the residual is downgraded to a domain
transfer.

| # | Defect found | v4.4 disposition |
|---|---|---|
| C18 | **The competitor search failed, and the docs kept asserting its negative result as a novelty claim.** E21 (which asserted that nothing sold bloom→fouling-cost translation and that our search found nothing, grade X) and every document that echoed it were **falsified by a prior-art check on 2026-10-12**: **SEAWATCH® (Fugro)** sells 7-day desalination intake-water forecasts and pre-positions DAF/dosing ("can be activated before the event arrives"), with a live Jan-2025 Middle East desalination case study; **Spectromarine** sells "predictive biofouling control for SWRO" with SCADA integration and "decision enablement, not reporting"; **Luhede et al. 2025** (*J. Environ. Manage.* 373:123288) derives the same act/wait cost threshold (implied c/d ≈ 10%) for a shellfish fishery; the **2026 EO/ML paper** owns the regional forecast layer; **HABGuardAI** claims 2-week desalination prediction. | **E21 retracted** — entry number kept, marked **RETRACTED v4.4** with the named prior art — and **§4's E21 row corrected**. The project's differentiation is now **only a DOMAIN TRANSFER (grade D)**: applying cost-loss decision theory at an SWRO intake with a no-lysis-constrained response menu, and it is **explicitly not a moat** (an incumbent can add it in a sprint). Forbidden claim **#15** added. *Honest limit, so this is not over-corrected into a false negative:* SEAWATCH is a forecasting/alerting product and does **not** publicly derive an act/wait economic threshold from cost, and no located source publishes that threshold **at a desalination intake** — a real but narrow gap, which is a **domain transfer, not an invention**. |

---

## 8. Corrections ledger v4.4 → v4.5 (de-foreignisation)

Foreign, single-country material was removed from all project materials and the problem evidence
re-anchored on the regional record. **No finding was deleted.**

| # | Defect found | v4.5 disposition |
|---|---|---|
| C19 | **A foreign single-country event was the emotional anchor and the evidence for the "it was not the membranes" argument, and a foreign plant was named in the strongest A-grade evidence row.** For a Saudi judging panel, incubator and utility, anchoring the pitch on a foreign case study is a credibility and acceptance risk, independent of the evidence's quality. | **Re-anchored, without deleting evidence.** The opening shock is now **E28 — Shuqaiq (Saudi Red Sea, Aug 2021)**: RO production suspended, ~28% of total daily production lost, pumping to Asir/Jazan cut 30%, cause documented as pretreatment clogging and unacceptable feedwater quality (high SDI) — a *Saudi* production-loss event, and a **stronger** anchor for a Saudi panel. It is supported by **E5 — 2008–09 Arabian Gulf** (*C. polykrikoides*, weeks–months of shutdowns, >650 t fish deaths). The "it was not the membranes" argument is re-anchored on Shuqaiq's documented cause plus **E2's** measured ~90% chlorophyll/SDI vs ~30% TEP removal. The foreign event's rows (**E6/E7/E8**) are **retired**. |
| C19a | **Site-naming in E2.** The full-scale TEP study's site was named, which imports a foreign national context into judge-facing material. | **The finding is kept and the peer-reviewed citation is retained.** The site is now described generically — *"a full-scale 300,000 m³/d Mediterranean SWRO plant, reported in the peer-reviewed literature"* — across every surface, **including this ledger**, so that no named foreign site survives anywhere in the project. The bibliographic citation (Berman et al., *Desal. Water Treat.*) and the 300,000 m³/d figure are preserved, so the study remains independently checkable. **This is the flagged decision: if the founder prefers the named site retained in this internal ledger only, it can be restored here — but it would then be the sole survivor in the project.** |

> **Evidence lost in this sweep, stated plainly.** The foreign event also supplied (a) a
> membrane-stockpile figure that the project had already demoted to a non-claim, and (b) a
> published-unpublished government algicide action used as a "paradigm we reject" illustration.
> Neither is load-bearing: **(a)** no project claim depended on the stockpile figure — the
> "it was not the membranes" argument now rests on Shuqaiq's documented cause (E28) and the
> TEP gap (E2); **(b)** the no-lysis rule stands on the guide's own consensus (E30) and its
> public-health justification (E39), so removing the algicide illustration removes no argument.

---

## New entries — 2026-10-17 (California improvement study)

| ID | Claim | Evidence | Source | Grade | Note |
|---|---|---|---|---|---|
| E62 | **The California numbers can be genuinely improved by multi-site pooling with scale-invariant features.** Training on four SCCOOS piers (Newport, Santa Monica, Scripps, Stearns; 9,647 pooled train rows vs 3,225) with every chlorophyll feature expressed in units of that site-month's own p90: holdout AUC **0.8987 → 0.9560**, dAUC **+0.0574, 95% CI [+0.0291, +0.0879]** (excludes zero); PR-AUC 0.7031 → **0.8062**. Confirmed by inner blocked CV on train only (0.8343 → 0.9048) and independently under a per-site labelling (0.8360 → 0.9190, CI [+0.0470,+0.1225]). Parity was established first: the champion arm reproduced 0.8987 / PR 0.7031 / P .738 / R .615 / 78 positives / 10-of-10 majors / 12-of-12 periods exactly. | our computation, `data/scripts/california_improve.py` + `california_pooled_final.py` | **B** | Wins on the holdout AND the pre-holdout inner CV, under both labellings — that agreement is the evidence. NOT shipped: changing train_champion.py + model.json + docs is a deliberate decision, left as a proposal. |
| E63 | **The feature family that looks best on the holdout alone is rejected by the paired inner CV — a contradiction, not an improvement.** Long-memory features (multi-scale z-scores, 180/365-day peak memory, days-since-bloom, decline-from-peak, acceleration, volatility) scored holdout dAUC **+0.0269 [+0.0099,+0.0455]**, while the paired inner CV on identical rows scored **-0.0246 [-0.0381,-0.0112]**. Same magnitude, opposite direction, both CIs excluding zero. | our computation, `california_improve.py` (PAIRED A vs B line) | **D** | The clearest demonstration in this project of why one window is an anecdote. Family rejected. |
| E64 | **A lookahead leak was present in the seasonal-anomaly feature and is now fixed.** `chl_anom_seas` subtracted a monthly mean computed over the whole series (train + holdout), so holdout values informed a holdout feature. Now computed from the train portion only. Fixing it did not change the E63 verdict. | our computation, `california_improve.py` | **D** | Recorded because a leak that is fixed silently is a leak that comes back. |
| E65 | **At the same 0.09 cost-loss operating point the pooled model gives up nothing in precision and gains 14 points of recall.** Champion P .738 / R .615 (65 alerts) vs pooled-calibrated P **.728** / R **.756** (81 alerts), after a Platt map fitted on train out-of-fold predictions only (monotone, so AUC is unchanged at 0.9560). Event claims are already saturated: both models score 10-of-10 majors, 2-of-2 medium, 12-of-12 periods; median lead 10 d (champion) vs 9 d (pooled), range 2-30 vs 3-30. | our computation, `california_pooled_final.py` | **B** | The gain is in ranking quality and recall, NOT in the headline event count. A deck claiming more majors caught from this change would misreport it. |
| E66 | **Forecastability is gated by lag-1 autocorrelation, and that is the whole reason the intake record predicts while daily coastal satellite chlorophyll does not.** Measured on the daily series: Newport pier in-situ chl **0.830**; Tampa satellite box-mean chl (4 km) **0.311** with a mean valid-pixel fraction of **21.2%**, and its day-to-day change sd (**5.635**) EXCEEDS the series sd (**4.844**) - noise-dominated by construction. Consistent with the earlier Saudi result (satellite 0.24 vs pier 0.83). A 7-day-ahead warning extrapolates the series' own memory, so it requires an autocorrelated series; satellite coastal chl at daily resolution does not provide one, because the day-to-day variation is dominated by cloud, glint, algorithm failure and patches drifting through the box rather than by the bloom. | our computation, `newport_daily.csv` + `tb_oc_4km_multi.nc`; consistent with `CASE_STUDY_SAUDI_GULF.md` | **B** | This is the *mechanism* behind E56/E60 - satellite is defeated by its own noise, not by geography. Also the reason to record cadence and valid_frac in the schema. |
| E67 | **Spatial deep learning works on HAB imagery — and its value is gap-filling, not beating a threshold.** Gulf of Oman CMEMS ocean colour (19x19 px, 10,503 days 1998-2026, CHL + 7 functional types; 45-48% of pixels valid). U-Net bloom mapping: with COMPLETE input Dice 0.9425 vs threshold 1.0000 (perfect by construction, since the label IS the threshold); with **50% of pixels masked — the real condition — Dice 0.8714, AUC 0.9964, IoU 0.7722 vs threshold 0.6675 / 0.7505 / 0.5010**, i.e. **+0.204 Dice**. ConvLSTM next-map, 1,141 held-out days: RMSE 0.1670 vs persistence 0.1781, **skill +0.1209**, correlation 0.9100 vs 0.8980, bloom-patch IoU 0.415 — but **top-decile (bloom-extreme) RMSE 0.3545 vs persistence 0.3396, so it loses exactly where a warning system needs it**. | our computation, `machine learning/deep learning/` | **C** | Labels are threshold-derived from the same imagery, so no mapping metric can exceed the threshold; 19x19 is a demonstration scale, not a mapping product; no Gulf in-situ validation. Tabular DL side-note from the same session: an MLP on the 22 champion features scored holdout 0.9403 vs pooled tabular 0.9452 (delta -0.0050, CI includes zero) — no gain, consistent with E62's finding that the gain came from pooling data, not from the model. |
