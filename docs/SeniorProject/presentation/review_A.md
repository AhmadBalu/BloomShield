# review_A.md — fact-check of slides 1–4 (BloomShield deck)

**Scope:** slides 1–4 of 13 (`SLIDE_TEXT.md`). Checked against repo documents first, then the primary literature.
**Method:** every number re-derived where the repo holds the data (`data/scripts/bloom_event_stats.py`, run on `data/raw/gulf_oman/oc_4km_multi.nc`); every citation resolved by DOI through Crossref / Europe PMC / OpenAlex and, where open, read in full text.
**Verdicts:** CORRECT · IMPRECISE (true but mis-stated, mis-scoped or mis-attributed) · WRONG (contradicted by the source) · UNSUPPORTED (no source found).
**Hard constraints applied:** no ecological framing (production loss only); advisory-only, no automation implied; no Israeli sources, cases or infrastructure introduced.

---

## Headline: three errors a judge can reach in one question

1. **Slide 2 states 3.13 as "bloom days per year". It is bloom *events* per year.** Bloom days per year are **6.63**. The slide's number and its unit contradict each other.
2. **Slide 1's "weeks–months of shutdown" is not what the cited paper says.** Alotaibi 2022 records Fujairah 1's SWRO as down **"more than one week"**; the *bloom* ran about nine months. Bloom duration has been silently converted into plant downtime.
3. **Slide 3 attributes the 90% / 30% pair to Meng 2020 and Li 2016. Neither paper reports those numbers**, and Meng 2020 explicitly concludes there is **"not a common consensus on the actual role of TEP in membrane fouling."** Citing it as the authority for a clean 90/30 split invites the one question that ends the slide.

---

## SLIDE 1 — Hook

| # | Claim as written | Verdict | Evidence | Replacement wording |
|---|---|---|---|---|
| 1.1 | "A bloom doesn't break the plant. It takes it offline." | CORRECT | `docs/problem/THE_CASE_FOR_BLOOMSHIELD.md` §5: "Every failure above is a timing failure. Not one of them is an equipment failure." | Keep. Strongest line in the deck. |
| 1.2 | "28% / of one day's output" | IMPRECISE | Alotaibi, Alasmari & Alzowaid, *Desal. Water Treat.* **252** (2022) 1–17, p. 1: *"The overall decline was about 28% of the total daily production."* (DOI 10.5004/dwt.2022.28280, full text read) The paper never says "one day's output" — it says total daily production. | "**28%** of the plant's daily production" |
| 1.3 | "Shuqaiq RO · Aug 2021" | IMPRECISE (scope) | Same paper: *"the entire production in the Shuqaiq production system (reverse osmosis) was suspended **along with** a production decrease in the desalination plant of the Shuqaiq Water and Electricity Company… The overall decline was about 28% of the total daily production."* The 28% is the **plant-level** decline (RO suspended + thermal still running), not the RO line's own loss. Labelling it "Shuqaiq RO" understates what the RO line did and overstates what 28% measures. | "**Shuqaiq (Red Sea) · Aug 2021**" — caption the number as plant-level. If asked: "the RO system was suspended outright; the 28% is the plant's net daily production decline because thermal capacity kept running." |
| 1.4 | "Weeks–months / of shutdown" | WRONG as sourced | Alotaibi 2022 on 2008–09: *"the seawater reverse osmosis (SWRO) desalination plant had to be shutdown for **more than one week**"* (Fujairah 1); *"many desalination facilities were forced to shutdown, including Fujairah Fresh Water Company… Al Ghalilah SWRO… Khor Fakkan SWRO… SEWA… FEWA… ADWEA's Fujairah 1"*; bloom span *"from August 2008 to May 2009."* Nothing in the cited sources documents a **months-long plant shutdown**. `THE_CASE_FOR_BLOOMSHIELD.md` §2 Case 1 asserts "weeks to months" and attributes it to Richlen 2010 + *Desalination* 2022 — the *Desalination* 2022 text does not support it. | "**Aug 2008 – May 2009.** Seven Gulf plants shut. Fujairah 1's SWRO was offline for more than a week." |
| 1.5 | "Arabian Gulf · 2008–09" | CORRECT | Alotaibi 2022 (same event); `THE_CASE_FOR_BLOOMSHIELD.md` Case 1. Note the event also hit the Gulf of Oman (Case 5). | Keep. |
| 1.6 | (implied) the loss was produced by clogging, not broken membranes | CORRECT | Alotaibi 2022: *"due to clogging of pre-treatment systems and/or unacceptable RO feedwater quality (high rates of silt density index SDI)."* | Keep. This is the sentence that makes the product necessary. |

**Falsifiable in one question:** *"Which plant was shut for months?"* — Answer: "None that we can document. The bloom ran nine months; the longest plant outage our source records is Fujairah 1 at more than a week. We changed the slide because the months figure attached to the bloom, not to the outage."

---

## SLIDE 2 — Season

Re-derived from the repo's own netCDF (Fujairah box 56.8–57.6°E, 24.8–25.6°N, 1998-01-01 → 2026-10-03), threshold CHL > 5 µg/L, spatial mean:

| Quantity | Value | Check |
|---|---|---|
| Valid days | 6,714 of 10,503 (63.9%) | ✓ matches `EVIDENCE_LEDGER.md` E51 |
| Bloom days | 191 (2.84% of observed days) | ✓ |
| Bloom **events** | 90 | ✓ |
| Events per year | 90 / 28.8 = **3.13** | ✓ |
| **Bloom days per year** | 191 / 28.8 = **6.63** | ✗ not on the slide |
| Median event length | 1 day (mean 2.12) | ✓ |
| Monthly (bloom days) | Jan 17 · Feb 95 · Mar 56 · Apr 9 · May–Oct **0** · Nov 10 · Dec 4 | ✓ |

| # | Claim as written | Verdict | Evidence | Replacement wording |
|---|---|---|---|---|
| 2.1 | "3.13 / yr / bloom days per year in the Gulf record" | **WRONG (units)** | Script output: `threshold 5.0 → days 191, base rate 2.84%, events 90, ev/yr 3.13, med dur 1`. 3.13 is **events/yr**; days/yr is 6.63. The slide says "3.13 … bloom days per year", which is internally contradictory and 2.1× off. | "**3.1** bloom **episodes** a year — about **6.6** bloom days a year" |
| 2.2 | "Gulf record · 1998–2026" | IMPRECISE (geography) | Box is 56.8–57.6°E, 24.8–25.6°N — the **Gulf of Oman** off Fujairah, not the Arabian Gulf. Slide 1's 2008–09 event is the Arabian Gulf. Two different water bodies now share the word "Gulf" across two consecutive slides. | "**Fujairah intake box, Gulf of Oman · 1998–2026**" |
| 2.3 | "Every bloom day falls in this window / Nov — Apr · zero days May — Oct" | IMPRECISE | True at >5 µg/L: May–Oct = 0 of 191. But (a) it is threshold-dependent — at >2 µg/L there are 5 May/Oct days (Oct 4, May 1); (b) it is an *observed*-day statement and summer is the thinnest part of the record: valid days Jun 339, Jul 189, Aug 285 vs ~770 in Nov–Dec. (c) The window is not flat: **Feb + Mar = 151 of 191 days (79%)**, Nov + Dec only 14. | "Every bloom day in the record falls in **November–April**, and **79% in February–March**. We observe no bloom day in May–October — though summer is our least-observed season." |
| 2.4 | "It's not a tail risk" | IMPRECISE (scope) | The record measures **surface chlorophyll exposure**, not plant outages. A 5 µg/L satellite anomaly over a 4 km box does not take a plant offline; Shuqaiq was a discoloration-level event. | "Not a tail risk as **exposure** — it is a season. Whether an exposure day becomes a lost production day is the decision this project prices." |
| 2.5 | 12-month bar strip (visual) | RISK | Feb 95 / Mar 56 vs Apr 9 / Dec 4. Equal-height rendering would misrepresent the record. | Bars must be proportional; label Feb and Mar. |

**Falsifiable in one question:** *"3.13 what?"* — and *"Isn't the summer zero just missing data?"* Both answered above; fix the unit and add the coverage sentence and neither lands.

---

## SLIDE 3 — Mechanism

| # | Claim as written | Verdict | Evidence | Replacement wording |
|---|---|---|---|---|
| 3.1 | "Conventional pretreatment catches about 90% of the chlorophyll." | IMPRECISE (top of range, single-plant) | IOC/UNESCO–IDA Guide No. 78, Ch. 9 §9.6.1: coagulation + granular media algal removal **20–90%+**; §9.5.4: seawater DAF **40–50%**, up to 99% only with optimised coagulation. Alotaibi 2022 Table 5: DAF, seawater, algae **75%** (Guastalli) / **>90%** (Zhu); UF/MF **>99%**; DAF on river water, TEP + biopolymer **>70%**. A clean 90% is the best case at one full-scale plant, not a property of "conventional pretreatment". | "Conventional coagulation + granular media removes **20–90% of the algae**, depending on dose and load. Seawater DAF sits at **40–50%** unless coagulation is optimised." |
| 3.2 | "Transparent exopolymer particles slip through the same train — roughly 30% removal where chlorophyll removal is 90%." | IMPRECISE (number real, attribution wrong) | The 30% is genuine but comes from neither cited paper: *"TEP levels were also reduced by only 30% after a combination of coagulation, sand filtration, and MF"* (Bar-Zeev et al. 2009, *Desal. Water Treat.* 3:136–142, quoted in PMC9965402 ref. 11); the same full-scale study measured **27% ± 19** TEP removal against ~90% chlorophyll and SDI. That study is at a plant **outside this project's permitted source set** — do not cite it or name the site. Similarly PMC9965402: existing DMF removes **~10%** of TEP, polymeric UF ~40%. | "TEP is the part that gets through: a coagulation + sand + MF train has been reported at **about 30% TEP removal**, against >90% of the chlorophyll. Conventional DMF alone can be as low as **10%**." Attribute to the guide's Ch. 9 treatment table and Alotaibi 2022 Table 5 — not to Meng or Li. |
| 3.3 | Header citation "Meng 2020 · Li 2016" over the 90/30 numbers | **WRONG (mis-attribution)** | Meng et al. 2020, *Water Res.* 181:115930, abstract: *"there is not a common consensus on the actual role of TEP in membrane fouling development due to the subjective definition and highly debatable detection method of TEP."* Li et al. 2016, *Desalination* 393:127–134, is a Red Sea pilot linking feed TEP to flux decline; it reports no chlorophyll/TEP removal pair. | Put the two citations where they belong: Meng 2020 / Li 2016 → "**TEP is the foulant; it tracks flux decline**". Guide No. 78 + Alotaibi 2022 → "**and pretreatment removes far less of it than of the cells**". |
| 3.4 | "Oxidant dosing makes it worse: lysing cells releases more algal organic matter than the intact cells carried." | IMPRECISE (over-quantified) | Guide No. 78 Ch. 9 §9.11, p. 307: *"While chlorination will destroy HAB cells, broken cells will release AOM, causing downstream fouling. The AOM is more important in terms of negative impacts than the intact cells, which are more easily removed during pretreatment."* The guide asserts AOM matters more; it does not assert a mass balance ("more than the cells carried"). | "Chlorinating a bloom lyses the cells and releases AOM that is **harder to remove than the intact cells** — the guide's rule is: do not chlorinate during a bloom." |
| 3.5 | "Membranes foul, cleaning frequency rises, units come off line. The loss is production, not equipment." | CORRECT | `THE_CASE_FOR_BLOOMSHIELD.md` §1, §9; Alotaibi 2022 (clogging, SDI, CIP). | Keep. |
| 3.6 | "Cells arrive — a bloom pushes algal biomass into the intake." | CORRECT | Guide No. 78; Alotaibi 2022 (bloom species 10–50 µm pass inlet screens). | Keep. |

**Falsifiable in one question:** *"Meng 2020 says there's no consensus that TEP drives fouling — so what exactly are you citing it for?"* Answer below (Q3).

---

## SLIDE 4 — The gap

| # | Claim as written | Verdict | Evidence | Replacement wording |
|---|---|---|---|---|
| 4.1 | "National services issue an advisory once or twice a week." | IMPRECISE (subject) | NOAA NCCOS, HAB Forecasts page, verbatim: *"Short-term (**once or twice weekly**) forecasts identify which blooms are potentially harmful…"* — so the cadence is right; "national services" is not. There is no national service issuing these for a Gulf intake. | "**NOAA's operational forecasts are issued once or twice weekly** — and none of them covers a Gulf intake." |
| 4.2 | "No published system carries a calibrated cost–loss threshold for a specific intake." | UNSUPPORTED as an absolute | Repo's own prior-art survey (`docs/research/DECISION_LAYER_PRIOR_ART.md`): 18 systems reviewed, verdict "**PARTIALLY OCCUPIED**", confidence "**≈75%**" that no desalination-intake act/wait threshold exists. Also Luhede et al. 2024 (*J. Environ. Manage.*) derives exactly this rule — `p* = C/L = 10%` — for a shellfish fishery. "No published system" is falsifiable by one citation and the authors already know it. | "In a survey of **18 published HAB decision tools, none derives an act/wait threshold from a plant's own costs.** The economics exists — for fisheries. Nobody has moved it to an intake." |
| 4.3 | "Forecast ≠ decision / The forecast exists. The decision doesn't." | CORRECT | NOAA operational forecasts exist (4.1); no desalination-intake decision layer found (4.2). | Keep. |
| 4.4 | Column mock "WHAT IT COSTS · ACT OR WAIT" / "Nobody answers" | CORRECT as design claim | Consistent with §8 of the case document; advisory only, operator decides. | Keep — but never let the mock read as an automated actuator. |

**Falsifiable in one question:** *"Isn't this just Luhede 2024 with a different asset?"* Answer below (Q5).

---

## Citation and metadata errors (paper-level, will be checked if a judge opens the references)

| Item | As written | Actual | Action |
|---|---|---|---|
| Meng 2020 title | "Transparent exopolymer particles as a primary biofoulant of reverse osmosis membranes" | "**The role of transparent exopolymer particles (TEP) in membrane fouling: A critical review**", *Water Res.* 181:115930 | Fix `main.tex` bibitem; the invented title is the kind of thing a reviewer checks |
| Li 2016 volume | *Desalination*, vol. **383** | *Desalination* **393**:127–134 (2016) | Fix in `main.tex` and `LITERATURE_REVIEW.md` §3 (both carry 383) |
| Meng 2020 content | cited as source of the 90/30 removal pair | critical review; states no consensus on TEP's role | Re-point 90/30 to Guide No. 78 + Alotaibi 2022 Table 5 |

---

## Judge questions

**Q1. "3.13 — is that days or events?"**
Events. It is 90 contiguous runs above 5 µg/L over 28.8 years, which is 3.13 per year; the same record holds 191 bloom days, or 6.6 a year. The median run is one day, so the event count is sensitive to the run definition — a single clear day splits one episode into two. That is why the honest headline is the day count, and why the slide now says "3.1 episodes, about 6.6 days". The threshold is a fixed 5 µg/L on 4 km satellite chlorophyll, which is a surface proxy for algal load, not a plant measurement.

**Q2. "You claim zero blooms May–October. Is that physics, or is that just the satellite not seeing through summer?"**
Both, partly — and the slide now says so. May–October contributes zero of 191 bloom days above 5 µg/L, but summer is the thinnest part of the record: 189 valid days in July and 285 in August against roughly 770 in November and December, because of haze, sun glint and dust. So the safe claim is "no observed bloom day in May–October", not "no bloom". The seasonality is also threshold-dependent: drop to 2 µg/L and five days appear in May and October. What survives every cut is the shape — 79% of bloom days fall in February and March — which is enough to justify a forecast rather than a six-month permanent switch.

**Q3. "Meng 2020 concludes there is no consensus that TEP drives membrane fouling. So what are you citing it for?"**
For the narrow thing it does say: that TEP — gel-like particulate polysaccharide formed by cation cross-linking — is an ignored determinant of membrane fouling, and that its detection is contested. We are not citing it for a removal percentage; we got that wrong and have moved it. The mechanism slide now separates the two claims: Meng 2020 and Li 2016 establish that TEP is the foulant and that feed TEP tracks flux decline in a Red Sea pilot; the IOC/UNESCO–IDA operator guide and Alotaibi's 2022 review supply the removal numbers. The contested-detection point actually strengthens our position, because it is a reason to forecast load and price the decision rather than to trust a single TEP reading.

**Q4. "Ninety per cent chlorophyll removal — at what dose, at what loading, in what water?"**
At the top of a very wide range, and I should not have stated it as a property of "conventional pretreatment". The operator guide puts coagulation plus granular media at 20–90%+ algal removal depending on coagulant dose and bloom load, and seawater DAF at 40–50% unless coagulation is optimised — up to 99% only then. Alotaibi's review table shows the same spread across studies: 75% for DAF on Mediterranean seawater, above 90% for DAF on a saline algal culture, above 99% for UF. The reason that spread matters is the point of the slide: the plant cannot tell from a chlorophyll reading which end of that range it is on today, and the fraction that gets through is the sticky one.

**Q5. "This cost–loss rule is Luhede 2024 with a desalination plant bolted on. What is new?"**
The rule is not new and we do not claim it — the cost–loss ratio goes back to Ångström and is textbook decision theory, and Luhede applies it to a shellfish fishery at a ten per cent threshold, almost exactly our default. What is missing is the transfer: a fishery's cost pair is a harvest value, while a plant's is a chemical and cleaning bill against a day of lost production, and the plant also has a continuous response ladder — dose, switch DAF on, derate, stop — that a fishery does not. Our contribution is that the threshold is calibrated to one intake's own two costs, that the system refuses to invent one when the pair is absent, and that every recommendation is logged against its probability. If a judge wants the strongest form of the objection: the arithmetic is borrowed, the calibration and the audit trail are not.

---

## What to change, in order

1. Slide 2: `3.13 /yr bloom days per year` → `3.1 bloom episodes a year · ≈6.6 bloom days a year`. Fix the geography label.
2. Slide 1: `Weeks–months of shutdown` → the sourced Aug 2008 – May 2009 / seven plants / Fujairah 1 >1 week version.
3. Slide 3: move the 90/30 numbers off Meng 2020 and Li 2016 onto Guide No. 78 + Alotaibi 2022; soften 90% to the guide's range.
4. Slide 4: `No published system carries…` → `In a survey of 18 published HAB decision tools, none…`.
5. Paper: fix the Meng 2020 title and the Li 2016 volume.
