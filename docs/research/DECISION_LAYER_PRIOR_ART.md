# Decision Layer — Prior-Art & Novelty Check

**Subject:** the project's core economic decision rule —
`EV(act) = (1−p)·C_fa + p·C_mit`  vs  `EV(wait) = p·C_hit`
⇒ **ACT when `p > p* = C_fa / (C_fa + (C_hit − C_mit))`**, equivalently `p* = 1/(1+R)` with `R = (C_hit − C_mit)/C_fa`.
Worked defaults: `C_fa = 25,000 SAR`, `C_hit − C_mit = 250,000 SAR` ⇒ `R = 10`, `p* ≈ 9.1%`.

**Validity condition — state this whenever the threshold is quoted.** `R` is a *ratio*, so an equal
error in both costs cancels; what matters is whether the ratio holds. The "act at ~10%" headline
therefore holds **only while R ≥ 9**. At `R = 2.5` the same rule returns **WAIT** on a 10% signal
(`p* = 28.6%`). Every figure on this page is **MODELLED**, not measured — no plant data exists to
calibrate `R`. The layer remains **advisory** (human-in-the-loop) and does not control the fouling load.

**Question asked:** not whether the maths is standard (it plainly is), but whether *this specific application* — using a bloom forecast probability to decide act-now vs wait at a **desalination intake**, trading false-alarm cost against shutdown/production-loss cost — has already been published, deployed, or productised.

**Scope of the search:** web discovery + direct page reads; desalination-specific scholarly, vendor, and institutional sources; environmental/water-utility analogue frameworks; meteorology decision-theory literature; commercial vendors. Grade key: **A** peer-reviewed/primary · **B** credible institutional · **C** industry/vendor/secondary · **D** our reasoning · **X** unverified. Grading is deliberately strict — a consensus manual is **B**, not A.

---

## 1. VERDICT

> **PARTIALLY OCCUPIED.** The *decision-theoretic form* and the *HAB-forecast → act/wait* pattern are both already published — but for **shellfish fisheries and aquaculture**, not desalination. No paper, product, or deployed system was found that computes an explicit act/wait economic threshold for a **desalination intake**. So the desalination-specific slice is *apparently open*, while everything above it is occupied.

**Confidence:** moderate-to-high (≈75%) that no desalination-intake act/wait economic-threshold publication or product exists in the indexed English-language literature and vendor material I could reach.

**What would change it (to OCCUPIED):**
- A paywalled desalination operations paper (e.g. *Desalination*, *Water Research*, *Journal of Membrane Science*) that derives a probability threshold from cost — I could only reach abstracts for several of these.
- An IDA/EDA/IDAWC conference paper or a vendor's private methodology (SEAWATCH, Spectromarine) that internally converts forecast probability into an economic act/wait trigger behind the marketing.
- A non-English source (the target market is Arabic/French/German-speaking; Gulf operators publish in Arabic and the Chinese literature is large).
- A patent filing (see §6).

**The strategic problem this creates (state it plainly):** the only thing separating the project's rule from Luhede et al. 2024 is *which asset is being protected* — a shellfish farm vs a desalination intake. That is a **domain transfer of a standard method**, not an invention. The project must not sell it as a novel rule; at most it can claim the *transfer*, and only with the caveat below.

---

## 2. WHAT IS CERTAINLY NOT NOVEL (do not claim these)

State these plainly in every doc; they are the guardrails against overclaiming:

1. **The expected-value arithmetic is textbook.** Two-action decision under uncertainty with a payoff matrix is standard decision analysis. Nothing about `EV(act) vs EV(wait)` is new. — **A** (textbook).
2. **The probability threshold `p* = C/L` is the "cost-loss ratio", established in meteorology since Ångström (1922) and formalised in forecast-verification literature** (Murphy et al. 1990; Richardson 2000; Katz & Murphy). The general re-labelling here (`p* = 1/(1+R)`) is algebraically the same object with a different cost bookkeeping (a distinct hit-cost and false-alarm cost rather than a single protection cost). — **A**.
3. **Bayesian decision theory + value-of-information for environmental decisions is a mature field**, including for HABs specifically (§3, rows 4–8). — **A**.
4. **Tiered "act at a trigger level" frameworks for algal risk in water supplies already exist and are near-universal** (WHO Alert Levels Framework; national cyanobacteria incident-management frameworks). These trigger on **biomass/toxin concentrations**, *not* on an economic cost ratio — but the *concept of a threshold that triggers a graded management action* is firmly established and predates this project by decades. — **A/B**.

**Therefore the project may NOT claim novelty on:** expected-value decision theory; the cost-loss ratio; "a probability threshold for action"; "a graded/alert-level response to bloom risk"; or "using a forecast to decide whether to act". All occupied.

---

## 3. PRIOR-ART TABLE

| # | Source | What it does | Probabilistic forecast? | Explicit act/wait **cost** threshold? | Desalination? | Academic / Commercial | Grade | Link |
|---|--------|--------------|:---:|:---:|:---:|---|---|---|
| 1 | Cost-loss model (Ångström 1922; Murphy et al. 1990; Richardson 2000; Katz & Murphy) | Threshold `p* = C/L` above which preventive action is worth taking | Yes | **Yes** (the origin of the form) | No | Academic | **A** | https://en.wikipedia.org/wiki/Cost-loss_model |
| 2 | **Luhede et al. 2024**, *J. Environmental Management* — "The value of information in predicting harmful algal blooms" | HAB prediction + two-action decision (act vs business-as-usual) for German North Sea **shellfish**; payoff matrix; Type I/II errors | **Yes** | **Yes** — implied `p* = C/L = 3/30 = 10%` (strikingly close to the project's 9.1%) | **No** (fishery) | Academic | **A** | https://epic.awi.de/id/eprint/59810/1/1-s2.0-S0301479724032742-main.pdf |
| 3 | **Bouma et al. 2009/2011**, "The value of information for water quality management in the North Sea" / "…marine water quality management" | Bayesian decision theory, HAB case study; decide whether to **relocate mussel nets** (act) or not (wait); payoff matrix incl. false-alarm cost | **Yes** | **Yes** (two-action threshold; type-II/false-alarm error assumed 10%) | **No** (fishery) | Academic | **A** | https://research.vu.nl/en/publications/assessing-the-value-of-information-for-water-quality-management-i/ |
| 4 | **Jin & Hoagland 2008**, *Harmful Algae* — "The value of HAB predictions to the nearshore commercial shellfish fishery, Gulf of Maine" | Framework for the value of HAB predictions; private + public response | Yes | Yes (value-of-information) | No | Academic | **A** | https://darchive.mblwhoilibrary.org/… |
| 5 | **NOAA PNW HAB Bulletin VOI study** | "Value of harmful algal bloom forecasts in the Pacific Northwest"; explicit **false-alarm cost** β, event frequency, forecast precision; act/wait response | Yes | **Yes** | No | Academic + NOAA | **A/B** | https://coastalscience.noaa.gov/project/value-of-the-pacific-northwest-hab-forecast/ |
| 6 | **Frontiers 2022** — "What's It Worth? …Early Warnings of Cyanobacterial HABs …Kansas Reservoirs" | Value-of-information of a cyanoHAB early-warning system for reservoir management | Yes | Value-of-information (not a plant act/wait trigger) | No | Academic | **A** | https://www.frontiersin.org/journals/environmental-science/articles/10.3389/fenvs.2022.805165/full |
| 7 | **WHO** *Guidelines for Drinking-water Quality* Table 11.2 + *Toxic Cyanobacteria in Water* 2nd ed. (2021) + WHO technical brief (2024) | **Alert Levels Framework (ALF)** — tiered triggers (Vigilance / AL1 / AL2) with graduated management responses, inc. "switch offtake depth / temporarily cease abstraction" | Underlying source water can be forecast-informed, but triggers are **concentration**-based | **No** — thresholds are health-based biomass/toxin values, **not** a cost ratio | Freshwater drinking water (analogue) | Institutional (WHO) | **B** (consensus guide, not primary research) | https://www.ncbi.nlm.nih.gov/books/NBK579445/table/ch11.tab2/ |
| 8 | **WRC / South Africa — Cyanobacterial Incident Management Frameworks** (Burch 1993 lineage) | Three/four alert levels on cell counts → operational actions (alter offtake depth, PAC, etc.) | No (cell-count triggers) | No (concentration-based) | Freshwater drinking water | Institutional | **B** | https://www.wrc.org.za/wp-content/uploads/mdocs/WaterSA_2007_04_2121.pdf |
| 9 | **IOC/UNESCO–IDA Guide No. 78 (2017)**, *HABs and desalination* (incl. Dixon et al. Ch. 9) | Defines the industry response set (subsurface intake, DAF, GMF, UF/MF, containment) and monitoring guidance for SWRO | Mentions forecast only as guidance | **No** economic threshold | **Yes** (SWRO) | Institutional consensus manual | **B** | https://archimer.ifremer.fr/doc/00407/51837/52438.pdf |
| 10 | **"Fouling control in SWRO desalination during HABs" *Desalination* (2022)** | >110-plant review; proposes operational guidelines; names "intelligent monitoring and prediction of HABs" as a future direction | No (names prediction as future work) | **No** — "economic impact of HABs … has not been thoroughly evaluated" | **Yes** (SWRO) | Academic | **A** | https://www.sciencedirect.com/science/article/pii/S0011916422005495 |
| 11 | **IDA White Paper on HAB** (idrawater.org) | Overview of HAB risk + five design/response areas for desal; discusses technical/economic tradeoffs qualitatively | No | No (qualitative tradeoffs only) | **Yes** | Industry association | **C** | https://idrawater.org/wp-content/uploads/2025/01/IDA_White_Paper_HAB_rev.1.pdf |
| 12 | **"A model to predict HAB occurrence near desalination plants in the Red Sea" (2018)** | Early-warning prediction model (satellite + physicochemical) for a desalination plant | Yes (prediction) | No (prediction only, no economic trigger) | **Yes** | Academic | **A** | https://www.sciencedirect.com/science/article/pii/S1944398624159565 |
| 13 | **Carlsbad DSS digital twin** (hal.science / Cardiff) | Decision-support *for membrane restoration* — compares 12 policies on cost/downtime/risk; biofouling driven by seasonal algae blooms | Ensemble forecast of degradation | Economic comparison of maintenance **policies** — not an act/wait bloom trigger | **Yes** | Academic | **A** | https://hal.science/hal-03338641/document |
| 14 | **FROP model** (Springer 2022) — robust decision support for SWRO systems | Fuzzy robust optimisation for desalination management under uncertainty (cost/environmental) | Uncertainty, not bloom-specific | Robustness, not a bloom act/wait threshold | **Yes** | Academic | **A** | https://link.springer.com/article/10.1007/s11356-022-19390-w |
| 15 | **Spectromarine** product site + Mahmoud et al. 2026, *Front. Membr. Sci. Technol.* | Optical sensor (chl a/b, phycocyanin, DOM, TOC, turbidity) → SCADA/PLC alerts; paper computes ROI/NPV, "operational alarm thresholds … adjusted" on validation | Monitoring-derived risk; not probabilistic | **No** — concentration/operational alarm thresholds, not a cost ratio | **Yes** (SWRO) | **Vendor** (+ vendor-authored paper) | **C** (site) / **B/C** (paper; industry modelling) | https://spectromarine.com/ · https://www.frontiersin.org/journals/membrane-science-and-technology/articles/10.3389/frmst.2025.1619459/full |
| 16 | **SEAWATCH® (Fugro)** — desalination | 7-day forecasts of TSS/salinity/algae/oil; "safe / caution / warning" alerts; thresholds "set together with your operations team" | **Yes** (forecast) | **No** — operational thresholds, not cost-derived | **Yes** (SWRO) | **Commercial** | **C** | https://seawatch.ai/industries/desalination |
| 17 | **HABGuardAI** (Medium/Substack, N. Jain) | ML early-warning for HAB risk at desalination operations | Yes (prediction) | No | **Yes** | Independent / non-peer-reviewed | **C/X** (blog; unverified) | https://namanjain7.substack.com/p/habguardai-a-predictive-machine-learning |
| 18 | **Reynolds & Bauhm** (tomleengineering.co.uk) / **beta.co.id** red-tide contingency note | Engineering consultancy: DAF pretreatment + monitoring + "emergency response protocols"; contingency tiers triggered by cell counts (e.g. >10⁶/mL ⇒ emergency) | No | No — cell-count tiers | **Yes** | Industry/consulting | **C** | https://tomleengineering.co.uk/desalination-hab-response · https://beta.co.id/en/blog/red-tide-real-risk-a-desalination-contingency-plan-for-harmful-algal-blooms |

**Table read-out:** rows 2–6 each apply *a probability-driven act/wait economic threshold* to *a HAB forecast* — but to **fisheries/aquaculture**. Rows 7–8 apply *tiered triggers* to *drinking-water intakes* — but on **concentration, not cost**. Rows 9–18 are **desalination**-specific — but every one of them forecasts, monitors, alerts, or compares maintenance policies; **none derives an act/wait threshold from cost**. The intersection (desalination ∧ probabilistic forecast ∧ explicit cost-derived act/wait threshold) is **empty in everything I could reach.**

---

## 4. THE COMPETITOR SCAN

Three distinct product classes — keep them separate:

**(i) Monitoring / alerting** (measure then alarm)
- **Spectromarine (SM One)** — optical sensor suite (chl a/b, phycocyanin, DOM, TOC-relative, turbidity, temp; oil/salinity optional) feeding SCADA/PLC with real-time alerts. Marketing line "Decision enablement, not reporting" means *its data supports an operator decision*; the product itself is **measurement-first** (concentration thresholds), not an economic act/wait engine — **verified** on their site and in the accompanying economic paper (which computes ROI/NPV, not a decision rule). Patent pending. Note: Spectromarine is a **hardware sensor company** — outside this project's software-only boundary.
- **Reynolds & Bauhm / biofouling.co.uk** — monitoring + emergency response protocols, DAF engineering. Consultancy.
- Generally: NOAA / IOC observatory networks and lab monitoring — institutional, not commercial decision products.

**(ii) Forecasting** (predict then publish)
- **SEAWATCH® by Fugro** — 7-day TSS/salinity/algae/oil forecasts for desal intakes, safe/caution/warning alerts, thresholds co-set with the plant. **Forecasting + alerting; no cost threshold.** This is the closest commercial product to the project's *upstream* input, and it is the kind of service the project says it consumes rather than competes with.
- **HABGuardAI** — an ML early-warning concept (blog only, X-grade).
- **Satellite-based HAB prediction** (e.g. Red Sea desalination model; Copernicus/CMEMS stacks) — forecasting.
- **National/regional HAB early-warning systems** (NOAA PNW Bulletin, IOC EWS, Gulf buoy networks) — forecasting/alerting at national scale.

**(iii) Economic decision support with an explicit act/wait threshold**
- **None found in desalination.** No vendor or product computes a `p*` from the plant's own false-alarm vs hit cost.
- The only actors doing quantitative act/wait economic thresholds on HAB forecasts are the **fisheries/aquaculture value-of-information studies** (Bouma; Luhede; Jin & Hoagland; NOAA PNW). Those are *research*, not products, and they target shellfish.

**Net:** in the desalination commercial space, monitoring and forecasting are **crowded**; **economic decision support with a threshold appears to be empty.** That is the project's opening — and also a warning: an empty category can mean *unserved* or *not wanted*.

---

## 5. THE NARROWEST TRUE STATEMENT OF NOVELTY

If the project keeps a novelty claim, the **only** defensible wording is a *transfer* claim, not an invention claim. Suggested phrasing:

> "Expected-value decision theory and the cost-loss threshold are long established (meteorology; environmental value-of-information). What we did **not** find published or productised is their *application at an SWRO intake*: converting the plant's incoming bloom probability into an act-now-vs-wait trigger using that plant's own false-alarm cost and shutdown/production-loss cost. The rule is imported; the desalination-intake application appears unoccupied in the indexed literature and vendor material surveyed (date of search: see footer)."

Even this must carry the honest caveat: **it is a domain transfer of a standard method**, and the companion domain (shellfish) already runs the identical structure. Grading of the residual claim: **D** (our reasoning / our search's negative finding), not A.

**Stronger, safer differentiator (unchanged by this check):** the *method-selection* axis — choosing among the industry's five pretreatment responses by *species present* and pricing the choice in fouling-cost. That is a *different* claim from this decision rule and is not addressed by any source in §3. The act/wait threshold is thin; the species-aware response selection is where the project should place its novelty weight.

**Do NOT claim:** a novel probability threshold; a novel "act at ~10%" insight; novelty of the cost-loss ratio; novelty of alert-level frameworks; anything implying the project forecasts.

---

## 6. HOW TO VERIFY FURTHER (firm up the negative)

The negative is *plausible* but not *proven*; these would move the confidence and should be run before a go/no-go is final:

1. **Paywalled desalination journals — read full text, not abstracts.** *Desalination*, *Water Research*, *Journal of Membrane Science*, *Desalination and Water Treatment*, *Environmental Science & Technology*. Target: any paper beating "economic impact of HABs on SWRO has not been thoroughly evaluated" (Desalination 2022). Search terms: `"decision" AND "cost" AND "HAB" AND "intake"`; `"trigger" AND "pretreatment" AND "forecast" AND "cost"`.
2. **Conference proceedings:** IDA World Congress (IDAWC), EDS (European Desalination Society), AWWA Membrane Technology Conference, and the *HABs and desalination* workshop series. Much operational decision work lands in proceedings, not journals, and is poorly indexed.
3. **Patent search:** Google Patents / Espacenet / WIPO — `harmful algal bloom` + `desalination` + `decision`/`threshold`/`cost`. Also Spectromarine's "patent pending" filing (check what it actually claims — sensor, not method, is the likely scope).
4. **The two commercial players' private methodology:** SEAWATCH (Fugro) and Spectromarine. Their public material shows *forecasting/alerting*, but a sales conversation could reveal whether either internally converts probability → economic trigger. Absence in marketing ≠ absence in method.
5. **Grey literature:** ROPME, NCEC (Saudi National Center for Environmental Compliance), SWCC/ACWA Power/TAQA operational papers; Arabic-language sources; and the Middle East Desalination Research Center (MEDRC) report series.
6. **Google Scholar / Scopus citation chase:** forward citations of the Bouma and Hoagland VoI work — if anyone has *transferred* that method to desalination, it will cite them.
7. **Confirm the fisheries line is not already applied to desal by the same authors** (Luhede/Upmann group; Hoagland at WHOI) — a follow-up "desalination" application would be the most likely existing occupant.

---

## 7. NOTES ON EVIDENCE QUALITY

- Sources I could only reach as **abstracts** (full text paywalled): the *Desalination* 2022 review (No. 10); the Red Sea HAB-model paper (No. 12); FROP (No. 14); Jin & Hoagland (No. 4). Their grade reflects peer-review status, but the "no economic threshold" finding for each rests on the abstract + surrounding text, not a full read — flagged honestly.
- **Grade discipline applied:** the IOC/UNESCO–IDA Guide No. 78 and the WHO cyanobacteria guide are **B** (authoritative consensus manuals, not primary peer-reviewed research) — *deliberately not A*, given the project's prior grade-inflation finding. The Spectromarine site and IDA white paper are **C**. The HABGuardAI blog is **C/X**.
- **Search date:** 2026-10-12. The negative finding is a snapshot of what was reachable then.

---

*Prepared as an honest go/no-go input. An honest negative would have been as useful as a positive; the finding here is neither a clean novelty win nor a clean kill — the concept is occupied in an adjacent domain, and the project's remaining differentiator is thin. Weight novelty toward species-aware response selection, not the act/wait threshold.*
