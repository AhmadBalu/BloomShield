# Review — Paper C

**Title:** BloomShield: A Cost-Aware Decision Layer for Harmful Algal Bloom Response at Seawater Desalination Intakes
**Venue:** IEEE conference (6 pages, IEEEtran conference format)
**Reviewer:** 2

---

## 1. Summary

The paper argues that the operational cost of a harmful algal bloom at a desalination intake is lost production rather than membrane destruction, and that existing bloom forecasts stop at a probability or a risk class where an operator needs a decision. It presents BloomShield, a system whose forecasting component estimates bloom-onset probability from a shore-station chlorophyll record plus public ocean data and whose decision layer converts that probability into an act-or-wait recommendation through the cost–loss threshold `p* = C_alarm/(C_miss + C_alarm)`, evaluated on a 572-day temporal holdout at AUC 0.899 with 73.9% precision at 61.5% recall. Roughly two of the six pages describe requirements engineering, use cases and interface/localisation work, and a further block reports four rejected modelling directions plus a Gulf satellite-only replication that returned "no skill".

---

## 2. Strengths

1. **The problem framing is genuinely useful.** The distinction in §I between forecast skill and an operating decision, and the insistence that the deliverable is a recommendation an operator can defend, is a better-motivated problem statement than most HAB-forecasting papers offer.
2. **Reporting negative results is commendable and rare.** Table III and §VI-D put four failed directions on the record, including a result that undercuts the authors' own satellite narrative. Most submissions in this area do not do this, and the paper is more credible for it.
3. **The Gulf null is quantified against a persistence baseline** (§VI-D: "AUC 0.545 against a persistence baseline of 0.614"). Whatever else is wrong, the authors had the instinct to build a baseline somewhere — they simply did not apply the same standard to their positive result.
4. **The temporal-holdout discipline is stated and, at the level of the headline model, apparently respected** ("All thresholds, including the seasonal percentile, the operating point and the drift parameters, are chosen on training data only"). If that survives verification it is a real methodological asset.
5. **The Arabic localisation argument in §IV-C is correct on its merits** — domain terminology over literal translation, bundled typeface, Latin identifiers protected from bidi reordering is the right set of decisions for this market, even though it is under-evidenced here.

---

## 3. Major weaknesses

### M1. The label definition and the reported numbers cannot both be true, and the headline metric probably measures "in bloom", not "onset".

§V-B states: *"An onset is defined as the first day on which chlorophyll crosses the seasonal ninetieth percentile and remains above it."* That is one labelled day per episode. Table II then reports a **"Holdout onset rate"** of 13.6% over 572 days, i.e. 0.136 × 572 ≈ **78 positive days**. But §V-A reports that the whole 13-year record (≈4,750 days) *"catalogues 68 bloom episodes, 51 of them major"* — about 5.2 episodes/year, hence roughly **8 episodes expected in a 572-day window**, not 78.

The arithmetic only closes if the label persists for every day the series stays above the percentile (≈7 days per episode), i.e. if the target is "currently in a bloom", not "onset". Two further facts point the same way: a ninetieth-percentile threshold mechanically yields ~10% exceedance, and the observed 13.6% is exactly what a per-day exceedance label produces; and the ±1-day transition-band exclusion described in the same paragraph is a device that only makes sense for a transition label.

This matters more than any other issue in the paper. If the label is per-day-in-bloom, then (a) AUC 0.899 is largely the persistence of a variable sampled every four minutes with lag-1 autocorrelation 0.83 (§VI-D) — a much easier task than the paper claims; (b) "all ten major episodes detected before onset" is measuring something other than what the abstract says; and (c) the decision rule in §V-D, which assumes `p` is "the probability of onset within the forecast window", is being fed a differently-defined quantity. **The authors must state the exact label definition, the number of positive days, and the number of distinct episodes in train and holdout.** As written, the central empirical claim is unfalsifiable.

### M2. There are no baselines on the holdout. None.

Table II contains AUC, PR-AUC, precision, recall, base rate, enrichment, episode counts and lead times — and not one competing predictor. A single-column table of baselines is one page of work and it is absent. This is indefensible for a paper whose related work itself says *"Accuracy figures are almost always site-specific and rarely accompanied by a report of transfer to a new site"* and which cites `pierson2023` for the proposition that *"leave-one-year-out validation can expose instability that a single holdout hides"`.

The minimum set: persistence ("tomorrow = today"), seasonal climatology, a logistic regression on the same features, and the raw chlorophyll percentile rule the label is built from (which, applied as a predictor, will already score well). Note that the authors demonstrably know how to do this — §VI-D reports persistence AUC 0.614 for the Gulf — and chose not to apply it where it would count. A referee is entitled to assume persistence reaches AUC ≈0.85+ on this target until shown otherwise, which would make the contribution measured in the paper close to nil.

### M3. No uncertainty quantification anywhere, which makes both the positive and the negative results unsupported.

One 572-day split, ~78 positives, no confidence intervals, no bootstrap, no repeated or rolling-origin splits, no leave-one-year-out despite citing it. Reviewer estimates (Hanley–McNeil, n₁ = 78, n₀ = 494): AUC 95% CI ≈ **[0.85, 0.95]**; precision 48/65 → **[0.62, 0.83]**; recall 48/78 → **[0.50, 0.72]**; the dispatch variant's 8/11 → **[0.43, 0.90]**. The authors should compute these exactly, but the widths are not in doubt.

Two consequences they will not like. First, Table III's first row — *"Add salinity, pH, O₂, pressure … AUC +0.009 … dead"* — is a change well inside the noise band that has been given a verdict with no test; so is "0.899 → 0.880". The negative-results section is therefore exactly as unsupported as the positive claim it is meant to counterbalance, which undercuts Strength 2. Second, "8 of 11" is being reported to two significant figures from a sample that cannot distinguish 40% from 90%.

### M4. The 10/10 claim has no null model and, on the paper's own numbers, is close to uninformative.

§VI-A: *"all ten major episodes (peak ≥ 35 µg/L) were flagged before onset"*. §VI-B: *"it is measured over a 30-day look-back"*. From Table II the alert rate is 0.615 × 0.136 / 0.739 ≈ **11.3% of days**. An alert generator firing at random on 11.3% of days clears a 30-day window with probability 1 − (1 − 0.113)^30 ≈ 0.973 per episode, so it would flag all ten with probability ≈ **0.76**. A claim that a coin-flipping alarm achieves 76% of the time is not evidence of predictive skill.

What would be evidence: the number of false alerts in the 30 days preceding each onset; alert precision restricted to the pre-onset window; and the same statistics for persistence. None is reported. The "median first alert 10 days (range 2–30)" statistic needs to be replaced, not merely caveated.

There is also a horizon contradiction. §V-D says the model outputs *"a calibrated probability `p` of onset within the forecast window"* — but the window is **never defined in the text**, and Fig. 4's own panel reads *"No bloom signal inside the 7-day forecast window"*. You cannot have a 30-day first alert from a 7-day window; at day −30 an alert concerns an onset at day −23 that never happened. Either the window varies, or the metric is mislabelled, or both.

### M5. The cost pair — the paper's third contribution — is asserted, unevaluated, and contradicts §V-A.

§V-A: *"No plant operator data is used in this study."* §V-D: *"With the plant's own numbers this yields `p* ≈ 9%`."* Whose numbers? No plant participates, no cost data is presented, no derivation is given. `p* = 0.09` implies C_miss ≈ 10.1 × C_alarm, which sits badly with the paper's own §II-B evidence that a bloom removes *"roughly 28% of daily production"* for weeks — that ratio implies a far smaller `p*` than 9%.

Worse, the threshold is never evaluated *as a decision*. There is no expected-cost or regret calculation, no comparison against always-act, never-act, or persistence-triggered policies, and no sensitivity sweep of `p*` across plausible cost ratios. As submitted, Contribution 3 is a textbook threshold restated, with zero evidence that it improves any operating outcome, and it is not cited to the decision-theoretic literature that owns it (see M9).

### M6. The paper's own figure contradicts its stated availability guarantee.

§III-A: *"when inputs do not meet a coverage requirement the system reports the forecast as unavailable rather than interpolating, because an uncalibrated probability would invalidate the decision rule that consumes it."*

Fig. 4 displays *"Normal — No bloom signal inside the 7-day forecast window"* beside *"latest pier reading 2026-08-11 · feed 109 days behind"* and *"301 station-days · 57% coverage"*. That is a confident forecast emitted on a feed that is 109 days stale at 57% coverage — precisely the failure mode the design claims to prevent. Either the screenshot is unrepresentative and should be replaced, or the guarantee is false and §III-A must be withdrawn.

### M7. Single-site validity is asserted away rather than tested, and the abstract overclaims because of it.

Four stations are pooled into one 572-day holdout with no per-station results, no station names, no coordinates, no split dates. The reporting unit is ambiguous: 572 calendar days pooled over four stations is 2,288 station-days, and nowhere does the paper say whether precision and recall are per day or per station-day. Fig. 4 adds a third accounting — "301 station-days · 57% coverage".

The construct-validity problem is conceded in §VII: *"a station on a pier 35 km up the coast is not the intake"*. Yet the abstract claims the system *"estimates the probability of bloom onset at the intake"*. Those two sentences cannot both stand; the abstract must say "at a pier 35 km from the intake". And a chlorophyll 90th-percentile crossing is not a harmful algal bloom: the record contains *"weekly species and toxin counts"* (§V-A) which are never used, so the paper predicts a chlorophyll anomaly and calls it a HAB throughout, including in the title.

### M8. Fig. 1 does not show the architecture the text describes.

§III-C: *"Fig. 1 shows the processing architecture. An ingest layer … a validation layer … a feature layer … a scoring layer … The decision layer … and a logging layer …"* The supplied `fig_arch.png` is an unlabelled 3-D illustration — a moored probe, a satellite, two translucent cubes, a monitor — containing **no text whatsoever**. None of the six layers appears, so the caption's specific claim (*"no arrow returns from the decision layer to plant control"*) is unverifiable. Replace with a labelled two-column block diagram of the six stages, or delete the figure and the paragraph.

### M9. Novelty is thin and unpositioned.

The claimed contributions are: a requirements document for an undeployed system; a threshold from 1970s decision theory, uncited; and a negative result. §II-C introduces `p*` with the words *"the classical solution is the cost–loss ratio"* — and cites nothing, so the reader cannot tell what is reused and what is new. There is no citation to Richardson, Murphy, or any cost–loss/cost–benefit verification literature, and no citation for AUC, PR-AUC, CUSUM, or probability calibration, despite the paper resting on all five.

The competitive claim is also unexamined. §II asserts *"none of those systems is a decision system"* without benchmarking against a single one on the same data. And Fig. 4's own panel lists *"NOAA C-HARM toxicity nowcast"* among the system's inputs — a published operational nowcast for this exact coast. The text never mentions C-HARM, never says whether it enters the feature set (if it does, the paper is partly reporting someone else's forecast), and never compares skill against it. That omission will be the first question at the session.

### M10. Reproducibility is not met, in a paper whose selling point is methodological rigour.

Missing: station identifiers, dataset DOIs (SCCOOS/CALOOS appear only inside a screenshot), feature count and list, hyperparameters, random seeds, library and version, code or artefact link, exact split dates, per-class counts in train, the definition of "major"/"medium" in the labelling section, and the number of features before and after the ablations. Nothing here could be re-run. The six-page limit is not a defence: half a column of this would fix most of it, and Sections III–IV currently spend two pages on artefacts that cannot be verified either.

### M11. Reference base is too thin for the claims made, and the cross-references are broken.

Fourteen references across six literatures — decision theory, HAB forecasting, desalination, ML evaluation, requirements engineering, HCI. Decision theory gets zero. That is not a stylistic quibble: M5 and M9 exist because the relevant literature was never consulted.

Separately, the section cross-references are systematically wrong from §IV onward, apparently because the interface section was inserted after the references were written:

| Location | Says | Actually |
|---|---|---|
| Contribution 2 (§I) | "Section V-A" | Results A is **VI-A**; V-A is "Data" |
| Contribution 3 (§I) | "Section IV-E" | **no such subsection**; cost rule is V-D |
| Contribution 4 (§I) | "Sections V-C, V-D" | negative results are **VI-C, VI-D** |
| §III-A | "the ablation in Section V-C" | **VI-C** |
| §II-C | "our own Gulf replication (Section V-D)" | **VI-D** |
| §VII | "the transfer results in Section V-D" | **VI-D** |

Four of the paper's five pointers to its own evidence land on the wrong section, including one that does not exist.

---

## 4. Minor weaknesses

1. **`C_alarm` is defined twice, differently**: "the cost of a false alarm" (§II-C) and "the cost of an unnecessary response" (§V-D). Pick one; these are not the same thing (a false alarm costs operator time, an unnecessary response costs chemicals and lost production).
2. **Equation (1) is presented as an equality but used as a decision boundary** ("recommends action when `p > p*`"). Write it as a rule, and state the tie-breaking convention.
3. **Undefined terms**: "forecast window" (never defined — see M4), "medium episodes" (used in Table II, never defined), "coverage requirement" (§III-A, no number), "drift parameters" (§V-B, never mentioned again).
4. **"Major" is defined twice, incompatibly**: 51 of 68 episodes are major in §V-A; major means "peak ≥ 35 µg/L" in §VI-A, introduced there for the first time.
5. **Table I does not add up.** §III-B says 86 requirements comprising 8 interfaces and 31 functional; 8 + 31 = 39, leaving 47 unclassified. Table I's rows sum correctly to 31, so the other 47 are invisible. Also, the "Total functional" row has no rule above it.
6. **Table II mixes units in one column** (proportions, counts, a ratio, days, a range) and the "Median first alert (majors)" row is visibly misaligned relative to the others.
7. **Table III contains a non-direction.** "Stacking ensemble / leakage found / rebuilt, no gain" is not a modelling direction. More importantly, the discovery of leakage demands its own paragraph — what leaked, how it was found, what the fix was, and why the headline model is immune. A reader will otherwise assume the reported AUC is contaminated. This is currently the most alarming single line in the paper and it gets six words.
8. **The satellite story is internally inconsistent.** §V-C (features) says *"Satellite and sea-surface temperature products enter as contextual and lead-time features"* (present tense, in the model); §VI-C says *"Merging satellite observations into the model decreased AUC from 0.899 to 0.880"* (so they are not in the model); §III-A says satellite "supplies context rather than the onset signal". Three incompatible statements. State exactly which features the final model consumes.
9. **4-minute sampling is never aggregated to daily in a defined way** — mean, max or percentile? This materially changes the label and the features.
10. **"Thirteen years (2013–2026)"** — 2026 is incomplete at submission (the artefact is dated Nov 2026). Say "2013 through <month> 2026".
11. **Fig. 4's metric values are cut off by the bottom edge of the screenshot.** The caption says the four readings *"are meant to be compared at a glance"*; in the published figure the numbers are not visible at all. Recapture the panel.
12. **Figs. 5 and 6 (English and Arabic landing pages) earn their space poorly.** They are marketing pages, not the decision interface; ~0.6 page of a 6-page paper for two screenshots of copy that does not bear on any claim. Fig. 6's caption claims Latin identifiers "keep their orientation" — that claim is checkable in the image and should be pointed at explicitly (arrow or inset).
13. **Fig. 2's internal labels are below legible size** at `\columnwidth` (source is 1085 px wide for a 3.5 in column). Redraw at larger type or promote to full width.
14. **The title has a hard line break** leaving "Response at Seawater Desalination Intakes" alone on a line with a different indent. Remove the `\\`.
15. **"*izdihar tahlabi*"** is transliterated but the Arabic script never appears, in a paper whose localisation section argues that terminology choice is a design decision. Show the script once.
16. **"informal conversations with more than five practitioners"** (§VII) is presented as a finding that "constrains the product more than any modelling result does". "More than five" is not a number, there is no protocol, no recruitment description, and no statement that human-subjects review was obtained. Either report it properly (n, role, date, questions) or downgrade it to an anecdote.
17. **No CI on the Gulf null.** "0.545 vs 0.614" without n, without intervals, verdict "no skill". The verdict may well be right; it is not established by the numbers shown.
18. **"57.8% precision at 5.35 times enrichment"** (§VI-D) — no n, no AUC, no false-alarm count. Uninterpretable as written.
19. **Reference defects**: [4] has a 2026 DOI but no volume/pages; [8] is keyed `pierson2023` and cited in text as "Pierson et al." but the first author is Lin — and the sentence it supports (*"leave-one-year-out validation can expose instability"*) should be re-checked against the actual paper; [11] missing volume/pages; [13] missing volume/pages; [9] missing year and DOI; [14] is a bare URL with no access date. Also check that [13] (Chen et al., "Explainable deep learning identifies patterns and drivers of freshwater harmful algal blooms") actually reports *"a 22.5% negative-transfer rate across sites"* — the title does not suggest a cross-site transfer study, and this citation carries the whole §II-C transfer argument.
20. **Page 5, right column, has a large vertical gap** before "C. Negative results", and page 6 ends with a stranded last line. Float placement / `\balance` needs attention.

---

## 5. Recommendation

**Reject.**

The problem is well chosen, the negative-results discipline is admirable, and there is a publishable paper in this material — but not this one. Three things make acceptance impossible as it stands:

1. **The central measurement is not defined tightly enough to be checked, and the numbers as printed do not close** (M1). A 13.6% positive rate over 572 days cannot be produced by the onset definition the paper states, given 68 episodes in 13 years. Until that is resolved, the headline AUC 0.899, the precision/recall pair, the 10/10 claim and the operating point all refer to a quantity the reader cannot identify. A reviewer cannot recommend publication of a number that fails its own arithmetic.
2. **There are no baselines and no uncertainty** (M2, M3). A single holdout with no competing predictor and no interval is not, in 2026, a result — it is an observation. The paper applies a persistence baseline to the *site where it loses* and not to the site where it wins, which a referee will read as selective.
3. **The one novel element — the cost-aware layer — is unevaluated, unsourced, and contradicted by §V-A** (M5). The contribution list promises a decision rule; the paper delivers a threshold formula with a number whose provenance is denied two sections earlier, and no cost accounting anywhere.

Against that, the paper is honest, clearly written, and the authors have already done most of the hard work. This is a reject-with-encouragement-to-resubmit, not a reject-because-the-idea-is-bad.

---

## 6. What would move this to Accept

In priority order. Items 1–5 are gates; 6–9 are expected of any accepted paper; 10 is editorial.

1. **Fix the label and print the confusion matrix.** State the exact target, whether it is per-day or per-transition, the positive count in train and holdout, the number of distinct episodes in each, and the aggregation rule from 4-minute to daily. Report TP/FP/TN/FN rather than derived percentages, so the reader can verify every figure in Table II. If the target turns out to be per-day-in-bloom, retitle and reframe the paper around in-bloom-day discrimination — or rebuild the label as a transition and re-run. (M1)
2. **Add a baseline table on the same holdout**: persistence, seasonal climatology, logistic regression on identical features, the raw percentile rule, and NOAA C-HARM where it covers the period. State whether C-HARM is an input. Report the AUC and precision/recall deltas with intervals. If the margin over persistence is small, say so and re-pitch the contribution as the decision layer rather than the forecast. (M2, M9)
3. **Add uncertainty everywhere**: bootstrap CIs on AUC, PR-AUC, precision, recall and episode-level detection; a rolling-origin or leave-one-year-out evaluation to show the single split is not lucky; per-station results. Then withdraw or re-qualify the verdicts in Table III that fall inside the noise band. (M3)
4. **Replace the 10/10 claim with a false-alarm-aware statistic**: false alerts within each 30-day pre-onset window, precision restricted to pre-onset windows, and the same quantity for the persistence baseline. Define "forecast window" in the text and reconcile it with the 7-day label in Fig. 4. (M4)
5. **Source or remove the cost pair.** Give the actual `C_alarm` and `C_miss` with their derivation (or an explicit unit-cost assumption table), a sensitivity sweep of `p*` over the plausible range, and an expected-cost comparison against always-act, never-act and persistence-triggered policies. Delete "the plant's own numbers" unless a plant supplied them — §V-A currently contradicts it. (M5)
6. **Make the paper re-runnable**: station IDs and coordinates, dataset DOIs, exact split dates, feature list and count, hyperparameters, seeds, library versions, and a public artefact (code + derived feature table). (M10)
7. **Reconcile the design narrative with the artefacts**: replace Fig. 1 with a labelled six-stage diagram; recapture Fig. 4 so the four metric values are visible *and* so it does not show "Normal" on a 109-day-stale, 57%-coverage feed while §III-A promises the opposite; state plainly which features the final model uses (satellite in or out); drop Figs. 5–6 or replace them with the actual decision panel and an annotated Arabic counterpart. (M6, M8, minor 8, 11, 12)
8. **Cut Sections III and IV to roughly one page** and use the recovered space for the baseline table, the calibration plot, the cost sensitivity and the leakage post-mortem. The 86 requirements, 14 use cases and two landing-page screenshots are documentation for a system with no deployment and no users; they are not evidence. Describe the leakage episode properly — it is currently six words and it is the line that most threatens the main result. (M11, minor 7)
9. **Repair the scholarship**: cite the cost–loss literature (Richardson; Murphy) for Contribution 3, and the calibration/CUSUM/ROC methodology the paper depends on; verify the Chen et al. transfer figure; fix reference keys, volumes and dates; add 8–12 references so that a 6-page paper spanning decision theory, forecasting, ML evaluation and HCI has something under each heading. (M9, M11, minor 19)
10. **Editorial**: correct the four broken section cross-references (V-A→VI-A, IV-E→V-D, V-C/V-D→VI-C/VI-D); fix the title line break; align Table II's Value column; add the missing rule above "Total functional" in Table I and account for the 47 unclassified requirements; define `C_alarm` once; define "medium"; state the sampling-to-daily aggregation; correct the abstract's "at the intake"; report the practitioner conversations properly or demote them to an anecdote; fix the page-5/6 whitespace.

---

### Note to the authors

The negative-results framing is the paper's best idea and its weakest execution: you hold your own satellite narrative to a persistence baseline and hold your headline model to nothing. Apply the standard you set for the Gulf null to California and this becomes a paper worth arguing with rather than one that has to be taken on trust.
