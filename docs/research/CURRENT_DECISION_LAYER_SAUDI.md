# The Current Decision Layer at Saudi SWRO Plants During Algal-Bloom Events

**Status:** research synthesis — how the plant side **actually** decides today (who, on what
data, when they dose / throttle / shut down). **Date:** 2026-10-13 · **Grades per ledger
discipline** (`EVIDENCE_LEDGER.md`): **A** peer-reviewed/primary · **B** credible
institutional · **C** secondary/industry · **D** our reasoning · **X** unverified/unknown —
never quote as fact. Companion to `DECISION_LAYER_PRIOR_ART.md` (prior art for the act/wait
rule) and `RESPONSE_OPTIONS.md` (the five responses). Extends ledger entries E25–E28, E41–E48;
contradicts nothing in the ledger.

> **Standing-rule compliance.** No day-level forecast claim, no treatment-device claim, no
> novelty claim, no Israel references, no marketing adjectives, no implied SWCC/SWA/KAUST
> endorsement. Every number carries its grade. Nothing here changes any ledger entry; where a
> claim is already ledgered (E-numbered), the ledger grade is repeated unchanged.

---

## 0. Bottom-line verdict

> **Today's decision layer at a Saudi SWRO plant is the plant's own shift control room and
> O&M operator organisation, escalating to plant management and SWCC's production chain —
> deciding reactively on plant-side instrument data (SDI, turbidity, filter run times,
> visual observation), with the trigger being SDI/deteriorating pretreatment performance and
> the decision running on operator experience.** No located source documents a bloom-specific
> written SOP, escalation matrix, forecast-linked act/wait trigger, or a formal feed from
> NCEC's environmental buoys into plant operations; SWCC's own peer-reviewed authors state
> blooms "usually occur suddenly and without an early warning" (E28 source paper, grade A).
> BloomShield is therefore **not replacing a competitor product — it is formalising a
> judgement process that currently runs on experience.**

---

## 1. WHO decides during a bloom

| # | Finding | Source | Grade |
|---|---|---|---|
| W1 | **SWCC plants:** operational decisions run through the plant control room and shift structure. Control-room operators monitor process parameters via DCS/SCADA and "report to shift supervisors in case of parameter abnormalities"; one SWCC transmission control-room profile names a **Load Coordination Center (CCR)** as the escalation point for unit status | Public professional profiles (LinkedIn) of named SWCC plant control-room operators — self-reported, not an official document | **X** — never quote as fact; consistent with W2's organisational structure |
| W2 | **SWCC's own organisational picture, from its own peer-reviewed authors:** the E28 review paper (DWT 252, 2022) is authored by the **Saline Water Desalination Technologies Research Institute (Jubail)**, the **General Management of Production Affairs** and the **Deputy Governor for Production and Transportation Affairs** of SWCC — i.e. production operations sit inside a named corporate chain above the plant | Alotaibi, Al-Asmari & Alzowaid, *Desal. Water Treat.* 252 (2022) 1–17 (author affiliations; this is ledger E28's source paper) | **A** (that this chain exists and authored the sector review; the paper does not itself state who signs a shutdown) |
| W3 | **SWCC operates a central operational dispatch centre** in Riyadh, built 2017, visualising "each of its desalination plants and transmission systems" — a corporate dispatch/coordination layer above plants | Barco customer case study (SWCC dispatch centre, Khatib & Alami / Samir Group) | **C** (vendor case study; that it monitors/coordinated is documented, that it commands bloom responses is **not established**) |
| W4 | **IWP plants (Shuqaiq 3, Rabigh 3, Jubail 3A…): the O&M contractor is the operator of record.** Acciona states it "started the operation and maintenance" of Shuqaiq 3 (450,000 m³/d) under a **25-year O&M contract** from SWPC; GS Inima holds BOO/O&M stakes in regional IWPs | Acciona press release; GS Inima releases | **B** |
| W5 | **Contractually, day-to-day decisions sit with the operator under an availability regime; marine environmental risk is shared.** Standard concession/O&M structures pay on **availability**; algae-bloom intake events are treated in PPP risk-allocation practice as **shared** risk "to the extent it goes beyond that which could reasonably have been provided against" | PPP risk-allocation matrix (water desalination); concession-agreement texts | **B** (general practice) — **no located Saudi WPA text stating the bloom-specific escalation authority; that is X** |
| W6 | **A written bloom SOP / escalation matrix at a named Saudi plant: NOT FOUND.** Nothing located documents a published SOP, decision matrix, or named authority ("plant manager vs SWCC dispatch vs control room") for throttle/shutdown decisions during a bloom at a Saudi plant | our search (SWCC reports pages, O&M press, conference and journal literature) | **X** — absence of located evidence; absence is not proof of absence (internal SWCC procedures are not public) |
| W7 | **Who has authority to throttle or shut down: not established by any located source.** The documented fact is the *outcome* — production was suspended at Shuqaiq 2021 and plants shut down region-wide in 2008–09 — not the signature | E28, E5 (both ledgered) | **A/B for the outcomes; X for the authority question** |

**Read-out (D, our synthesis):** the evidence is consistent with a two-tier pattern —
plant control room + O&M shift management decide dose and filtration adjustments
operationally; throttle/full-shutdown sits above the shift (plant management, with
corporate/SWCC production visibility), but **no source pins the signature**. Treat W7 as an
open field question (maps to INDEX Q2, operator conversations).

## 2. WHAT DATA triggers action today

| # | Finding | Source | Grade |
|---|---|---|---|
| D1 | **SDI is the operative plant-side trigger.** SWCC's own authors: algal scum accumulation "might … increase the SDI value to above 5 (typically less than 3 based on the membrane type) at both inlet and outlet of cartridge filter and may pass through the pretreatment system to the RO process", and excessive bloom intensity/duration can "overwhelm the SWRO pretreatment system **forcing the plant to be shutdown**" | E28 source paper (DWT 252, 2022), §4 | **A** |
| D2 | **Pretreatment can fail fast, on operator-visible signals:** media filters "might cause the media filtration to be **stopped within 10–12 h**" under bloom scum load | E28 source paper, §4 | **A** |
| D3 | **SDI is in routine lab practice at Saudi-region desal plants** — e.g. SAWACO (Jeddah) runs daily QC with "Silt Density Index (SDI) regular monitoring test report" among >40 daily tests; SDI is otherwise a manual filter-plugging test (ASTM D4189), typically lab/shift-based rather than continuous | SAWACO QC pages; SDI test-kit documentation | **B** (SAWACO practice) / **B** (method character) |
| D4 | **Online SDI/chlorophyll intake analysers are the recommended configuration, not the documented installed reality at Saudi plants.** SWCC's own authors present nitrogen/chlorophyll-a analysers as tools that "**can be applied** to provide operators with advance warning" — prescriptive, not an installed-base claim | E28 source paper, §7.1.1 | **A** (as recommendation); **X** for what any named Saudi plant actually has online at the intake |
| D5 | **Satellite imagery has been used operationally *for detection* in the region** (MODIS chlorophyll tracking of the 2008–09 Gulf event), and the review suggests satellite data "can help operators … plan" — again framed as what could help, not a documented feed into plant control rooms | E28 source paper, §7.1.2 (cross-consistent with E26's NCEC stack, grade B) | **A** (detection during 2008–09) / **X** (that any Saudi plant consumes it as an operational input) |
| D6 | **NCEC's 35 smart buoys do NOT reach plant operators — as far as any located source shows.** Ledger E25/E26 scope note stands: environmental/pollution monitoring; "whether NCEC buoy data feeds SWCC/SWA intake or operations teams is **not established**" | ledger E25, E26; forbidden claims #12–#13 | **B** (buoys exist) / **X** (intake linkage) |
| D7 | **No toxin/pigment-sensor feed or satellite-bulletin subscription at a named Saudi plant is documented** in any source we reached | our search | **X** |
| D8 | **Consultancy practice literature (not Saudi-specific) describes the layered trigger set** the industry expects: online chlorophyll/turbidity/SDI alarms, jar tests on bloom water to set dose, cell-count escalation tiers — useful as the *sector's template*, not as Saudi practice | Reynolds & Bauhm; beta.co.id contingency notes | **C** |
| D9 | **Actual trigger in practice (our synthesis):** operator-visible deterioration — rising SDI/turbidity, shortened filter runs, cartridge-filter pressure, discoloration/odour — rather than a forecast. SWCC's own authors state blooms "usually occur **suddenly and without an early warning**" | synthesis of D1–D2 + E28 + E5 | **D** |

## 3. HOW they act when a bloom hits

| # | Finding | Source | Grade |
|---|---|---|---|
| A1 | **The DAF that normally sits bypassed is the documented bloom-mode asset.** At Al-Zawrah the DAF "is equipped with a bypass line and will be out of service during normal operation", engaged only in red-tide periods (ledger E42); Ras Al Khair runs Enflo-DAF + dual-media filtration (E41). Regional DAF/UF operation increased after 2008–09 (E43) | ledger E41, E42, E43 | **A/B** per ledger |
| A2 | **Chemical dose increase during blooms is documented as the industry response** — the 2022 SWRO-HAB review records "increased chemical consumption" as a standard bloom consequence, and coagulation is the sector's lever across all pretreatment routes (E30, E32). The specific "+30–40%" figure is **not ledgered and was not verified** in this pass — do not quote it | E43 review; E30/E32 | **A/B** (direction) / **X** (any specific %) |
| A3 | **Severe-bloom action set (the guide's consented options):** reduce capacity; **shut down the RO**; **suspend intake chlorination** — which must always be paired with the plant's toxin barrier and toxin monitoring, never a substitute (ledger #11 / G-n); add DBNPA; CIP afterwards | ledger E35 | **B** |
| A4 | **Documented Saudi/regional outcomes:** Shuqaiq 2021 — RO production suspended, **~28% of total daily production lost**, pumping to Asir/Jazan cut 30% (E28, A); Fujairah 1 SWRO shut **>1 week** in 2008 while the co-located MSF plant ran normally; a Sharjah thermal plant shut **<24 h** on product-water odour, addressed by increasing chlorination (Al-Rawajfeh et al. 2023) | E28; Al-Rawajfeh et al., *Desal. Water Treat.* 290 (2023) 46–55 | **A** |
| A5 | **Chemical pre-positioning, planned throttling, or a staged DAF switch-on protocol at a named Saudi plant: NOT FOUND** in any located source | our search | **X** |
| A6 | **Decision latency is not documented.** No source states how many hours/days elapsed between bloom onset and first dose change / first throttle at any named Saudi plant. What is documentable is event scale (A4), not the latency | our search | **X** |
| A7 | **Whether the bloom decision is logged: not established.** Plants log operations under DCS/SCADA (W1, X) and concessions require O&M reporting (W5, B), but no source documents a bloom-specific decision record, post-event review, or escalation log | our search | **X** |
| A8 | **Restart after bloom shutdown is documented only as an event fact** (production resumed; Shuqaiq system recovered), not as a protocol | E28 | **A** (event) / **X** (protocol) |

## 4. WHO else sits in the loop

| # | Finding | Source | Grade |
|---|---|---|---|
| L1 | **NCEC** (National Center for Environmental Compliance) runs the marine/coastal **environmental** monitoring stack — satellite → drone → 35 buoys → mobile lab (E25/E26) — and national marine-pollution contingency exercises (e.g. "Response 18"). **No located source shows NCEC issuing operational directives to desalination plants during blooms** | ledger E25/E26; NCEC news page; MEWA National Contingency Plan page | **B** (monitoring + contingency framework exist) / **X** (plant-directive linkage) |
| L2 | **SWA (Saudi Water Authority, formerly SWCC)** both regulates water-sector activities and, through "Water Desalination Operations", operates plants directly; it publishes an AI strategy (E44) and procures capital projects (E48). **No located source shows SWA issuing bloom operational directives to IWPs**; SWA is the regulator/capital client, not the operational-software buyer (ledger C16 scope) | ITA country commercial guide; swa.gov.sa; ledger E44, E48 | **B** (roles) / **X** (bloom directives) |
| L3 | **SWPC** tenders the IWP/IWPP pipeline — a procurement gate, not an operations actor (ledger E48 note) | ledger E48 | **B** |
| L4 | **MEWA** sits above the sector (ministry; national contingency plan owner). **No located source shows MEWA issuing plant-level bloom directives** | ITA guide; momah.gov.sa | **B** (role) / **X** (directives) |
| L5 | **Bottom line (D):** every external actor we could document is an **environmental alert / procurement / policy** actor. Nothing reached shows any of them commanding dose, throttle or shutdown decisions at a plant during a bloom. The operational loop appears to close inside the plant + its corporate operations chain | synthesis | **D** |

## 5. WHERE the gaps are (the honest positioning map)

| # | Gap | Evidence | Grade |
|---|---|---|---|
| G1 | **No act/wait threshold anywhere.** Decisions are reactive to plant-side deterioration (D1–D2); no located source shows a probability- or cost-based trigger for acting early. This is precisely the space DECISION_LAYER_PRIOR_ART.md maps — occupied in fisheries, empty at desalination intakes | D6–D9; prior-art doc §3 | **D** (our synthesis of A/B-grade sources) |
| G2 | **No cost model at plant level.** The 2022 review states plainly that the response exists but the decision inputs do not; ledger E24 (any $/day figure) is unsourced **X** | our search; ledger E24 | **X** |
| G3 | **Data fragments across organisations.** Satellite detection (researchers/NCEC), NCEC buoys (environmental), plant instruments (SDI/turbidity) live in separate systems; the only documented linkage is conceptual (E26's stack; reviews *advising* integration) | E25/E26; D4–D6 | **B** (fragments exist) / **X** (integration) |
| G4 | **Decisions by experience.** With no documented SOP (W6), no documented threshold (G1), and blooms arriving "suddenly and without an early warning" (D9), the surviving decision method is operator judgement — consistent with the KAUST adoption-maturity assessment (E45) that implementations sit "between well-validated laboratory models and site-specific pilot projects, rather than routine deployment" | D9; W6; ledger E45 | **D** (synthesis; E45 is B) |
| G5 | **No feedback loop from outcomes to better decisions.** No located source documents post-bloom reviews feeding thresholds or dose rules at any named plant; the sector's own future-direction statement is "intelligent monitoring and prediction of HABs" (E43) — i.e. the sector itself names this as not-yet-done | E43; our search | **A** (E43) / **D** (gap conclusion) |
| G6 | **Contract structure does not solve the decision either.** Availability-based payment plus shared marine-risk allocation (W5) tells the operator *who pays*, not *when to act* | W5 | **B** (structure) / **D** (conclusion) |

## 6. What this means for BloomShield (honest positioning)

1. **We are not displacing a product.** Nothing located is sold into Saudi plants that makes
   the act/wait call (prior-art doc §4: monitoring and forecasting are crowded; economic
   act/wait decision support at a desalination intake is empty *in what we could reach* — a
   negative finding, grade D, not a novelty claim). The competition for the decision layer is
   **operator judgement plus whatever internal SWCC/O&M procedures are not public (X)**.
2. **We are formalising a judgement process that today runs on experience.** At the *documented*
   plants the levers exist (E41/E42: DAF + dual-media installed, DAF bypassed by default) — this is
   evidence about named plants, **not a claim about every Saudi plant**; the same applies to the
   trigger data (SDI — D1, A) and the severe-case action set (E35, B). What is missing is the *when* — an explicit act/wait rule with the
   plant's own false-alarm and hit costs — and the *recall* — turning scattered fragments
   (G3) into one record (G5). That is exactly the modelled decision layer we sell
   (`p* = 1/(1+R)`, grade D, MODELLED — validity condition R ≥ 9 per ledger E38).
3. **The sales conversation is with the operator chain, not the regulator.** Buyers are the
   plant operators/O&M organisations (W4) inside SWCC's production chain (W2) or IWP O&M
   companies; SWA/SWPC/NCEC/MEWA are gates, alerts and procurement (L1–L4) — ledger scope
   for E48 stands.
4. **Say the limit out loud:** everything in §1–§5 about *how the decision is made internally*
   rests on published sources; SWCC's and the IWPs' internal procedures are not public, so
   the "no SOP / no threshold" findings are **absences of located evidence (X), not verified
   facts**. Closing this is INDEX Q2 (operator conversations) — the falsification test for
   the entire premise.

## 7. Falsifiers

| # | If any of the following turns up, this document's verdict weakens |
|---|---|
| F1 | A published SWCC/SWA or IWP O&M **SOP or escalation matrix** naming the authority and triggers for bloom dose/throttle/shutdown → W6/W7 collapse from X to documented |
| F2 | Any source showing **NCEC buoy or satellite data reaching plant control rooms** as an operational feed → D6/L1 reverse; the "fragments" gap (G3) partially closes |
| F3 | A documented **act/wait or dose-escalation threshold** (numeric, plant-side) at a named Saudi/Gulf plant → G1 closes; our positioning shifts from "formalising judgement" to "competing with an existing rule" (INDEX Q2) |
| F4 | A plant-level **cost figure or decision-latency record** from a bloom event → E24 upgradeable; A6 collapses |
| F5 | An operator-side **24–72 h AI intake-forecast confirmation** from SWCC/ACWA/TAQA themselves → E27(a) upgrades C→B and the "no early warning" picture (D9) changes materially (forbidden claim #14 still applies until then) |

## 8. What could not be reached

- **Internal SWCC/O&M operating procedures** — not public; nothing we could fetch documents a
  bloom SOP, an escalation matrix, or the throttle/shutdown signature (W6/W7).
- **Saudi WPA/concession text** specifying bloom-intake risk handling (searches surfaced
  general PPP/concession structures, not Saudi WPAs).
- **Full text of several paywalled papers** (2008–09 event operations papers; Shuqaiq-adjacent
  operational reports beyond E28); findings rest on open-access reviews (DWT 252, DWT 290)
  and the ledger's already-graded entries.
- **Arabic-language sources** (SWCC annual reports in Arabic, NCEC bulletins) — not searched in
  this pass; the Arabic literature may hold the operator-side detail we could not reach.
- **Any plant visit / operator interview** — outside scope of this desk pass (INDEX Q1/Q2).

## 9. Sources

| # | Source | Grade | Status |
|---|---|---|---|
| S1 | Alotaibi G.F., Al-Asmari R.S., Alzowaid A.N., "A review of harmful algal blooms (HABs) and their potential impacts on desalination facilities", *Desal. Water Treat.* 252 (2022) 1–17 — **SWCC-authored** (Research Institute Jubail; General Management of Production Affairs; Deputy Governor for Production & Transportation Affairs). doi:10.5004/dwt.2022.28280 | **A** | verified this round (full text read) — this is ledger E28's source paper |
| S2 | Al-Rawajfeh A.E. et al., "A review on harmful algae blooms in Arabian Gulf: causes and impacts on desalination plants", *Desal. Water Treat.* 290 (2023) 46–55 | **A** | verified this round (full text read) |
| S3 | Ledger entries E25–E28, E30–E43, E44–E48 (grades unchanged, quoted as ledgered) | per ledger | carried |
| S4 | Acciona, "ACCIONA starts operation and maintenance of Shuqaiq 3 desalination plant in Saudi Arabia" (25-year O&M; 450,000 m³/d) | **B** | verified this round (operator's own announcement) |
| S5 | Barco, "SWCC premières our RGB laser video wall… operational dispatch center" (2017–18) | **C** | vendor case study |
| S6 | PPP risk-allocation matrix, water desalination (availability regime; algae-bloom risk shared) | **B** | institutional practice reference |
| S7 | SAWACO (Jeddah) QC pages — daily SDI reporting in routine lab practice | **B** | operator's own service description |
| S8 | ITA (trade.gov) Saudi Arabia Water CCG — SWA/MEWA/SWPC roles, plant counts | **B** | institutional guide |
| S9 | NCEC news (Response 18 exercise); MEWA National Contingency Plan page | **B** | institutional |
| S10 | Public professional profiles of SWCC control-room operators (DCS/SCADA duties, shift-supervisor escalation, Load Coordination Center) | **X** | self-reported; never quote as fact |
| S11 | Reynolds & Bauhm; beta.co.id consultancy contingency notes (industry trigger templates) | **C** | secondary/industry |
| S12 | SDI method documentation (ASTM D4189 lineage) | **B** | method reference |

---

*Search date 2026-10-13. The "not found / not established" findings are snapshots of what was
reachable and are graded X accordingly. No ledger entry was altered; no claim in this document
may be quoted without its grade.*