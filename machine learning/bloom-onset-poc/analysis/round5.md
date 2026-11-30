# Round 5 — event-level uncertainty, fair persistence, conservative economics

All numbers below come from the frozen holdout and the unchanged champion recipe in
`train_champion.py`; nothing is fitted on the holdout. The holdout is
2024-08-12 .. 2026-08-11: **572 daily observations over 730 calendar days** (158
calendar days have no observation), containing **32 bloom days** and **78 onset-positive
days** (13.6% of 572), grouped into **12 episodes** (10 major, 2 medium).

**Reproduce (rewrites `data/strict_eval.json`):**

```bash
cd "/root/bloomshield Latest/machine learning/bloom-onset-poc" \
  && OMP_NUM_THREADS=1 /root/venv/bin/python eval_strict.py
```

`OMP_NUM_THREADS=1` only avoids thread contention on a loaded machine (a single
`HistGradientBoostingClassifier` fit goes from 74 s to 2.4 s); the numbers are
deterministic (`random_state=0`, bootstrap seed 0, null seed 0) and do not depend on it.

Read just the new blocks:

```bash
cd "/root/bloomshield Latest/machine learning/bloom-onset-poc" \
  && /root/venv/bin/python -c "import json; d=json.load(open('data/strict_eval.json')); print(json.dumps({k:d[k] for k in ['episode_uncertainty','fair_persistence','cost_sweep_conservative','cost_crossover','cost_fixed_budget','cost_headline_m05_r009']}, indent=1))"
```

New JSON keys: `episode_uncertainty`, `fair_persistence`,
`cost_sweep_conservative`, `cost_crossover`, `cost_fixed_budget`,
`cost_headline_m05_r009`. The old keys (`baselines`, `cost_sweep`, `episode_summary`,
`episodes`) are unchanged, so anything already reading them still works.

---

## 1. Event-level uncertainty

### 1.1 Per-episode result

Flag rule: at least one alert day (`p >= 0.09`) in the **7 calendar days strictly
before** the episode's first bloom day. "Observed days in 7d" is how many of those
seven calendar days actually exist in the holdout; two episodes have a short window
because of data gaps.

| # | onset | end | days | peak chl | tier | observed days in 7d | alert days in 7d | lead (d) | flagged | alert days in 30d | lead (d, 30d) | null P(flag) |
|---|-------|-----|------|----------|------|--------------------:|-----------------:|---------:|:-------:|------------------:|--------------:|-------------:|
| 1 | 2024-08-23 | 2024-08-29 | 2 | 49.3 | major | 7 | 2 | 2 | yes | 2 | 2 | 0.572 |
| 2 | 2024-09-29 | 2024-09-30 | 2 | 16.3 | medium | 7 | 5 | 6 | yes | 6 | 8 | 0.572 |
| 3 | 2024-10-02 | 2024-10-04 | 3 | 43.0 | major | 7 | 5 | 7 | yes | 7 | 11 | 0.572 |
| 4 | 2024-11-09 | 2024-11-10 | 2 | 40.0 | major | 7 | 4 | 7 | yes | 5 | 28 | 0.572 |
| 5 | 2025-03-09 | 2025-03-14 | 2 | 44.5 | major | 4 | 3 | 3 | yes | 3 | 3 | 0.384 |
| 6 | 2025-04-21 | 2025-04-21 | 1 | 47.2 | major | 7 | 3 | 3 | yes | 3 | 3 | 0.572 |
| 7 | 2025-05-19 | 2025-05-22 | 4 | 25.7 | medium | 7 | 5 | 5 | yes | 13 | 30 | 0.572 |
| 8 | 2025-06-16 | 2025-06-18 | 3 | 48.9 | major | 3 | 1 | 5 | yes | 5 | 30 | 0.304 |
| 9 | 2025-08-30 | 2025-08-31 | 2 | 44.6 | major | 7 | 7 | 7 | yes | 8 | 8 | 0.572 |
| 10 | 2025-11-13 | 2025-11-17 | 5 | 44.1 | major | 7 | 6 | 6 | yes | 9 | 28 | 0.572 |
| 11 | 2026-03-11 | 2026-03-11 | 1 | 35.5 | major | 7 | 5 | 5 | yes | 6 | 9 | 0.572 |
| 12 | 2026-05-20 | 2026-05-24 | 5 | 47.8 | major | 7 | 5 | 5 | yes | 7 | 11 | 0.572 |

### 1.2 Summary and the episode bootstrap (2000 resamples of the 12 episodes)

| quantity | value |
|---|---|
| episodes | 12 (10 major, 2 medium) |
| episodes flagged within 7 days | **12 / 12 (100%)** |
| lead times sorted (days) | 2, 3, 3, 5, 5, 5, 5, 6, 6, 7, 7, 7 |
| median lead | **5.0 days** |
| lead IQR | 4.5 – 6.25 days |
| mean lead | 5.08 days |
| lead range | 2 – 7 days |
| bootstrap 95% CI, fraction flagged | **[1.000, 1.000]** (sd 0.000; degenerate) |
| bootstrap 95% CI, median lead | **[4.0, 6.5] days** (sd 0.604) |
| exact 95% CI, fraction flagged (Clopper–Pearson) | **[0.7354, 1.000]** |
| alert days in holdout | 65 / 572 = 11.36% |
| distinct alert days underpinning the 12 flags | 47 (of 65 alerts, 72.3%) |
| union of the 12 seven-day windows | 73 days (12.8% of the holdout) |
| alert density inside those windows | 64.4% vs 11.36% base rate |

The bootstrap over episodes is degenerate for the **fraction flagged**: if every
episode in the sample is flagged, resampling with replacement cannot produce a failure.
That is a property of the estimator, not evidence of certainty. The Clopper–Pearson
lower bound (73.5%) is the honest statement about the flag rate; the median-lead interval
(4.0–6.5 days) is informative because the leads differ across episodes.

### 1.3 Random-alert null at the same budget (the "coin-flip policy")

Null policy: choose exactly **65 of 572 days uniformly at random without replacement**
(the champion's own alert count and rate) and count how many episodes get at least one
null alert in their 7-day pre-onset window. 10,000 simulations, seed 0.

| null | pool days | k | mean episodes flagged (of 12) | sd | 95% interval | P(all 12) | mean majors (of 10) | P(10/10) | mean medium (of 2) | P(2/2) |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| all days | 572 | 65 | **6.422** | 1.689 | 3 – 10 | **0.0002** | 5.28 | 0.0011 | 1.14 | 0.3213 |
| non-bloom days only | 540 | 61 | 6.303 | 1.696 | 3 – 10 | <0.0001 | — | — | — | — |

The independent-Bernoulli approximation, using each window's actual observed length,
gives 6.388 expected episodes (10 windows of 7 days at 0.570 each, one 4-day window at
0.383, one 3-day window at 0.304). The exact fixed-budget simulation gives 6.42; quote
**6.4 of 12**. Restricting the null to non-bloom days and matching the rate there
(61 alerts of 540, 11.3%) gives 6.30 expected episodes; the conclusion is unchanged.

Per-episode null probability (hypergeometric, fixed budget): 0.572 for a 7-day window,
0.384 for the 4-day window (2025-03-09), 0.304 for the 3-day window (2025-06-16). The
windows overlap (2024-09-29 and 2024-10-02), so the per-episode probabilities are not
additive; the simulated mean is the number to quote.

**Reading:** 12/12 is far outside a random-alert policy at the same budget
(P = 0.0002). "10 of 10 majors" is also outside it (P = 0.0011). **"2 of 2 medium" is
not**: a random policy catches both medium events 32.1% of the time.

### 1.4 Sensitivity: the paper's 30-day lookback

| quantity | 7-day window (primary) | 30-day lookback (paper's "median ten days") |
|---|---:|---:|
| episodes flagged | 12 / 12 | 12 / 12 |
| leads sorted (days) | 2, 3, 3, 5, 5, 5, 5, 6, 6, 7, 7, 7 | 2, 3, 3, 8, 8, 9, 11, 11, 28, 28, 30, 30 |
| median lead | 5.0 | 10.0 |
| earliest alerts attributable to a previous episode's pre-window | — | 2 (2025-05-19, 2025-06-16) |
| median lead excluding those two | — | 8.5 |

The 30-day leads are censored at 30 by construction: the maximum possible value is the
window length. Two of the twelve earliest 30-day alerts (2025-04-19 for the 2025-05-19
episode, and 2025-05-17 for the 2025-06-16 episode) are already the warning for the
previous episode (2025-04-21 and 2025-05-19 respectively). Removing the double-counted
leads lowers the median from 10 to 8.5.

### 1.5 Episode flags by policy (why a flag count needs an alert rate)

| policy | alert rate | episodes flagged (of 12) |
|---|---:|---:|
| champion, natural 9% threshold | 11.36% (65/572) | 12 |
| champion, matched top-65 | 11.36% | 12 |
| random null, same budget (mean) | 11.36% | 6.42 |
| fair persistence, natural rule | 3.85% (22/572; 18 alarms on bloom days) | 1 |
| fair persistence, matched top-65 | 11.36% | 8 |
| climatology, matched top-65 | 11.36% | 2 |
| always act | 100% (572/572) | 12 |

Always-acting flags 12/12 and is useless; the champion flags 12/12 at 11.36%. Only the
pair (episodes flagged, alert rate) is interpretable.

---

## 2. Fair persistence

**Rule:** alarm when **yesterday's chlorophyll exceeded that month's threshold** (a bloom
was present yesterday). The score used for AUC/PR-AUC is yesterday's margin
(`chl[t-1] - p90[month(t-1)]`); the binary rule is margin > 0.

**Populations:** `nonbloom_days` uses only the **540 holdout rows with `is_bloom == 0`**
(78 positives, 14.4% onset rate), while `all_days` uses **all 572 holdout rows**,
including the 32 bloom days, which are labelled 0 by construction because the label is
"onset on a non-bloom day within the next 7 days".

A note on the review's premise: the current evaluation population is **not** non-bloom
days only — it is all 572 rows. The handicap is real, but its mechanism is the label:
bloom days are forced negative, and "persistence of bloom state" therefore fires on days
that cannot be true positives.

Two implementations are reported, because the daily series has gaps (17 of 572 rows have
no previous calendar day, and 8 of the 12 episode-end days are followed by a gap):
`prev_calendar_day` is the literal rule (missing yesterday ⇒ no alarm);
`last_obs_3d` carries the last observed margin forward up to three missing days.
`legacy_row_shift` is the existing `persistence_state` baseline, kept only to show what
it was measuring.

### 2.1 Non-bloom population (540 days, 78 positives, matched k = 61)

| policy | AUC | PR-AUC | natural alerts (rate) | natural precision | natural recall | matched precision | matched recall | matched TP | budget fillers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| champion @ 9% threshold | 0.8968 | 0.7054 | 65 (12.04%) | 73.85% | 61.54% | 77.05% | 60.26% | 47 | 0 |
| persistence, prev calendar day | 0.8005 | 0.4263 | 4 (0.74%) | 25.00% | 1.28% | 44.26% | 34.62% | 27 | 57 |
| persistence, last obs ≤ 3 days | 0.7970 | 0.4097 | 5 (0.93%) | 20.00% | 1.28% | 44.26% | 34.62% | 27 | 56 |
| legacy row shift | 0.4956 | 0.1439 | 12 (2.22%) | 8.33% | 1.28% | 24.59% | 19.23% | 15 | 49 |

### 2.2 All-days population (572 days, 78 positives, matched k = 65)

| policy | AUC | PR-AUC | natural alerts (rate) | natural precision | natural recall | matched precision | matched recall | matched TP | budget fillers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| champion @ 9% threshold | 0.8987 | 0.7031 | 65 (11.36%) | 73.85% | 61.54% | 73.85% | 61.54% | 48 | 0 |
| persistence, prev calendar day | 0.7561 | 0.2584 | 22 (3.85%) | 4.55% | 1.28% | 35.38% | 29.49% | 23 | 43 |
| persistence, last obs ≤ 3 days | 0.7527 | 0.2548 | 23 (4.02%) | 4.35% | 1.28% | 35.38% | 29.49% | 23 | 42 |
| legacy row shift | 0.4760 | 0.1353 | 32 (5.59%) | 3.12% | 1.28% | 21.54% | 17.95% | 14 | 33 |

"Budget fillers" is how many of the matched k alerts the rule does not naturally
produce. The persistence rule naturally produces 4 alarms on the non-bloom population, so
57 of its 61 matched-rate alerts are score-ranked fillers. The champion produces 65, so
none.

### 2.3 What the old persistence baseline was measuring

| quantity | value |
|---|---|
| existing `baselines.persistence_state` matched precision / recall | 0.2923 / 0.2436 |
| pure row-shift rule, matched precision / recall (time-order tie-break) | 0.2154 / 0.1795 |
| pure row-shift rule, natural alarms / true positives | 32 / 1 |
| pure row-shift rule, AUC | 0.4760 |

The existing score is `bloom_te.shift(1) + 1e-6 * margin_today`. The row-shift
component alarms 32 times — 20 inside bloom runs and 12 on the first observation after
a bloom — and catches **one** onset. The remaining 33 slots of the 65-alert budget are
ranked by today's threshold margin; 18 of the 19
matched true positives come from that tie-break. The reported 0.292 is therefore mostly
a margin-today result, not a persistence result.

The fair persistence **score** is genuinely stronger than the old baseline implied
(PR-AUC 0.426 vs 0.144 on non-bloom days), but the fair persistence **binary rule** is
not a usable onset detector: 4 alarms, 1 true positive, 1.3% recall. At the matched
budget it flags 8 of 12 episodes, inside the random null's 95% range (3–10).

---

## 3. Conservative economics

Cost model: one unit per unmitigated event-day; `never_act = 78` units. Mitigation
factor `m` means an action removes a fraction `m` of the loss, so the optimal threshold
is `p* = r/m` (m = 1 recovers Murphy `p* = r`). `saving (%) = (78 - cost) / 78 * 100`.
**m = 0.5 is listed first**: the action removes only half the loss.

**Unit caveat:** this is a per-event-day Murphy calculation, inherited from the existing
`cost_sweep`: `never_act = 78` counts the 78 positive days, not the 12 episodes. A
per-episode cost-loss (one loss unit per bloom episode) would change every cost and every
crossover in this section; the numbers below should be labelled as day-level.

### 3.1 Full sweep

| m | r | p* = r/m | model cost (saving) | climatology cost (saving) | always-act cost (saving) | never-act | best policy |
|---:|---:|---:|---:|---:|---:|---:|---|
| **0.5** | 0.02 | 0.040 | 52.18 (33.1%) | **50.04 (35.8%)** | 50.44 (35.3%) | 78.00 (0%) | climatology |
| **0.5** | **0.09** | **0.180** | **61.36 (21.3%)** | 78.00 (0.0%) | 90.48 (−16.0%) | 78.00 (0%) | **model** |
| **0.5** | 0.10 | 0.200 | 62.70 (19.6%) | 78.00 (0.0%) | 96.20 (−23.3%) | 78.00 (0%) | model |
| **0.5** | 0.20 | 0.400 | 69.10 (11.4%) | 78.00 (0.0%) | 153.40 (−96.7%) | 78.00 (0%) | model |
| **0.5** | 0.33 | 0.660 | 75.23 (3.6%) | 78.00 (0.0%) | 227.76 (−192.0%) | 78.00 (0%) | model |
| 0.8 | 0.02 | 0.025 | 34.30 (56.0%) | 28.52 (63.4%) | **27.04 (65.3%)** | 78.00 (0%) | always act |
| 0.8 | 0.09 | 0.112 | **45.89 (41.2%)** | 62.51 (19.9%) | 67.08 (14.0%) | 78.00 (0%) | model |
| 0.8 | 0.10 | 0.125 | 46.50 (40.4%) | 63.90 (18.1%) | 72.80 (6.7%) | 78.00 (0%) | model |
| 0.8 | 0.20 | 0.250 | 56.00 (28.2%) | 78.00 (0.0%) | 130.00 (−66.7%) | 78.00 (0%) | model |
| 0.8 | 0.33 | 0.412 | 64.19 (17.7%) | 78.00 (0.0%) | 204.36 (−162.0%) | 78.00 (0%) | model |
| 1.0 | 0.02 | 0.020 | 23.16 (70.3%) | 13.52 (82.7%) | **11.44 (85.3%)** | 78.00 (0%) | always act |
| 1.0 | 0.09 | 0.090 | **35.85 (54.0%)** | 51.09 (34.5%) | 51.48 (34.0%) | 78.00 (0%) | model |
| 1.0 | 0.10 | 0.100 | 37.20 (52.3%) | 50.30 (35.5%) | 57.20 (26.7%) | 78.00 (0%) | model |
| 1.0 | 0.20 | 0.200 | 47.40 (39.2%) | 78.00 (0.0%) | 114.40 (−46.7%) | 78.00 (0%) | model |
| 1.0 | 0.33 | 0.330 | 56.52 (27.5%) | 78.00 (0.0%) | 188.76 (−142.0%) | 78.00 (0%) | model |

At **m = 0.5, r = 0.09**: model 61.36 (21.3% saving), climatology 78.00 (0%), always-act
90.48 (−16.0%), never-act 78.00. **The model still wins at m = 0.5, r = 0.09**, but the
saving is 21.3%, which is 39% of the 54.0% saving at m = 1, r = 0.09.

### 3.2 Crossover in r

The cost curve is a step function (the alert set changes at predicted-probability
values), so the "crossover" is reported as the last r with a strict win plus any interior
losing bands.

| m | last r with model < never-act | r where r/m = max(p) | first r with model < always-act | interior bands where model ≥ never-act |
|---:|---:|---:|---:|---|
| 0.5 | **0.498** | 0.4984 | 0.026 | 0.412–0.438, 0.442–0.452, 0.458–0.481 |
| 0.8 | **0.797** | 0.7974 | 0.039 | 0.659–0.700, 0.707–0.723, 0.732–0.770 |
| 1.0 | **0.996** | 0.9968 | 0.049 | 0.824–0.875, 0.884–0.903, 0.915–0.962 |

Above the last winning r the threshold exceeds `max(p) = 0.9968`, the rule fires zero
alerts, and it ties never-acting. The last winning r is a one-alert regime (at m = 0.5,
threshold 0.996 selects only the single highest-risk day), so it is a small-sample tail,
not a robust operating point; the interior bands and the 21.3% saving at r = 0.09 are the
operationally relevant numbers. The interior bands are real: just below the top of the
score range the marginal alert is a false positive, so the model can cost slightly more
than doing nothing (e.g. at m = 0.5, r = 0.42 the cost is 78.32 vs 78.00).

**Against always-acting**, the model only wins for r above 0.026 (m = 0.5), 0.039
(m = 0.8) and 0.049 (m = 1.0). At r = 0.02 the model is dominated at every m.

### 3.3 Fixed-budget robustness (65 alerts, 11.36%)

The theory-optimal threshold `p* = r/m` is not the deployed operating point. At a fixed
budget of 65 alerts the champion catches 48 onsets (precision 73.8%):

| m | r | model cost | model saving | always-act cost | always-act saving |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.02 | 55.30 | 29.1% | 50.44 | 35.3% |
| 0.5 | 0.09 | 59.85 | 23.3% | 90.48 | −16.0% |
| 0.8 | 0.02 | 40.90 | 47.6% | 27.04 | 65.3% |
| 0.8 | 0.09 | 45.45 | 41.7% | 67.08 | 14.0% |
| 1.0 | 0.02 | 31.30 | 59.9% | 11.44 | 85.3% |
| 1.0 | 0.09 | 35.85 | 54.0% | 51.48 | 34.0% |

At m = 0.5, r = 0.09 the fixed-budget policy saves 23.3%, slightly **more** than the
21.3% from the theory-optimal threshold, because `p* = 0.18` alerts only 54 days and
misses 5 of the 48 onsets the 65-alert budget catches. The m = 1 numbers coincide
(35.85) because the natural 9% threshold and `p* = r` are the same operating point.

---

## 4. Plain-English interpretation (paste-ready)

1. Using the 12 holdout episodes rather than the 78 positive days as the unit of success,
   the model flagged all 12 within 7 days before onset, with a median lead of 5 days (IQR
   4.5–6.25; episode-bootstrap 95% CI 4.0–6.5); the flag-rate bootstrap collapses to 100%
   because a 12/12 sample contains no failure, so the defensible lower bound is 73.5%
   (Clopper–Pearson).
2. A random-alert policy spending the same 11.36% of days would flag 6.42 of the 12
   episodes on average (95% range 3–10; P(all 12) = 0.0002), so 12/12 is far outside a
   coin-flip policy, but the same null catches both medium events 32.1% of the time, so
   "2 of 2 medium" is not evidence.
3. The paper's 10-day median lead is a 30-day-lookback statistic: under the 7-day
   decision window the median is 5 days and the maximum is 7, so the ≥7-day requirement
   is not met, and even the 10-day figure falls to 8.5 once the two alerts already
   credited to the previous episode are removed.
4. Implemented fairly, persistence — alarm when yesterday's chlorophyll was above that
   month's threshold — fires on 4 of 540 non-bloom days and catches 1 of 78 onsets, while
   its continuous margin scores AUC 0.801 / PR-AUC 0.426 and, forced to the same 11.36%
   budget, flags 8 of 12 episodes, inside the random null's 95% range (3–10); it is a real
   baseline but still below the champion's 0.897 / 0.705.
5. At m = 0.5 and r = 0.09 the model saves 21.3% against never-acting (61.36 versus 78
   cost units), not the 54.0% the m = 1 case implies, and it is still the best of the four
   policies at that cell; at r = 0.02, however, always-acting wins at m = 0.8 and m = 1.0
   (27.04 and 11.44 versus 34.30 and 23.16) and climatology wins at m = 0.5 (50.04 versus
   52.18).
6. The 78 positive days are not 78 independent observations — they come from 12 episodes
   and 32 bloom days — so the moving-block AUC interval [0.839, 0.967] remains a
   day-level statement, and no episode-level AUC is claimed here.

---

## 5. What did NOT survive

1. **PR-08's "median lead ≥ 7 days".** It fails under the 7-day decision window:
   median 5 days, maximum 7. The 10-day figure depends on a 30-day lookback; two of the
   twelve earliest alerts are the previous episode's warning counted again, and the
   double-counted leads remove 10 → 8.5. The "range 2–30" is censored at 30 by the
   search window, so it is not a measured warning horizon.
2. **"12 of 12 periods caught" as a standalone claim.** The episode bootstrap CI is
   degenerate [1.000, 1.000] and the Clopper–Pearson lower bound is 73.5%. The claim
   survives only when paired with the random null: 12/12 vs 6.42/12 expected
   (P = 0.0002).
3. **"2 of 2 medium events".** Does not survive as evidence: a random policy at the same
   budget catches both medium events 32.1% of the time.
4. **"10 of 10 major events".** Survives (null mean 5.28, P = 0.0011) but must be quoted
   with the null; on its own it is the same kind of small-sample claim as 12/12.
5. **The reported persistence baseline (AUC 0.764, PR-AUC 0.257, matched precision
   0.292).** It is not measuring persistence: the row-shift component alarms 32 times
   (20 inside bloom runs, 12 on the first observation after a bloom) and catches one
   onset (AUC 0.476); 18 of the 19 matched true
   positives come from the `1e-6 * margin_today` tie-break. The pure rule's matched
   precision is 0.215, not 0.292.
6. **"The model beats persistence by a very wide margin."** Directionally true, but the
   gap is smaller than 0.703 vs 0.257 implies: the fair persistence score reaches PR-AUC
   0.426 on non-bloom days, against the champion's 0.705. The champion still wins clearly
   (AUC 0.897 vs 0.800, matched precision 77.0% vs 44.3%), but not by the reported factor.
7. **Persistence as a competitive operational policy.** Does not survive: 1 true positive
   in 78 onsets (1.3% recall), and at the matched budget it flags 8 of 12 episodes,
   statistically indistinguishable from the random null (6.42 expected, 95% range 3–10).
8. **The 54% saving as the headline.** At m = 0.5, r = 0.09 the saving is 21.3% (39% of
   the m = 1 headline). The narrower claim — the model still beats never-acting at
   m = 0.5, r = 0.09 — does survive (61.36 vs 78.00).
9. **Model superiority in the cheap-action regime.** Does not survive: at r = 0.02
   always-acting beats the model at every m (e.g. 11.44 vs 23.16 at m = 1), and
   climatology also beats it at m = 0.5 (50.04 vs 52.18). The model is the best policy
   only for r ≥ 0.026 (m = 0.5), 0.039 (m = 0.8) or 0.049 (m = 1.0).
10. **Monotone "beats never-acting for all r below the crossover".** False: the cost
    curve has interior losing bands (m = 0.5: 0.412–0.438, 0.442–0.452, 0.458–0.481)
    where the marginal alert is a false positive and the model costs slightly more than
    doing nothing.
11. **"572-day holdout" as a continuous series.** It is 572 observations over 730
    calendar days, with 158 missing days; 17 rows have no previous calendar day, 8 of 12
    episode-end days are followed by a gap, and 32 of the 572 rows are bloom days labelled
    0 by construction. Any statement that treats the holdout as 572 consecutive days is
    overstated.
12. **Episode-level AUC / station-level generalisation.** Not computed and not claimed.
    There is no defensible per-episode score aggregation in this evaluation, and 12
    episodes from one station cannot support a station-level interval. The episode
    bootstrap is a within-sample statement only.
13. **The economics as an episode-level result.** It is not: `never_act = 78` is 78
    event-days, not 12 episodes, so every cost, saving and crossover in §3 is a
    per-event-day statement. If the loss is counted per episode, the sweep has to be
    rebuilt with a different `never_act`; that has not been done here.

---

## 6. Files and verification

- `eval_strict.py` — added `find_episodes`, `window_rows`, `clopper_pearson`,
  `episode_bootstrap`, `random_alert_null`, `rule_metrics`, `fair_persistence`,
  `cost_detail_at_m`, and the three result blocks in `main()`. Existing outputs are
  unchanged.
- `data/strict_eval.json` — regenerated end to end; contains the keys listed at the top.
- `analysis/round5.md` — this file.

Cross-checks performed: the champion's day-level numbers are unchanged
(AUC 0.8987, PR-AUC 0.7031, precision 73.85% at recall 61.54%, 65 alerts); the 12
episode starts and the 30-day leads reproduce `train_champion.py`'s `claims` (12 periods,
10 major, 2 medium, median 10 days); the economics at m = 1 reproduce the previous
`cost_sweep` values exactly (e.g. 35.85 at r = 0.09); the null's iid approximation
(6.388) matches the simulation (6.422 ± 0.017).
