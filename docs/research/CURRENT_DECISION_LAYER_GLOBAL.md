# The Global Decision Layer — How Bloom-Related Operational Decisions Are Actually Made

**Status:** research synthesis, 2026-10-13 · **Owner:** global decision-layer workstream · **Companion doc:** `DECISION_LAYER_PRIOR_ART.md` (prior-art & novelty check — read together; this doc goes deeper on operations, not further on novelty)
**Grade key:** A peer-reviewed/primary · B credible institutional · C industry/vendor/secondary · D our reasoning · X unverified. Grading is deliberately strict — a consensus manual is B, not A. Product-marketing claims are C unless documented in a technical source.

---

## BOTTOM-LINE VERDICT (up front)

> **Every deployed decision layer in the world runs on measured concentration, written thresholds, or expert judgement. None runs on cost.** Whether the asset is a freshwater reservoir (WHO green/amber/red; Australian Alert Level Frameworks), a SWRO intake (SDI/turbidity interlocks, three-tier contingency matrices), or a shellfish fishery (NSSP 80 µg/100 g closure law), the pattern is identical: a sensor or lab result crosses a **pre-set numeric trigger**, and a **named human or statutory authority** executes a **pre-written playbook** (increase sampling → adjust offtake/dosing → bring DAF online → pause RO feed / close the fishery). The only place an *economic* act/wait threshold exists is in **research** — the fisheries/aquaculture value-of-information literature (Luhede, Bouma, Jin & Hoagland, NOAA PNW) — where it is computed in papers, never in a control room. One commercial product (SEAWATCH) claims customers "activate pre-treatment before the event arrives," but the trigger is an operator-set caution/warning concentration threshold, not a cost-derived probability; the actuation is still human. **The empty cell is unchanged from the prior-art file:** a cost-priced act/wait decision layer priced against one specific intake's own false-alarm and production-loss costs. Nothing found here upgrades or narrows that conclusion.

**Confidence:** high for the structure of every non-Saudi regime surveyed (multiple independent primary/institutional sources agree); moderate for individual plant-level practice, which is partly private and incompletely documented (flagged per section).

---

## Q1. DESALINATION / WATER INTAKES — WHO DECIDES, AND ON WHAT?

### Q1.1 Freshwater / drinking-water utilities: the written SOP keyed on concentration

The dominant worldwide pattern is a **published, numeric, three-tier alert framework wired into a statutory or corporate response plan**, executed by the utility's own staff. There is no evidence of a cost term anywhere in these frameworks.

| Regime | Trigger (all concentration-based) | Action | Who acts | Grade |
|---|---|---|---|---|
| WHO Alert Levels Framework (drinking-water) | Vigilance → AL1 (0.3 mm³/L biovolume / 1 µg/L MC) → AL2 (4 mm³/L / 12 µg/L) | AL1: "attempt reduction by **changing abstraction depth**; if not possible, ascertain treatment sufficiently reduces cells/toxins". AL2: same "with stronger emphasis on treatment efficacy and microcystin monitoring" | Plant operators/managers following the framework decision tree | B (WHO consensus guide, *Toxic Cyanobacteria* 2nd ed. ch. 5 & 11) |
| NSW / Australian states (green/amber/red) | Green >500 cells/mL *M. aeruginosa*; Amber 5,000–50,000; Red >50,000 cells/mL or biovolume equivalents | Green: continue/increase routine sampling. Amber: "water supply authorities to **consider filtering with activated carbon**"; investigate causes. Red: "water supply authorities to **increase filtering with activated carbon as appropriate**"; media release; water supply "unsuitable for potable use … alternative supplies or prior treatment" | WaterNSW monitoring → Regional Algal Coordinating Committee issues alerts → local water authority executes | B (WaterNSW/council publications, Victorian Algal Management Framework) |
| WQRA "Very High alert" for potable raw water (Australia, 2010 lineage) | Cell/biovolume cut-offs roughly half the recreational red level | Higher-stringency potable actions (treatment upgrade, alternative supply) | Utility | B |
| US state HAB response plans for public water systems (WA DOH, NH DES model plan, Virginia toolkit, EPA Incident Action Checklist) | Cyano cell counts / toxin screening levels set per plan | Monitoring & response plan: increase sampling, toxin testing, treatment adjustment, public communication | Utility operator following a written HAB Plan | B (state guidance) |

Read-out: the green/amber/red ladder **does** translate to operational actions (activated carbon, abstraction-depth change, alternative supply), and every action is written into the plan **in advance** — this is a genuine "pre-arranged playbook" culture. But the trigger variable is always *cells / biovolume / chlorophyll / toxin*, and the decision-maker is always *the utility's named staff*. No threshold in any of these is derived from, or scaled to, the plant's own economic exposure.

### Q1.2 SWRO / seawater intakes: SDI and turbidity do the talking

For seawater plants the documented trigger set is process-parameter based, not biology-based:

- **Consultant contingency matrix (Beta Pramesti Asia, 2026)** — an explicit three-tier decision matrix for SWRO plants: *Low-level alert* (rising chlorophyll or SDI₁₅ > 3%/min) → increase backwash frequency, +~20% coagulant dose, closer monitoring. *Moderate bloom* (cells >10⁵/mL) → start KMnO₄ ~0.5 mg/L, **bring DAF online**, coagulant to ~1–2 mg/L Fe³⁺, begin ozone if installed, increase toxin sampling. *Severe bloom* (visible discoloration, cells >10⁶/mL) → pretreatment train at maximum, **"RO feed is paused if targets cannot be met (SDI ≥5 or turbidity >5 NTU after pretreatment)"**, switch to alternative source if feasible, notify regulators. — **C** (engineering-consultancy blog; internally sourced to peer-reviewed studies but not itself peer-reviewed).
- The 2008–09 Gulf *Cochlodinium* event is the canonical enforcement case: plants shut for months; one reported 100% RO membrane replacement. The industry response was *design* (add DAF/UF) and *lab-sampling tempo*, not a decision model — IOC/UNESCO–IDA Guide No. 78 codifies monitoring guidance and the response set without any economic trigger. — **A** (event outcome, multiple secondary confirmations) / **B** (Guide No. 78).
- **Spain (Marbella)** is documented as an *engineering* response: KMnO₄ dosing ~0.45–0.8 mg/L "greatly improved" performance during algal/organic episodes, at ~US$3–5 per 1,000 m³ extra cost — a post-hoc process fix, not a decision framework. — **C** (consultant compilation of ResearchGate-sourced case histories).
- Large-plant operational detail (Spain, Australia, Chile, California, Gulf) above the level of case fragments is largely **not in the public record**: individual plant SOPs and control-room practice are private. Nothing found contradicts the concentration-trigger pattern, but absence of documentation ≠ proof of uniform practice. — **X** (gap flagged honestly).

**Who decides at a threatened SWRO plant:** on the available evidence, the **control-room / operations team**, executing a written escalation matrix keyed on SDI, turbidity, chlorophyll and cell counts, with regulatory notification at the severe tier. There is no documented case of a plant throttling or shutting on a *cost-threshold* decision.

---

## Q2. THE SENSOR → ALARM → ACTION CHAIN — WHERE DOES THE DECISION LAYER SIT?

Three physically distinct layers exist in modern plants, and the bloom-relevant decision sits in the **first two only**:

1. **Automated control loop (PLC/SCADA interlock).** Documented generic practice: automatic backwash initiation when turbidity exceeds a threshold; high-turbidity/pressure/valve-failure interlocks; and, in the SWRO contingency pattern, "if SDI spikes, **RO feed pauses** until treated water meets specification" — a machine-executed protective trip on a measured parameter. SCADA alarm-philosophy guidance (Oregon DEQ guidance for treatment plants) treats alarm matrices as tools "to help operations staff stay aware of treatment performance and avoid treatment failures" — i.e., alarms exist to *prompt humans*, with a minority of hard interlocks acting automatically. — **B** (state guidance; the RO-feed trip is C-grade consultancy text consistent with common practice).
2. **Alarm matrix + written SOP (the human decision layer).** The overwhelming majority of bloom-relevant actions — start DAF, raise coagulant dose, start KMnO₄, change abstraction depth, switch on activated carbon, notify the regulator — are **human actions taken by operators following the tier matrix when an alarm or lab result crosses its level**. This is where the decision layer physically sits today: *a person executing a pre-written concentration-keyed playbook.*
3. **Economic act/wait control loop.** **Does not exist anywhere in the survey.** No deployed system — SCADA, alarm matrix, or vendor product — computes a false-alarm-cost vs production-loss trade-off to decide *whether* to act. The automated layer answers "is the parameter out of spec?" and acts protectively; it never answers "is acting now worth it given this plant's costs?" — **D** (our synthesis of the above; the negative finding, consistent with DECISION_LAYER_PRIOR_ART §4(iii)).

Crux answered: **all deployed systems stop at concentration-triggered alarms.** SEAWATCH's dashboard sample thresholds (caution 25 / warning 40 on its schematic) are set "together with your operations team" — i.e., operator-chosen concentrations, not cost-derived probabilities. Even its "activate pre-treatment before the event arrives" claim routes through a human receiving an email/SMS alert.

---

## Q3. THE FISHERIES / AQUACULTURE DECISION PROCESS

This is the domain where the cost-threshold *research* lives — and the domain where the deployed practice is the **least economic of all**, because closures are public-health statutes.

- **The trigger is law, not economics.** Under the US NSSP Model Ordinance, growing areas **must** close when PSP toxin ≥ 80 µg/100 g shellfish meat (ASP 2 mg domoic acid/100 g; DSP 0.16 mg OA eq/kg; NSP 20 MU/100 g; AZP 0.16 ppm). Washington State's implementing regulation (WAC 246-280-070) mandates closure at the same 80 µg level, reopening only after two consecutive samples below it. Alaska, Connecticut, Massachusetts and Canada (CSSP/CFIA: saxitoxin ≥80 µg/100 g, domoic acid ≥20 µg/g, OA ≥0.20 µg/g) run the identical structure. The decision-maker is a **statutory shellfish control authority**; the cost of a false closure to industry enters the NSSP guidance only as a qualitative instruction that reopening criteria "integrate public health, conservation, and economic considerations" — no numeric economic threshold exists in any of these instruments. — **B** (NSSP Guide; WAC; state contingency plans).
- **Two-tier closures exist but are still concentration-keyed.** Connecticut distinguishes *precautionary* closures (PSP 60–<80 µg, or positive rapid test) from *mandatory* closures (>80 µg) — the closest thing to a graded act/wait structure found anywhere, but the second axis is toxin concentration, not money. — **B**.
- **Forecast products inform; authorities decide.** The NOAA PNW HAB Bulletin "has proven beneficial to coastal shellfish managers by better informing decisions on sample collection, and harvest limits, openings, extensions, and closures" (NOAA repository). The decision remains the manager's, on measured toxin; the bulletin changes *where and when to sample*. — **A/B** (NOAA).
- **Value-of-information / cost-loss models in practice vs papers.** In practice: none found. The Jin/NOAA PNW VOI methodology explicitly works by "identifying a range of potential responses by public and private decision-makers and evaluating their economic consequences" — as a *research evaluation of what forecasts would be worth*, not as a tool handed to managers. Luhede 2024, Bouma et al., Jin & Hoagland are all papers computing what managers *should* do; no evidence any shellfish authority runs an explicit act/wait cost threshold. Manager behaviour is instead: closure law + toxin data + precautionary professional judgement (the WHOI monitoring literature explicitly notes experience-based, "non-quantitative" prediction by veteran program staff remains valuable and common). — **A** for the research; **D** for the negative practice finding (consistent search failure across program documents).

---

## Q4. THE COMMERCIAL PRODUCTS — WHAT THEY CLAIM CUSTOMERS DO, AND WHERE EACH STOPS

| Product | Claimed customer action when the alert fires | Trigger basis | Where the product STOPS | Grade |
|---|---|---|---|---|
| **SEAWATCH (Fugro)** | "Pre-treatment (DAF, chemical dosing) can be activated **before** the event arrives — not as an emergency response"; multi-plant operators "shift production to facilities with favourable incoming water conditions"; oil detected "requires full plant shutdown" | Caution/warning thresholds "set together with your operations team" on forecast parameters | **Alert + pre-arranged human playbook.** Delivers 7-day forecasts + email/SMS alerts; actuation is entirely the customer's operations team. Middle-East case study: "every forecasted event was actioned before it impacted operations" — actioned *by whom* is unstated but the product boundary is the dashboard/alerts. No cost threshold, no actuation. | C (vendor site + case study, read in full) |
| **Spectromarine (SM One)** | "Decision enablement, not reporting … supports controlled intervention before CIP escalation and membrane damage occur" | Concentration/operational alarm thresholds; vendor paper computes ROI/NPV of the *sensor*, and mentions "operational alarm thresholds … adjusted" on validation | **Sensing + SCADA integration.** Hardware sensor → structured data to SCADA/PLC + real-time alerts. The "decision" is the operator's. No decision layer sold. | C (vendor site) / B-C (vendor-authored Frontiers paper) |
| **DHI** | Generic DSS/forecasting for aquaculture & water quality; no specific published intake-playbook claim found in this pass | Model output / indicator levels | **Forecast/consultancy.** Stops at information delivery. | C |
| **HABGuardAI** | ML early-warning concept for desal HAB risk | Predicted risk | **Alert concept only** (blog; no deployment evidence). | C/X |
| **SCADA/PLC layer (generic)** | Interlocks: auto-backwash on turbidity; RO-feed pause on SDI/turbidity exceedance | Measured parameter vs fixed setpoint | **Actuation of protective trips only** — no economic reasoning, no response *selection*. | B/C |

Pattern: every product occupies **alert** or, at most, **alert + human playbook**. **Nobody sells the decision, and nobody (product-side) actuates a bloom response automatically.** Spectromarine's "decision enablement" phrasing confirms the industry's own framing: the products sell *inputs* to a decision someone else still makes.

---

## Q5. GAP SUMMARY

**What exists (exhaustively classified):**

- **(a) Concentration-triggered alarms + SOPs — everywhere.** WHO ALF, Australian/NSW/Victorian frameworks, US state HAB plans, NSSP/CFIA closure statutes, SWRO three-tier contingency matrices, SEAWATCH caution/warning levels, Spectromarine alarm thresholds, SCADA interlocks. Triggers: cells, biovolume, chl-a, toxin, SDI, turbidity. Actors: utility staff, control-room operators, statutory authorities.
- **(b) Expert judgement — everywhere, formally.** Reopening criteria that "integrate … economic considerations" qualitatively; precautionary closures on screening results; CFIA closing areas "based on previous knowledge of the risk" before standards are exceeded; WHOI-noted veteran-staff experience-based prediction; thresholds "set together with your operations team."
- **(c) Research cost-models, not deployed.** The full act/wait economic apparatus (cost-loss ratio, VoI, payoff matrices) exists only in the fisheries/aquaculture/meteorology literature and NOAA evaluation studies — computed about decisions, never inside them.

**What does NOT exist anywhere (the survey's negative):** an economic act/wait decision layer — a deployed or productised system that takes a bloom signal (measured or forecast) and converts it, using *that specific intake's own* false-alarm cost and production-loss/fouling cost, into an act-now-vs-wait call, whether for a desalination intake, a reservoir, or a fishery. Also absent: any product that performs *response selection* among the industry's five pretreatment responses. This replicates DECISION_LAYER_PRIOR_ART §1/§4 exactly; nothing here narrows or upgrades that finding.

---

## COMPARISON TABLE — ACTOR/PRODUCT × DECISION BASIS × ACTION SCOPE × DEPLOYED?

| Actor / product | Decision basis | Action scope | Deployed? | Grade |
|---|---|---|---|---|
| WHO Alert Levels Framework (drinking-water) | Concentration (biovolume/chl-a/toxin) | Playbook: change offtake depth, verify treatment | Yes (framework adopted by national regimes) | B |
| Australian state algal frameworks (NSW/Vic/WQRA) | Concentration (cells/biovolume) | Playbook: sampling ↑, activated carbon, alternative supply, warnings | Yes | B |
| US state PWS HAB response plans | Concentration/toxin screening | Playbook: sampling, treatment adjustment, comms | Yes | B |
| SWRO contingency matrices (consultant pattern) | Concentration + SDI/turbidity | Playbook: dosing ↑, DAF online, KMnO₄, RO-feed pause | Yes (industry practice pattern) | C |
| SCADA/PLC interlocks | Measured parameter vs fixed setpoint | Actuate (backwash, feed trip) — protective only | Yes | B/C |
| Control-room operators (all plants) | Alarm matrix + SOP + judgement | Select & actuate | Yes | B/C (practice inferred; plant SOPs private) |
| Shellfish authorities (NSSP/WAC/CSSP/state plans) | Measured toxin vs statutory level | Closure/embargo/reopen (mandated) | Yes | B |
| NOAA PNW HAB Bulletin | Forecast + measured toxin | Alert; informs *where/when to sample* | Yes | A/B |
| Luhede 2024 / Bouma / Jin & Hoagland / NOAA PNW VoI | **Cost (act/wait threshold)** | Decision recommendation | **No — papers only** | A (research) |
| SEAWATCH (Fugro) | Forecast concentration vs operator-set thresholds | Alert → customer playbook (human actuation) | Yes (1 named deployment) | C |
| Spectromarine SM One | Measured optical parameters | Alert into SCADA | Yes (pilots) | C |
| DHI / HABGuardAI | Model forecast | Alert/consulting | Advisory | C / C-X |
| **BloomShield target cell** | **Cost (p\* = 1/(1+R) from the intake's own C_fa, C_hit−C_mit; MODELLED, valid only while R ≥ 9) + species-aware response selection** | **Select + advise (human-in-loop actuation)** | **No** | **D (our design, unvalidated)** |

The table read vertically: concentration occupies every row of the *basis* column for deployed systems; cost appears once (papers) and once (our unvalidated design). Nothing found contradicts the prior-art file's conclusion; this survey *reinforces* it with operational detail the prior-art file did not have.

---

## WHAT THIS MEANS FOR BLOOMSHIELD (honest)

- **The empty cell we fill is unchanged:** a **cost-priced act/wait decision at one intake** — converting that intake's incoming bloom probability into act-vs-wait using its own false-alarm and shutdown/production-loss costs (`p\* = 1/(1+R)`, **MODELLED**, valid only while R ≥ 9). No surveyed regime, product, or program does this. That claim is **not upgraded** by this survey; it is the same D-grade residual as in `DECISION_LAYER_PRIOR_ART.md` §5.
- **Everything else is occupied, and occupied by people who write things down:** tiered concentration triggers (WHO, Australia, NSSP, SWRO matrices), pre-arranged playbooks (all of them), expert judgement with qualitative economic consideration (NSSP reopening criteria), forecast-into-playbook handoff (SEAWATCH). BloomShield must not claim the playbook pattern, the tiering pattern, the alert product, or the sensor layer.
- **The honest read of SEAWATCH's case study:** "every forecasted event was actioned before it impacted operations" is the industry's best publicly-documented forecast→action chain, and even it stops at an emailed alert that a human acts on. The market already *believes* in pre-arranged playbooks triggered by forecasts — BloomShield's contribution is pricing the *trigger*, not inventing the response.
- **Warning unchanged from prior art:** an empty commercial category can mean *unserved* or *not wanted*. The documented behaviour of every surveyed actor — statutory closures on concentration, interlocks on setpoints, operators following matrices — shows the industry already has a functioning decision layer it trusts. BloomShield's pitch is that this layer leaves money on the table (unnecessary false-alarm responses; late responses) — a claim that itself remains unmeasured (FCI/ROI modelling is our own, D-grade).

---

## FALSIFIERS (what would break this synthesis)

1. Any plant SOP, HACCP-style plan, or vendor methodology (SEAWATCH, Spectromarine, private operators) that internally converts forecast probability × costs into an act/wait trigger — would move the target cell to OCCUPIED.
2. A published desalination/intake paper (full text) deriving `p*` from plant costs — *Desalination*, *Water Research*, IDA/EDS proceedings.
3. Evidence that any shellfish authority or desal operator runs a numeric economic threshold in practice (contradicting §Q3/Q2 negative findings).
4. A SEAWATCH deployment where actuation is automated (dashboard→SCADA write) rather than human — would narrow the "nobody actuates" row, not the cost-gap.
5. Non-English / Gulf operator documentation showing a cost-keyed escalation matrix (Arabic-language literature unsearched in this pass).

## SOURCES TABLE

| # | Source | Grade | URL |
|---|---|---|---|
| 1 | WHO *Toxic Cyanobacteria in Water* 2nd ed., ch. 5 & 11 (ALF: vigilance/AL1/AL2 actions incl. abstraction-depth change) | B | https://cdn.who.int/media/docs/default-source/wash-documents/water-safety-and-quality/toxic-cyanobacteria-2/toxic-cyanobacteria-ch5.pdf · …ch11.pdf |
| 2 | Chorus/CDC-stacks country table (national ALFs; AL1 "changing abstraction depth") + PMC4587991 global review of cyanoHAB risk-management frameworks | B | https://stacks.cdc.gov/view/cdc/34738/cdc_34738_DS11.pdf · https://pmc.ncbi.nlm.nih.gov/articles/PMC4587991 |
| 3 | NSW/Victorian green/amber/red alert definitions + actions (WaterNSW, councils, Vic Algal Management Framework); WQRA potable "High alert" note in Balranald BGA bulletin | B | https://lmw.vic.gov.au/water-supply-and-services/water-quality-and-treatment/blue-green-algae · http://balranald.nsw.gov.au/wp-content/uploads/2021/01/BGA-alert-Murrumbidgee-21-01-2021.pdf · https://waternsw.com.au/water-quality/algae |
| 4 | Beta Pramesti Asia (2026), "Red tide real risk: a desalination contingency plan" — three-tier SWRO trigger matrix (SDI₁₅, cell counts, KMnO₄, DAF, RO-feed pause) | C | https://beta.co.id/en/blog/red-tide-real-risk-a-desalination-contingency-plan-for-harmful-algal-blooms |
| 5 | IOC/UNESCO–IDA Guide No. 78 (2017), *HABs and desalination* | B | https://archimer.ifremer.fr/doc/00407/51837/52438.pdf |
| 6 | *Desalination* (2022), "Fouling control in SWRO desalination during HABs" — >110-plant review | A | https://www.sciencedirect.com/science/article/pii/S0011916422005495 |
| 7 | Oregon DEQ, "SCADA Alarms for Treatment Plants" (2021) | B | https://www.oregon.gov/oha/PH/HEALTHYENVIRONMENTS/DRINKINGWATER/OPERATIONS/TREATMENT/Documents/scada-alarms-for-treatment-plants.pdf |
| 8 | NSSP Guide §IV Ch.II .02 — biotoxin closure action levels & contingency-plan criteria (PSP 80 µg/100 g; reopening criteria "integrate … economic considerations") | B | https://www.issc.org/sites/default/files/uploads/2009_nssp_guide/section_iv_chapter_ii-02.pdf |
| 9 | WAC 246-280-070 (WA State PSP closure regulation) | B | https://app.leg.wa.gov/WAC/default.aspx?cite=246-280-070 |
| 10 | Alaska DEC biotoxin plan; Connecticut DoAg 2025 biotoxin contingency plan (precautionary vs mandatory closures); Canadian Shellfish Sanitation Program manual | B | https://dec.alaska.gov/eh/fss/shellfish/resources/bivalve-shellfish-biotoxin-monitoring-plan/ · https://portal.ct.gov/-/media/doag/aquaculture/habs/2025-final-biotoxin-contingency-and-management-plan.pdf · http://inspection.canada.ca/en/food-guidance-commodity/fish/canadian-shellfish-sanitation-program |
| 11 | NOAA PNW HAB Bulletin (workflow doc; "better informing decisions on sample collection, and harvest limits, openings, extensions, and closures") + NANOOS bulletins | A/B | https://repository.library.noaa.gov/view/noaa/56421 · https://www.nanoos.org/products/habs/forecasts/bulletins.php |
| 12 | NOAA NCCOS PNW VoI project page (decision-makers' responses & economic consequences — research evaluation) | A/B | https://coastalscience.noaa.gov/project/value-of-the-pacific-northwest-hab-forecast/ |
| 13 | SEAWATCH desalination industry page + Middle East case study (read in full; thresholds co-set with ops team; alerts email/SMS; "pre-treatment activated before the event arrives") | C | https://seawatch.ai/industries/desalination · https://seawatch.ai/case-studies/middle-east-desalination |
| 14 | Spectromarine site ("decision enablement, not reporting"; SCADA/PLC integration; parameter list) | C | https://spectromarine.com/ |
| 15 | EPA Incident Action Checklist – HABs; WA DOH "Algal Blooms: Time to Make a Plan"; NH DES model PWS HAB response plan; Virginia HAB toolkit | B | https://www.epa.gov/sites/default/files/2017-11/documents/171030-incidentactionchecklist-hab-form_508c.pdf · https://doh.wa.gov/sites/default/files/legacy/Documents/Pubs/331-654.pdf · https://www.des.nh.gov/sites/g/files/ehbemt341/files/documents/model-pws-cyanohab-response.pdf |
| 16 | WHOI HAB monitoring & management report (experience-based prediction by program staff; closure/reopen procedures) | A | https://hab.whoi.edu/wp-content/uploads/2018/05/Monitoring_Management_Report_24193.pdf |

**Search date:** 2026-10-13. Negative findings (no cost-based decision layer deployed anywhere surveyed) reflect what was reachable in indexed English-language sources on that date; plant-level SOPs are private and poorly indexed — the per-plant practice rows carry residual uncertainty flagged in §Q1.2.

*Prepared as an operational companion to `DECISION_LAYER_PRIOR_ART.md`. Conclusion: the deployed world decides on concentration, statute, and judgement; the cost-priced act/wait layer remains unoccupied — per the prior-art file, no upgrade.*