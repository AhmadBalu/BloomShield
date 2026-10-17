# Feature ablation at Tampa Bay — which data sources actually help

*Question asked: "before plant contact, let's test more features — what else will help, satellite,
data sources?" Answer, measured: **none of the external sources help; the site's own record does.**
Tampa Bay is the right test bed because it is the only site with a real species label (FWC *Karenia
brevis* cell counts) AND a full stack of candidate features already on disk.*

---

## 1. Method

**Label:** a day is a bloom day when the day's maximum *K. brevis* count across the Tampa Bay
network reaches 1e5 cells/L. 1,777 sampled days, 176 bloom days (9.9%).

**Two views, because 29 holdout positives cannot resolve small feature gains:**
1. **Blocked time CV** — 5 contiguous year-blocks, train on 4 / test on 1, pooled out-of-fold
   predictions (176 positives: enough power to *compare* feature sets).
2. **Frozen holdout** — train ≤ 2022-12-31, test 2023+ (616 days, 29 blooms). The clean test.

Every group is added **on top of the in-situ baseline** (7 features), and every result is measured
against a **persistence null** on the same rows. A group earns its place only if its ΔAUC
bootstrap CI excludes zero. Features are lagged ≥1 day: nothing is assumed known at the instant.

## 2. External sources — all of them fail

| group added | blocked-CV ΔAUC | 95% CI | excludes zero | frozen holdout ΔAUC |
|---|---|---|---|---|
| satellite raw (chl mean/max/std, DINO, DIATO, HAPTO) | +0.001 | [−0.008, +0.011] | no | −0.004 |
| satellite derived (anomalies, fronts, DINO share) | **−0.012** | [−0.025, −0.000] | no (hurts) | −0.001 |
| physics (SST, salinity, currents, SSH, mixed-layer depth) | **−0.018** | [−0.032, −0.005] | no (hurts) | −0.009 |
| nutrients (BGC: nitrate, phosphate, silicate, oxygen) | **−0.049** | [−0.063, −0.036] | no (hurts most) | −0.013 |
| meteorology (wind speed + components) | −0.009 | [−0.020, +0.001] | no | +0.005 |

Adding all external groups together: **+0.014** [−0.001, +0.027] — i.e. the noise cancels out.

**Why the nutrients hurt most:** the BGC product is a 0.25° *modelled* field, gap-free and smooth,
so it lags the coast by weeks and adds correlated noise rather than information. A coarse model
output is not a measurement.

## 3. The site's own record — this is where the gain is

| group added | blocked-CV ΔAUC | 95% CI | excludes zero | frozen holdout |
|---|---|---|---|---|
| baseline (in-situ, 7 features) | — (0.894) | — | — | 0.918 (persistence 0.824) |
| **temporal in-situ extras** (multi-scale rolling z-scores, peak/min memory, long lags, decline, acceleration, above-threshold streak) | **+0.040** | **[+0.026, +0.055]** | **YES** | **0.951** |
| spatial extras (stations reporting, stations above threshold, coverage anomaly) | +0.012 | [+0.003, +0.021] | YES | 0.908 |
| temporal + spatial | +0.043 | [+0.028, +0.057] | YES | 0.946 |
| **temporal, long lags dropped** | **+0.047** | **[+0.033, +0.062]** | **YES** | — |

**The record, engineered properly, moves the model from 0.894 → 0.941 (CV) and 0.918 → 0.951
(frozen holdout).** Every external source in the table above does nothing or worse.

Honest caveats: the CV is blocked-time CV, not a clean holdout, so it is the *comparison* that is
trustworthy rather than the absolute number; the frozen holdout has only 29 positives, so its
+0.033 is directional, not CI-tested. The spatial group helps in CV but *reverses* on the holdout
(−0.010), so it is unstable and should not be shipped on this evidence. And the fact that dropping
the long lags *improves* the result says some of the 23 extras are noise — more features is not
the same as better features.

## 4. What this means for the shipping model

The California champion (`../bloom-onset-poc/train_champion.py`) uses 22 features:
`chl_lag{1,2,3,5,7,14,30,60}`, `chl_mean{7,30,90}`, `chl_max{7,30,90}`, `chl_ratio7`, `chl_slope7`,
`chl_slope14`, `temp`, `temp_drop7`, `doy_sin`, `doy_cos`, `bloom_margin`.

It has **levels, lags and means — but no standardized anomaly, no peak/min memory, no
days-since-bloom and no decline/acceleration term.** Those are precisely the features that gave the
only CI-excluding-zero gain here. That is a concrete, testable improvement to the shipping model —
and it must be tested on the California protocol before any number changes, because the champion's
figures are quoted across the whole doc set and the live site.

## 5. Does the Tampa gain transfer to the SHIPPING California champion? **No.**

Tested with `data/scripts/california_feature_test.py`, which replicates `train_champion.py`'s
protocol exactly (same sites, same pooled seasonal-p90 label from TRAIN slices only, same frozen
cutoff 2024-08-11, same model parameters, same operating point) and adds the Tampa-winning temporal
features. Three arms, so the comparison is honest:

| arm | n_train | n_holdout | positives | AUC | PR-AUC | P@0.09 | R@0.09 |
|---|---|---|---|---|---|---|---|
| **A — champion as shipped** | 3,225 | 572 | 78 | **0.8987** | 0.7031 | 0.738 | 0.615 |
| B0 — champion features, B's rows | 3,225 | 572 | 78 | 0.8987 | 0.7031 | 0.738 | 0.615 |
| B — champion + temporal in-situ | 3,225 | 572 | 78 | **0.8792** | 0.6840 | 0.804 | 0.526 |

- **Parity check:** arm A reproduces the documented **0.8987** (PR 0.7031, P@9 0.738, R@9 0.615) —
  so the replication is faithful and the comparison means something.
- **Row-subset effect (B0 − A): 0.0000** — no rows were lost to warm-up, so nothing is confounded.
- **True feature effect (B − B0): ΔAUC −0.0194, 95% CI [−0.0417, +0.0009] → INCLUDES ZERO** (and is
  negative). The added features also moved the operating point: precision up (0.738 → 0.804) but
  recall down (0.615 → 0.526) — fewer, more precise alerts, at a threshold-free cost.

**Verdict: do NOT change the shipping champion on this evidence.** The idea is falsified for the
California model, which saves a whole re-sweep of the doc set and the live site for no gain.

**Why the two sites disagree (hypotheses, not measurements):**
1. The California champion is already rich in the same direction — 8 lags, 6 rolling stats, two
   ratios and two slopes. The marginal value of more z-scores and memory terms is small.
2. Its label is **self-referential**: a percentile of the *same chlorophyll series* the features are
   built from, so the features are already close to optimal for that target. Tampa's label is a
   **species count** — a different variable from the chlorophyll in the feature stack, so there is
   more signal left to extract.
3. 44 features against 78 holdout positives invites overfitting.

**The practical conclusion, which matters for the pitch:** we have squeezed the public record dry.
Feature engineering on this label no longer pays, and every external source (satellite, physics,
nutrients, wind) measures at or below zero. **The next real gain has to come from the plant's own
records** — CIP logs, SDI/TMP trends, dosing, production. That is a *measured* justification for the
W1 data ask rather than an assertion, and it is the honest form of the answer "what other features
will help": none we can get without you.

## 6. Reproduce

```bash
python3 data/scripts/tampa_feature_ablation.py   # external groups vs the in-situ baseline
python3 data/scripts/tampa_insitu_features.py    # temporal + spatial in-situ features
```
