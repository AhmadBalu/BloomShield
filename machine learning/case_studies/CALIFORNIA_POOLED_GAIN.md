# California — getting better numbers, and proving they are real

**Status:** measured and reproducible. **NOT yet shipped** — the live champion, `train_champion.py`,
`webapp/public/model.json` and the case study are all untouched. This document is the evidence for a
proposed change, for a decision to be taken deliberately.

**Question asked:** can the California case study get better numbers?

**Answer: yes, from ~+0.06 AUC and +0.10 PR-AUC, and it survives every check I could throw at it.**
The lever is **multi-site pooled training with scale-invariant features** — 48,000 station-days from
three more piers that were sitting unused in the repo.

---

## 1. The discipline (why these numbers can be believed)

The champion was measured on a frozen holdout (Newport, after 2024-08-11: 572 days, 78 positives).
Touching that holdout during development destroys it, so:

- Every model/feature/hyperparameter decision was made on an **inner blocked CV living entirely
  inside the train period** — the pre-registered selection signal.
- The holdout was evaluated once per arm, with **paired bootstrap CIs**.
- The AUC noise floor is printed up front: **SE ≈ 0.057** on 78 positives. Only a CI excluding zero
  counts as evidence.
- **Parity was verified first.** Arm A reproduces the shipped champion exactly: **AUC 0.8987, PR-AUC
  0.7031, P@0.09 0.738, R@0.09 0.615, 78 holdout positives, claims 10/10 majors, 2/2 medium, 12/12
  periods, median lead 10 days (range 2–30)** — every one identical to `train_champion.py`. Nothing
  below is an artifact of a different baseline.

## 2. What was tried, and what happened (shipped labelling, parity 0.8987)

| arm | holdout AUC | ΔAUC | 95% CI | inner CV | verdict |
|---|---|---|---|---|---|
| A champion | 0.8987 | — | — | 0.8343 | baseline |
| B +long-memory features | 0.9255 | +0.0269 | [+0.0099,+0.0455] | 0.8009 | **rejected — see §4** |
| C hyperparameters tuned on inner CV | 0.9045 | +0.0058 | [−0.0127,+0.0245] | 0.8565 | not significant |
| D B+C | 0.9119 | +0.0133 | [−0.0070,+0.0345] | 0.8349 | not significant |
| **E pooled multi-site** | **0.9560** | **+0.0574** | **[+0.0291,+0.0879]** | **0.9048** | **wins on both views** |
| F ensemble (D+E)/2 | 0.9443 | +0.0456 | [+0.0220,+0.0709] | — | wins, but less than E alone |

**E wins on the holdout *and* on the pre-holdout inner CV** (0.9048 v 0.8343). Both views agreeing is
the whole point — it is what makes E different from B.

Cross-checked under a second, independent labelling ("site": each pier labelled against its own
monthly p90 — the labelling pooling actually requires, since Santa Monica's chl p90 is **49.3**
against Newport's **16.1**):

| | champion | pooled | gain |
|---|---|---|---|
| site labelling, holdout | 0.8360 | **0.9190** | **+0.0830 [+0.0470,+0.1225]** |
| site labelling, inner CV | 0.7819 | 0.8738 | +0.0919 |

The gain holds under both labellings and both views.

## 3. Attribution — what actually does the work

| arm | holdout AUC | PR-AUC |
|---|---|---|
| champion (single site) | 0.8987 | 0.7031 |
| E0 pooled, **not** normalised | 0.9248 | 0.7413 |
| **E pooled + threshold-normalised** | **0.9560** | **0.8062** |

Pooling alone buys **+0.026**; expressing every chlorophyll feature **in units of that site-month's
own p90** buys another **+0.031**. The normalisation is not cosmetic — without it, a model trained on
Santa Monica (p90 49.3) and applied to Newport (p90 16.1) is reading a different quantity entirely.

## 4. The arm I rejected, and why that matters

The long-memory feature family (multi-scale z-scores, 180/365-day peak memory, days-since-last-bloom,
decline-from-peak, acceleration, volatility) **looked like a win on the holdout**: +0.0269, CI
[+0.0099,+0.0455], excludes zero.

Then I ran the **paired** inner-CV comparison on the same rows:
**A 0.8307 → B 0.8061, ΔAUC −0.0246 [−0.0381,−0.0112] — excludes zero, negative.**

Same magnitude, opposite direction, both CIs excluding zero. That is a contradiction, not an
improvement, and the honest call is to reject the family. It is exactly the trap this project has
fallen into before (a change that only looks good on one window).

I also found and fixed a **lookahead leak** while auditing: `chl_anom_seas` used a monthly mean
computed over the *whole series*, so holdout values informed a holdout feature. It is now computed
from the train portion only. Fixing it did not rescue B.

## 5. The operating point, done honestly

The 0.09 threshold comes from the cost-loss rule (R = 10 → p\* = 1/(1+R) = 0.0909) and was derived
for the **champion's** probability scale. The pooled model's raw scores sit on a different scale, so
quoting its precision at 0.09 directly (0.588) would be meaningless. A Platt map was therefore fitted
on **train out-of-fold predictions only** and applied to the holdout — monotone, so AUC is unchanged
(0.9560 → 0.9560), as it must be.

Holdout, same 0.09 cost-loss point:

| arm | AUC | PR-AUC | Precision | Recall | alerts |
|---|---|---|---|---|---|
| A champion | 0.8987 | 0.7031 | 0.738 | 0.615 | 65 |
| E pooled (raw) | 0.9560 | 0.8062 | 0.588 | 0.859 | 114 |
| **E pooled (calibrated)** | **0.9560** | **0.8062** | **0.728** | **0.756** | 81 |

**Same precision, +14 points of recall** (0.615 → 0.756) at the same operating point. For a plant
whose cost ratio is 10:1, that is the gain that matters.

## 6. What did *not* improve (stated plainly)

**The event-level claims are already saturated.** Both models score **10 of 10 majors caught, 2 of 2
medium, 12 of 12 periods covered**; median lead 10 days (champion) v 9 days (pooled), range 2–30 v
3–30. The champion was already perfect on that scoreboard, so pooling cannot improve it — the gain
shows up in ranking quality and in recall at the operating point, not in the headline event count.
Any deck that claims "more majors caught" from this change would be misreporting it.

## 7. Reproduce

```bash
python3 data/scripts/california_improve.py        # parity + the full arm sweep + both scoreboards
python3 data/scripts/california_pooled_final.py   # ablation, calibration, claims, figure
```

Artefacts: `data/bloomshield_pooled.joblib` (the pooled model — the shipping champion is NOT
overwritten), `docs/figures/california_pooled_gain.png`.

## 8. If this is shipped, what it touches

`train_champion.py` (recipe), `webapp/public/model.json` (the browser must mirror the normalisation
and the Platt map — this is the parity trap the project has hit before), the case study numbers, the
Streamlit tabs, the live panel. That is a deliberate change, not a side effect, so it is left as a
proposal.
