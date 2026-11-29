# Review C — slides 9–13 (Proof, Honesty, Moat, Roadmap, Team/ask)

**Reviewer scope:** slides 9–13 only. Audience: academic judges, Effat University.
**Method:** every number re-derived from the repository, not from the slide. The champion model was
re-trained from scratch (`train_champion.py`, deterministic, 48 s) to confirm the headline figures
reproduce.

**Sources of truth used**

| Ref | Path | What it gives |
|---|---|---|
| A | `webapp/public/model.json` → `trained_on`, `metrics`, `claims` | deployed model, the numbers bloom-shield.com shows |
| B | `machine learning/bloom-onset-poc/train_champion.py` L42, L120–125, L155–170 | recipe + metric + claim definitions |
| C | `machine learning/bloom-onset-poc/data/bloomshield_champion.joblib` | frozen artefact (`claims`, `metrics`) |
| D | `machine learning/case_studies/CASE_STUDY_CALIFORNIA.md` | narrative case study (§4 L37–59, §5 L61–63, §6 L65–75, §8 L83–87) |
| E | `machine learning/case_studies/CASE_STUDY_SAUDI_GULF.md` L30, L41, L67–77 | Gulf null, autocorrelation, mask correction |
| F | `docs/SeniorProject/TermPaper/main.tex` L41–43, L355–432 | paper tables and text |
| G | `machine learning/sensing/SAUDI_SENSING_STACK.md` L10, L52, L71, L83 | what a Saudi intake actually measures |
| H | `docs/problem/THE_CASE_FOR_BLOOMSHIELD.md` L275–281, L306–322 | do-not-say list |

**Reproduction result (run this in the defence if asked):**

```
$ python3 train_champion.py
onset_auc: 0.8987 | onset_pr_auc: 0.7031 | onset_precision_at_9: 0.7385 | onset_recall_at_9: 0.6154
claims: {'majors': 10, 'majors_caught': 10, 'medium': 2, 'medium_caught': 2,
         'periods': 12, 'periods_covered': 12, 'median_lead_days': 10, 'lead_range': [2, 30]}
```

Byte-identical to A and C. **The slide 9 numbers are real and reproducible.**

---

## 0. The one defect that matters more than any slide

The repository contains **three result files with three different holdout scores.** Only one is the
model the deck describes.

| File | AUC | Precision | Recall | Bloom days | Median lead |
|---|---|---|---|---|---|
| `data/bloomshield_champion.joblib` / `webapp/public/model.json` (the champion) | **0.8987** | **73.9%** | **61.5%** | — | **10 d** |
| `data/test_period_predictions.csv` (legacy) | 0.8732 | 61.0% | 60.3% | 32 | 12 d |
| `dashboard_data.json` (legacy dashboard export) | 0.8868 | 69.4% | 55.8% | 27 | — |

(Computed with sklearn from the files themselves; `precision_score`/`recall_score` at the stored
`alert` column, AUC on `prob` vs `actual_onset`.)

The deck is right and the two exports are stale — but a judge who opens `data/` gets 61% precision,
and CASE_STUDY_CALIFORNIA.md §4 L42 quotes "median 12 d" straight from the stale CSV while §6 L75 and
the paper say 10 d. That is an inconsistency the team is handing to its own examiner.

**Fix (before printing anything):** regenerate `test_period_predictions.csv` and `dashboard_data.json`
from the champion, or move both to `data/legacy/` with a one-line README. Then make
CASE_STUDY_CALIFORNIA.md L42 read 10 d, and delete the "reproduced from `data/test_period_predictions.csv`"
claim in L42 — today that sentence points at a file that gives 12 d and 0.873.

---

## 1. Slide 9 — Proof

| Claim on slide | Verdict | Evidence | Exact replacement |
|---|---|---|---|
| kicker "572 days never used" | **VERIFIED** | A `n_holdout: 572`, `holdout: 2024-08-12..2026-08-11`; B L42 `CUTOFF = 2024-08-11`; F L350 | "572 days held back" — "never used" reads as data you discarded, not data you tested on |
| "Ten of ten major blooms, flagged before onset." | **VERIFIED, but undefined on the slide** | C `majors: 10, majors_caught: 10`; F L362, L379 | "Ten of ten major episodes flagged before onset." Add the definition in the stat label (row 4) |
| AUC 0.899 | **VERIFIED** (0.8987) | A/C `onset_auc: 0.8987`; reproduced | Keep 0.899. Label must say **where**: "AUC · 572-day holdout · Newport Beach pier, California" |
| "10 d — median warning before a major episode" | **VERIFIED as a median, and the range is missing** | C `median_lead_days: 10`, `lead_range: [2, 30]`; F L381–382 | "10 d · median first warning (range 2–30 d)". It is **not** a 10-day lead; it is a median over 10 episodes spanning 2 to 30 days |
| 73.9% precision at 61.5% recall | **VERIFIED** (0.7385 / 0.6154) | A/C; F L375–376 | Keep. Add "vs 13.6% base rate" (F L377) — the ratio is the argument, not the raw precision |
| "10/10 major episodes caught" | **VERIFIED, and it is the weakest stat on the slide** | C; see §1.1 below | "10/10 major (peak ≥35 µg/L) · 2/2 medium" |
| footnote "No threshold or feature was selected on these days" | **VERIFIED** | B L42, F L350–351; threshold 0.09 and p90 both fixed on train | Keep verbatim. Add one clause: "The alarm is on ~11% of these days — the evidence is the 5.4× enrichment, not the 10/10" |

### 1.1 The 10/10 is nearly free, and a judge will work that out

At the operating point the alarm fires on roughly **11% of holdout days** — about 64 of 572, implied
by 73.9% precision at 61.5% recall over 77 onset days (the legacy export has 77 alerts, 13.5%). If
alerts were placed at random at that rate, the probability that a 30-day pre-onset window contains at
least one alert is

`1 − (1 − 0.112)^30 = 97.2%`  (98.7% at the legacy file's 13.5%)

So **10 of 10 is close to the expected outcome of a noisy alarm, not proof of skill.** Worse: two of
the ten leads hit the 30-day cap (`2025-06-16`, `2025-08-30`), which means the alarm had already been
on for 30+ days — most likely the tail of the previous episode. The median of 10 d is therefore
mildly optimistic.

This is survivable if the presenter says it first. What carries the slide is: **73.9% precision at
61.5% recall against a 13.6% base rate (5.4× enrichment)**, and the DISPATCH tier — **73% precision,
8 of 11, lead 2–6 d on the four largest events** (D L44, F L392).

**Suggested stat block for slide 9:**

```
572 days held back · California

0.899   AUC · strict temporal holdout, Newport Beach pier
10 d    median first warning (range 2–30 d)
73.9%   precision at 61.5% recall · 5.4× the 13.6% base rate
10/10   majors (peak ≥ 35 µg/L) · plus 2 of 2 medium
73%     DISPATCH precision (8 of 11) · 2–6 d on the four largest

No threshold, feature or horizon was chosen on these days.
The alarm is on ~11% of them. The evidence is the enrichment, not the 10/10.
```

### 1.2 Two episodes the deck cannot name, and one table that contradicts it

The 12 holdout episodes are label-derived (chlorophyll only), so they are model-independent and
reproducible from `test_period_predictions.csv`. Ten have peak ≥35 µg/L:

| Onset | Peak µg/L | Onset | Peak µg/L |
|---|---|---|---|
| 2024-08-23 | 49.3 | 2025-06-16 | 48.9 |
| 2024-10-02 | 43.0 | 2025-08-30 | 44.6 |
| 2024-11-09 | 40.0 | 2025-11-13 | 44.1 |
| 2025-03-09 | 44.5 | 2026-03-11 | 35.5 |
| 2025-04-21 | 47.2 | 2026-05-20 | 47.8 |

Medium (counted, not claimed): 2024-09-29 (16.3), 2025-05-19 (25.7).

CASE_STUDY_CALIFORNIA.md §4 L50–59 prints a **different** 8-event table that starts in June 2025,
omits the four 2024 events, contains peaks of 0.5–2.0 µg/L labelled "major", and marks M2 as "the
only true miss". It is a stale label vintage. If a judge compares the deck's 10/10 with that table,
the deck loses. **Delete or relabel the table as "earlier label vintage, superseded"; do not show it
beside slide 9.** Same for §5 L63, whose parenthetical "M2 … is the only true miss" contradicts
"10 of 10" in the same sentence.

---

## 2. Slide 10 — What didn't work

| Row / claim | Verdict | Evidence | Exact replacement |
|---|---|---|---|
| "Four extra sensors (salinity, pH, O₂, pressure) · AUC +0.009 · dead" | **VERIFIED** | D L69 "Expanded SCCOOS channels … +0.009 AUC → dead"; F L399, L414 | Keep. Tighten result to "+0.009 AUC · no change at the operating point" — the raw +0.009 invites "so it helped?" |
| "Stacked ensemble · leakage found · no gain" | **VERIFIED** | D L71 "AUC 0.979 → leakage caught, rebuilt, no real gain"; F L415 | "0.979 was a leak · we found it · rebuilt, no gain". "leakage found" without the 0.979 loses the best part of the story |
| "Satellite ocean colour merged into the model · 0.899 → 0.880 · dead" | **VERIFIED but the tested thing was not a full merge** | D L73 "**Partial sparse** satellite merge into the model: 0.899→0.880"; F L401, L416 | "Partial satellite merge (27% of days had data) · 0.899 → 0.880 · dead". 1,038 valid satellite days of 3,887 station-days = 26.7% (D L23, L21) |
| "Satellite-only model on Gulf water · 0.545 vs 0.614 · no skill" | **VERIFIED, but the n and the mask are missing** | E L72 `ocean-masked, chl only | 217 d | 0.545 | 0.614`; D L87; F L417, L423–428 | "Satellite-only, Gulf · 0.545 vs 0.614 persistence · n = 217 d, ocean-masked · worse than 'tomorrow = today'" |
| "lag-1 autocorrelation 0.24 from orbit against 0.83 at a shore station" | **VERIFIED, ambiguous referent** | F L427–428; E L30 (0.83 = Newport pier), E L41 (0.24 Gulf satellite) | "…0.24 from orbit against 0.83 at the California shore station". As written a judge may hear "a Gulf shore station", and there is none |
| "That last row is the important one" | **OVERSTATED** | The Gulf null tests satellite-only, not the product; the product's claim is the intake record | "That last row is why the intake record, not the satellite, is the product." |

### 2.1 The vulnerability hidden in the Gulf null

E L71–72 shows the unmasked run scored **0.551 against 0.534 persistence — i.e. it beat persistence.**
The masked run reversed that (0.545 vs 0.614). A sharp judge will say "your null is a masking
artefact." The answer is strong, but only if the presenter knows it: the mask removed **31% of pixels
that were on land**, which had inflated the box mean from 2.35 to 4.12 µg/L (E L63–65). On a box mean
built partly from land pixels, persistence looks artificially good. Neither variant shows deployable
skill, and the autocorrelation (0.24) explains why. Put "ocean-masked, after we found 31% of pixels
were on land" on the slide, or expect the question.

---

## 3. Slide 11 — Moat

**Verdict on the headline: not defensible as written.** "Almost nobody has the record" is an
unprovable market claim: the team has no census of plant records, and the paper's own limitation
section says five+ practitioners rejected the framing (F L445–448). The deeper problem is the one a
judge will find in ten seconds:

> "If the moat is the plant's record, the **plant** owns the moat. It can hand that record to any
> vendor — including one with a better model. What exactly do you own?"

As written, slide 11 answers "nothing". It needs to be rebuilt around **time-to-decision and joint
calibration**, not exclusivity. Recommended replacement, claim by claim:

| # | Current | Problem | Replacement |
|---|---|---|---|
| Headline | "Anyone can train the model. Almost nobody has the record." | unfalsifiable, and concedes the model is commodity | **"Anyone can train the model. The record and the calibration are the product."** |
| 01 The record | "Twelve to twenty-four months of intake, dosing and cleaning history. It can't be scraped, bought or synthesised." | "almost nobody has it" is a market claim; "can't be bought" is false (a plant can buy a consultant) | **"The record. 12–24 months of intake, dosing and cleaning history from one plant. Public data cannot substitute — we measured that: satellite-only on Gulf water scored 0.545 against 0.614 persistence."** (E L72 — this is the provable version of "nobody has the record") |
| 02 The calibration | "A competitor with a better model and no cost pair still can't issue a decision." | true but reads as trivia; needs the mechanism | **"The calibration. The cost pair is agreed with the plant's operations team, not guessed. Until it exists the system shows a probability and says no threshold is available — so a better model alone still cannot say act or wait."** (this is a product-architecture fact, testable in the demo, and slide 6 already says it) |
| 03 The audit trail | "That's what makes a regulator accept it" | unverified — no regulator has accepted it | **"The audit trail. Every recommendation, every override, every reason, written at the moment of the decision. A dashboard added later cannot reconstruct it — it has to be in the path from day one."** |
| — new 04 | absent | the honest moat is time | **"The clock. A competitor starting today needs one plant's 12–24 months of history plus a bloom season before it can calibrate a single threshold. That is the lead time we are buying — not secrecy."** |

Rule for the presenter: if pushed, concede immediately that the model is reproducible
(`train_champion.py` is 235 lines) and that the advantage is **being first with a plant's record and
its cost pair**. That concession is what makes the other three claims credible.

---

## 4. Slide 12 — Roadmap

| Claim | Verdict | Evidence | Fix |
|---|---|---|---|
| "NOW → 3 MONTHS · Get one plant's record · Intake chlorophyll, dosing, cleaning events, turbidity" | **INCOHERENT with slide 13 and with G** | G L10: "**Chlorophyll is NOT standard in SWRO intake suites** (Saudi NWC Desal Code / SCADA specs: turbidity, pH, T, conductivity, ORP, SDI, DO, chlorine — no chl)"; G L52 marks fluorometer "❌ No (the gap BloomShield fills)" | "Extract one plant's record — 12–24 months **historical** turbidity, dosing, cleaning and CIP logs — and install one intake chlorophyll fluorometer where none exists ($4–7k street; $10–15k with a shore mooring)." |
| 3 months vs the 12–24 month ask on slide 13 | **Looks contradictory; is not, but is unstated** | Slide 12 says 3 months to get the record; slide 13 asks for 12–24 months of records | Say **"retrospective"**: 12–24 months of history can be extracted from SCADA in weeks. Without the word, the two slides read as a contradiction |
| "3 → 6 MONTHS · Calibrate the cost pair" | **COHERENT** | F §IV-E; H L275–281 | Keep. Add "with the operations team, against their cleaning and CIP invoices" |
| "6 → 12 MONTHS · Pre-register, then validate · Protocol written and frozen before the data is seen. Then one honest holdout" | **COHERENT but the holdout is not in the timeline** | You cannot "then hold out" inside the same 6 months without prospective data | "Freeze the protocol at month 6. Validate on the **next six months of prospective data**, scored once." |
| "The binding constraint is record length — that is the whole ask" | **OVERSTATED by omission** | G L83: "The one thing money must buy is an intake fluorometer" | "The binding constraints are record length **and one sensor** — no chlorophyll channel, no record to model." |

---

## 5. Slide 13 — Team and ask

| Claim | Verdict | Evidence | Fix |
|---|---|---|---|
| Ahmad Balubaid · Model & system analysis | **VERIFIED** | F L20; `Senior 1/README.md` L9 "Module 1, data and bloom-risk model"; 86-requirement SRS | Keep |
| Mohammed Fouad · **Hardware & data** | **OVERSTATED** — no hardware was built | Repo has sensing **specifications** only (`machine learning/sensing/*.md`); no build, BOM, PCB, buoy or test artefact; F does not claim hardware | "**Sensing stack & data pipeline**" — accurate, and invites "what did you specify?" instead of "show me the buoy" |
| Faisal Alkhalili · Dashboard & business case | **VERIFIED** | `Senior 1/README.md` L10 "Module 3, dashboard, business case and market"; live dashboard + cost stack (H §9) | Keep |
| "Twelve to twenty-four months of intake, dosing, cleaning and turbidity records from one plant — enough to replace the pier proxy and calibrate the cost pair" | **PARTLY UNVERIFIABLE as an ask** | Records replace the pier proxy only if the plant measures intake chlorophyll — it usually does not (G L10) | "Twelve to twenty-four months of historical intake turbidity, dosing, cleaning and CIP records from one plant, **plus one intake chlorophyll fluorometer** — enough to replace the pier proxy and calibrate the cost pair." |
| Email `ahmad@effat.edu.sa`, `bloom-shield.com/presentation` | **UNVERIFIED** (not tested; would need a live check) | — | Verify the link resolves before the defence; the deck's slide 7 claims the app is live at bloom-shield.com |

Note on names: `Phase3_Designs.tex` L39 lists "Ahmad Balubaid · Ahmad Hakeem · Mohammed Fouad · Faisal
Khalili" — four names, and "Khalili" vs "Alkhalili". If a judge has seen the Phase 3 document, the
three-name slide raises a question. Decide the canonical list and align it.

---

## 6. Judge questions — five hard ones, and the answers

**Q1. "You catch 10 of 10. Your alarm is on roughly 11% of days. If you alarmed at random, you'd hit a
30-day window 97% of the time. Isn't 10/10 meaningless?"**
> "Close to it, yes — and that's why it isn't our headline. 10/10 at a 30-day window is nearly free
> once the alarm is on about 11% of days; we computed exactly that. What isn't free is the day-level
> discrimination: 73.9% precision at 61.5% recall against a 13.6% base rate, 5.4× enrichment, AUC
> 0.899, and a tighter tier — DISPATCH — that is right 8 times out of 11 with 2–6 days' notice on the
> four largest events. The 10/10 is a coverage check, not the evidence."

**Q2. "Which ten episodes? Your own case study shows eight, with two peaks of 0.5 and 1.2 µg/L, and
says you missed one."**
> "Two different label vintages, and the case study table is the stale one — we'll fix it. On the
> frozen holdout there are twelve episodes: ten peak at 35 µg/L or above — 49.3, 48.9, 47.8, 47.2,
> 44.6, 44.5, 44.1, 43.0, 40.0 and 35.5 — and two are medium, 16.3 and 25.7. Every one of the twelve
> was preceded by an alert. Ten of ten refers to the ten majors; the 0.5 and 1.2 µg/L crossings are a
> different, looser definition and we don't count them. Here are the ten onsets with dates."

**Q3. "Your median lead is 10 days, but two of your ten leads are exactly 30 days — the cap. Isn't
that the alarm already on from the previous event?"**
> "Probably yes on those two, and that's why the range matters: 2 to 30 days, median 10. The
> defensible number is the tight tier: 2–6 days ahead on the four largest events, 8 of 11 right. We
> report the 30-day cap explicitly rather than hiding it."

**Q4. "Your moat is a record the plant owns. It can hand that to Accenture tomorrow. What do you
own?"**
> "Not secrecy — the model is 235 lines and reproducible. We own two things that take time: the
> calibration, agreed with that plant's operations team against their own cleaning and CIP invoices,
> and the audit trail written at the moment of each decision. A competitor needs 12–24 months of that
> plant's history plus a bloom season before it can set a single threshold. That's the lead we're
> buying, and we'd rather say that than claim nobody else has data."

**Q5. "Saudi intakes don't measure chlorophyll. What record are you actually asking for, and doesn't
that make your 0.899 irrelevant to the Gulf?"**
> "Correct on both counts, and it's why the ask includes a sensor. Chlorophyll isn't in a standard
> SWRO intake suite — turbidity, pH, conductivity, ORP, SDI, DO, chlorine, no chl — so 12–24 months of
> turbidity, dosing and cleaning history is the record, and one fluorometer at $4–7k street is the
> channel. The 0.899 is California, on a pier, and we never present it as a Gulf number. What
> transfers is the method; what doesn't transfer is the satellite, and we measured that: 0.545 against
> 0.614 persistence, n = 217 days, with lag-1 autocorrelation 0.24 from orbit against 0.83 at the
> shore station."

**Backup Q. "Unmasked, your satellite model beat persistence 0.551 to 0.534. Is the null just a
masking artefact?"**
> "31% of that box's daily pixels were on land, and they inflated the box mean from 2.35 to 4.12
> µg/L. On a series partly built from land pixels, persistence looks good because the land value
> doesn't move. Either way the model is at or below persistence — no deployable skill — and the
> autocorrelation explains why."

---

## 7. The 15 things to change, in priority order

1. **Kill the two stale result files** (`data/test_period_predictions.csv`, `dashboard_data.json`) or
   move to `data/legacy/` — they report 0.873/61.0% and 0.887/69.4% against the deck's 0.899/73.9%.
2. **Fix CASE_STUDY_CALIFORNIA.md L42** — it says median 12 d and cites a CSV that gives 12 d; the
   paper, the deck and the model all say 10 d.
3. **Delete or relabel the 8-event table** (D L50–59) — it contradicts "10 of 10" and contains
   0.5 µg/L "majors".
4. **Slide 9: add the site** — "AUC 0.899 · Newport Beach pier, California". Without it the slide
   implies a Gulf number, which H L316 forbids.
5. **Slide 9: add the range** — "10 d median (range 2–30 d)". It is a median, not a 10-day lead.
6. **Slide 9: disclose the ~11% alarm rate** and pair 10/10 with DISPATCH 8/11 (73%).
7. **Slide 10: restore "partial"** to the satellite merge (27% of days) — the tested thing was not a
   full merge.
8. **Slide 10: add n = 217 days and "ocean-masked"** to the Gulf null, or expect the mask question.
9. **Slide 10: "0.83 at the California shore station"**, not "a shore station".
10. **Slide 10: lead the last row with "why the intake record is the product"**, not "the important
    one" — the row tests satellite-only, not the product.
11. **Slide 11: replace "almost nobody has the record"** with the provable substitute — the measured
    satellite null — plus the time-to-calibration argument.
12. **Slide 11: drop "what makes a regulator accept it"** — no regulator has; say "what a regulator
    can audit".
13. **Slide 12: add "historical" to the 3-month step** and add the fluorometer; otherwise it
    contradicts slide 13 and G L10.
14. **Slide 12: put the holdout after month 6** — "validate on the next six months of prospective
    data".
15. **Slide 13: "Sensing stack & data pipeline"** for Mohammed Fouad — no hardware was built, and
    "Hardware" invites a question that has no artefact behind it.

**Rules check:** no Israeli sources or cases appear on these slides; all impacts are stated as lost
production/days, never ecology; the deck's advisory-only position is explicit ("advice, never
actuation", slide 8, line 360 of `index.html`), and nothing on slides 9–13 claims automatic action.