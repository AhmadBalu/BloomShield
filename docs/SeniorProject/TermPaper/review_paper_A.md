# Reviewer-A benchmark: BloomShield vs. published comparators

Scope: hostile-but-fair read of `main.tex` (6 pp., 6 figures, 14 references) against
eight peer-reviewed papers in (a) HAB forecasting with ML, (b) desalination-intake HAB
risk, (c) cost–loss decision rules in environmental early warning. Every comparator
below was verified through Crossref metadata (DOI resolves, title/venue/year confirmed);
no citation or number in this file is reconstructed from memory.

Paper under review reports: AUC 0.899, PR-AUC 0.703, precision 73.9 % at 61.5 % recall,
10/10 major episodes flagged, 572-day strict temporal holdout, 4 California shore
stations, 2013–2026, 68 episodes. No baseline, no confidence interval, no calibration
figure, 14 references, 6 of 14 references dated 2026.

---

## 1. Comparator table

| # | Paper (verified DOI) | Setting / task | Baselines compared | Uncertainty reported | Ablation / control | Refs | How the contribution is framed in the abstract |
|---|---|---|---|---|---|---|---|
| 1 | Izadi et al., *Remote Sensing* 13(19):3863, 2021 — `10.3390/rs13193863` | Satellite (MODIS ocean colour) → *K. brevis* abundance, Florida; 1–11 day horizon | Three ML families head-to-head (XGBoost, RF, SVM) + 11 spatio-temporal model variants | Model-comparison metrics (R², RMSE) only; no CI language in abstract | 3-day composite windows vs. single-day; cloud-gap handling — i.e. a data-availability ablation | **114** | "addresses two main shortcomings of earlier models: (1) the paucity of satellite data due to cloudy scenes and (2) the lag time…" — contribution = fixing named deficiencies of prior models |
| 2 | Liu et al., *Water Research* 219:118591, 2022 — `10.1016/j.watres.2022.118591` | Chlorophyll forecasting, hourly/daily/monthly; two lakes (Mendota, Tuesday) | LSTM, DNN, **ARIMA** (classical statistical baseline present) | Reports effect as **"41 % ± 8 %"** — an explicit uncertainty band on the headline gain | Decomposition on/off; single-step vs. multi-step; second lake as transfer test | **59** | "an advanced time-frequency wavelet analysis technique was introduced to enhance the prediction accuracy of LSTMs" — contribution = measured % error reduction vs. named baselines |
| 3 | Xu et al., *Water Research* 283:123800, 2025 — `10.1016/j.watres.2025.123800` | Algal dynamics forecasting via CEEMDAN decomposition + ensemble of 4 ML models | Standalone ML (e.g. LSTM) without decomposition; ensemble vs. single best | Average R² gain (+63 % validation) reported; no CI in abstract | Two-stage ablation: decomposition on/off, then ensembling on/off | **64** | "given their inherent complex time-frequency characteristics, capturing the dynamics… remains an ongoing challenge" — gap-first framing |
| 4 | Ding et al., *Marine Pollution Bulletin* 178:113567, 2022 — `10.1016/j.marpolbul.2022.113567` | Seasonal (1–2 month lead) HAB risk class, East China Sea, from March SST | Two threshold rules (SST level; SST rate) validated against a **k-means classification** reference | Accuracy 85 %, **kappa 0.69** (agreement statistic rather than CI) | Two competing predictors compared; threshold sensitivity implied | **66–69** | "A simple method of HAB risk assessment was therefore proposed" — contribution = simplicity + long lead time, honestly scoped |
| 5 | Early-warning scheme, *Frontiers in Marine Science* 736262, 2021 — `10.3389/fmars.2021.736262` | Satellite ocean colour + Lagrangian particle tracking → HAB risk maps, England | Compared against satellite-only coverage (the Lagrangian step is the treatment) | Qualitative ("significantly improve the coverage") | With/without Lagrangian advection | **32** | "Combining Lagrangian trajectories and satellite observations provides a novel basis…" — method-novelty framing |
| 6 | Kwon et al., *Desalination* 600:118505, 2025 — `10.1016/j.desal.2024.118505` | Hyperspectral imaging + deep learning; correlates algal organic matter with **fouling indices** at desalination-relevant scale | Deep-learning regression against measured fouling indices | *Abstract not retrievable without subscription; metadata verified only — no claim made here* | — | **69** | Title-level contribution: linking AOM spectra to fouling indices (i.e. the desalination-relevant quantity, not chlorophyll) |
| 7 | Pindilli & Loftin, *Frontiers in Environmental Science* 805165, 2022 — `10.3389/fenvs.2022.805165` | **Value of information** of a cyanoHAB early warning for reservoir management, Kansas | Bayesian decision tree vs. status-quo (no-warning) management | Scenario/enumeration of outcomes and values; not sampling CI | Value computed for 2-day-earlier warning vs. current practice | **36** | "estimating the potential value of information of an early warning system can inform and support… management decisions" — contribution = a *value* number, in dollars |
| 8 | Laugesen et al., *HESS* 27:873, 2023 — `10.5194/hess-27-873-2023` | Cost–loss / relative economic value (REV) for probabilistic streamflow forecasts; introduces RUV | **REV** itself is the baseline; shows REV is a special case of RUV | Cost–loss ratio swept across its range rather than a single operating point | Assumption relaxation: binary → multi-outcome decisions | **74–90** | "current forecast value methods have critical limitations" — contribution = fixing a named limitation of the dominant metric |

### What the table says about BloomShield

- **Every** forecasting comparator (1–5) reports at least one named alternative method
  with a delta. BloomShield's Table I reports ten numbers against **zero** baselines.
- Comparators carry 32–114 references. BloomShield carries 14, of which 4 are
  web pages / manuals, and **none** is a cost–loss or forecast-value methods paper —
  even though Eq. (1) is the paper's second contribution.
- Two comparators (2, 8) treat uncertainty as part of the result (an ± band; a swept
  cost ratio). BloomShield reports a single operating point, p\* ≈ 9 %, with no cost
  inputs and no sweep.
- Papers that lead with a decision framing (7, 8) quantify the decision in monetary or
  utility terms. BloomShield asserts p\* ≈ 9 % "with the plant's own numbers" while
  §V-A states "No plant operator data is used in this study" — a contradiction a
  reviewer will find on the second read.

---

## 2. Ranked rejection-risk list (most likely first), with the exact fix

**R1 — No baseline anywhere in the results. (Near-certain reject cause.)**
Table I compares BloomShield only to itself. AUC 0.899 is uninterpretable without
persistence ("tomorrow = today"), seasonal climatology, and a trivial learner on the
same features. The paper even computed a persistence baseline for the Gulf null
(0.614) and then omitted one for California.
*Fix:* add a `Baselines` table on the identical 572-day split — persistence, seasonal
climatology, logistic regression on the same feature row, and the satellite-merged
variant — with AUC, PR-AUC, precision/recall at p\*. Lead with the margin over
persistence, not the absolute AUC.

**R2 — No confidence intervals and no significance test on a single 572-day block.**
The holdout has ~78 positive days and 12 events; AUC 0.899 could plausibly be 0.83–0.94.
A reviewer will call this a point estimate from one arbitrary split.
*Fix:* 1,000-rep **block bootstrap over episodes** (resample events, not days — days are
autocorrelated) giving 95 % CIs for AUC, PR-AUC, precision, recall; DeLong test vs. the
persistence baseline. One sentence + one table row.

**R3 — The cost–loss contribution is unevaluated and internally inconsistent.**
p\* = 9 % implies C_alarm/C_miss ≈ 0.1, which is asserted, not sourced; there is no
sensitivity to the cost ratio, no monetary value calculation, and no citation to the
cost–loss/REV literature (comparators 7 and 8 exist precisely for this). §IV-D says "the
plant's own numbers", §V-A says no plant data was used.
*Fix:* relabel the cost pair as *illustrative*, cite the REV/value-of-information
literature, and add a **relative economic value curve** over C/L ∈ [0.01, 0.5] (see E2).
State the p\* range (≈1 %–33 %) and where the ranking of models changes.

**R4 — Single region, and the four stations are pooled, so "multi-site" is unproven.**
The paper's own §VII concedes the pier-proxy limitation, but no per-station result is
shown; a reviewer reads one curve, one region, one climate.
*Fix:* per-station table (4 rows) + leave-one-station-out (see E3). If a station
collapses, say so — that is a finding, and the paper already has a negative-results
posture to spend.

**R5 — "Calibrated probability" is claimed but calibration is never shown.**
Eq. (1) is only valid on calibrated probabilities; the paper argues calibration is why
GBT was chosen, then never reports a reliability diagram or Brier score. This is the
single cheapest fix in the list and its absence is conspicuous.
*Fix:* reliability diagram (one small figure or inset), Brier score, ECE; note that p\*
at 9 % sits far in the tail where calibration is worst — show that bin explicitly.

**R6 — Not reproducible: no feature count, no hyperparameters, no code or data statement.**
No library, no tree count, no depth, no learning rate, no feature list, no seed, no
repository. IEEE conference reviewers increasingly reject on this alone for an
ML-contribution paper.
*Fix:* 4-line model spec in a footnote or table (`n_features`, library + version,
n_estimators, depth, LR, early-stopping rule), plus a data-availability sentence
(public station IDs / archive DOI) and an anonymized code link.

**R7 — Reference base is a third of the field norm and misses the paper's own field.**
14 references vs. 32–114 in comparators. Zero citations to cost–loss/REV methods, zero
to operational HAB forecast verification, and the 2026-heavy tail (6 of 14) invites
"preprint-adjacent" suspicion even though the cited DOIs do resolve (verified:
`10.1109/JSTARS.2026.3656470`, `10.1038/s41598-026-42388-0`,
`10.1016/j.ese.2024.100522`).
*Fix:* expand to 35–45; add the cost–loss lineage and 2–3 operational-forecast
verification papers; ensure every 2026 item has volume + article number + DOI.

**R8 — Scope mismatch: ~2 of 6 pages are software artefacts that are never evaluated.**
86 requirements, 14 use cases, context/DFD diagrams and Arabic RTL localization are
process evidence, not results. At an IEEE ML/GRSS or systems venue this reads as a
senior-design report wrapped around a forecasting result.
*Fix:* compress §III–IV to ~1 page (one architecture figure, one requirement-count
sentence, one UI figure), move the rest to a supplement; spend the saved space on R1–R5.
If the decision-layer/UX is the real contribution, then the *evaluation* must be of the
decision (E2), not of the AUC.

**R9 — The event-level claim is close to vacuous as written.**
"10/10 major episodes flagged" with a **30-day look-back** and a 13.6 % daily base rate,
on blooms that persist for weeks, is nearly guaranteed by persistence alone. The
10-day median "first alert" is measured inside that look-back and the paper admits it
"marks the earliest sign the model reacts to".
*Fix:* report event-level **false alarms per season** and the number of distinct alarm
onsets, disclose the look-back in the table caption, and add the persistence-detector
as the event-level baseline (how many of the 10 does "today > seasonal 90th pct" catch?).
State dispatch lead (2–6 days) as the operational claim, since that is the defensible one.

**R10 — The negative-results table is asserted without quantities or uncertainty.**
"Stacking ensemble — leakage found" is the most alarming line in the paper: it tells a
reviewer a leakage bug existed and its blast radius is not described. Deltas (+0.009,
−0.019) have no CIs, so "dead" is not established.
*Fix:* one sentence on what leaked, when it was found, and confirmation that no reported
number came from the leaky pipeline; add bootstrap CIs to the deltas.

**R11 — The "no existing system answers the operator's question" claim is too broad.**
NOAA NCCOS bulletins and the operational literature are dismissed in one sentence;
a reviewer who works on those products will treat this as the paper's weakest assertion.
*Fix:* narrow to "no published system exposes a calibrated cost–loss operating point at
an intake" — which is defensible and is what the paper actually shows.

**R12 — No intake-level validation at all, only a shore station 35 km away.**
Conceded in §VII, but the abstract does not concede it, so the abstract over-promises
relative to the body — a classic desk-reject trigger at venues that read abstracts first.
*Fix:* one clause in the abstract ("evaluated on shore-station proxy records; intake
validation is future work") and one sentence in the Introduction. Cheap credibility.

---

## 3. Three experiments that would most raise acceptance odds

**E1 — Baseline bake-off with paired uncertainty (kills R1 + R2, ~1 day of work).**
Same 572-day split, same features: persistence, seasonal climatology, logistic
regression, RF, XGBoost, satellite-merged. Report AUC / PR-AUC / precision@recall with
block-bootstrap 95 % CIs and DeLong p-values against persistence. If BloomShield beats
persistence by +0.05 AUC with non-overlapping CIs, the paper has a result; if it does
not, the paper needs to pivot its claim to the decision layer (E2) before submission.
This is the experiment whose absence is most likely to end the review.

**E2 — Relative economic value curve instead of a single p\* (kills R3, makes the
cost–loss section a contribution rather than a formula).**
Sweep C/L from 0.01 to 0.5; plot REV of BloomShield vs. persistence vs. climatology vs.
perfect forecast, with the p\* implied by each cost ratio marked. Report expected cost
per season at the plant's illustrative cost pair and the break-even cost ratio at which
the system stops adding value over persistence. This converts "p\* ≈ 9 %" from an
unsourced assertion into the paper's most reviewable, most quotable figure — and it is
the one figure no comparator in the table above has, at an intake, on this coast.

**E3 — Leave-one-station-out + rolling-origin evaluation (kills R4 + R2 jointly).**
Refit 4× leaving one California station out; also run 5 rolling-origin folds across
2013–2026 instead of one holdout. Report mean ± sd of AUC/PR-AUC across folds and the
per-station table. If the variance is small, "strict temporal holdout, single split" stops
being a liability and becomes a robustness claim; if it is large, the paper learns that
before a reviewer does. Rolling origin also answers the standing objection that the
572-day window was chosen after seeing the data.

---

### Verification note
All eight DOIs above were resolved via Crossref and their title, container title, year,
and reference count read from the registered metadata. Abstract-derived statements
(baselines, uncertainty, framing) come from the registered abstract or open full text
for items 1–5, 7, 8; item 6 (Desalination) is metadata-only and is marked as such in the
table. No figure in this document is estimated or paraphrased from an unread source.
