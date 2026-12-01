"""Calibrated cost sweep + episode flags at a matched alert budget.

Reproduces the numbers used in Section V-B/V-C of the term paper:
- calibrated (isotonic-on-validation) holdout scores of the champion,
- costs across r at m=1 with p* = r/m (Murphy on probabilities),
- crossover against always-acting and cost at r=0.33,
- episodes flagged (of the paper's 11 major+medium) at the 61-alert budget
  for champion, logistic regression, and the 3-day rising trend.
"""
import sys
import json

import numpy as np
import pandas as pd

sys.path.insert(0, ".")
import train_champion as tc  # noqa: E402
import calibrate_audit as ca  # noqa: E402
import eval_strict as es  # noqa: E402
from sklearn.isotonic import IsotonicRegression  # noqa: E402
from sklearn.linear_model import LogisticRegression  # noqa: E402

sites = tc.load_sites()
mp = tc.pooled_p90(sites)
d = sites["newport"]
y, bloom = tc.labels(d, mp)
X = tc.build_features(d, mp)
ok = X.notna().all(axis=1)
X, y, bloom = X[ok], y[ok], bloom[ok]

Xfit, yfit = X[X.index <= ca.VAL_START], y[X.index <= ca.VAL_START]
Xval, yval = X[(X.index > ca.VAL_START) & (X.index <= tc.CUTOFF)], y[(X.index > ca.VAL_START) & (X.index <= tc.CUTOFF)]
Xte, yte = X[X.index > tc.CUTOFF], y[X.index > tc.CUTOFF]

clf_fit = ca.gbm().fit(Xfit, yfit)
iso = IsotonicRegression(out_of_bounds="clip", y_min=0.0, y_max=1.0).fit(
    clf_fit.predict_proba(Xval)[:, 1], yval)
champ = ca.gbm().fit(X[X.index <= tc.CUTOFF], y[X.index <= tc.CUTOFF])
p = champ.predict_proba(Xte)[:, 1]
pc = iso.predict(p)
ps = pd.Series(p, index=Xte.index)
pc_s = pd.Series(pc, index=Xte.index)

from sklearn.metrics import roc_auc_score  # noqa: E402
print("calibrated AUC", round(roc_auc_score(yte, pc), 4))

hold = pd.DataFrame({"isb": bloom[Xte.index].fillna(0).astype(int).values,
                     "chl": d["chl"][Xte.index].values}, index=Xte.index)
eps = es.find_episodes(hold)
starts = [e["start"] for e in eps if e["tier"] in ("major", "medium")]
print("episodes major+medium:", len(starts), "all:", len(eps))

def ep_flags(score_s, idx, budget=61):
    thr = np.sort(score_s.values)[::-1][budget]
    n = 0
    for s in starts:
        w = es.window_rows(idx, s, 7)
        if len(w) and score_s.loc[w].max() >= thr:
            n += 1
    return n

lr = LogisticRegression(max_iter=2000).fit(X[X.index <= tc.CUTOFF], y[X.index <= tc.CUTOFF])
pl = pd.Series(lr.predict_proba(Xte)[:, 1], index=Xte.index)
trend = (d["chl"] - d["chl"].shift(3))[Xte.index]

flags = {"champion": ep_flags(ps, Xte.index),
         "logistic": ep_flags(pl, Xte.index),
         "trend": ep_flags(trend, Xte.index),
         "n_ep": len(starts)}
print("episode flags @61:", flags)

yv = yte.values
rows = []
for r in np.arange(0.005, 0.505, 0.005):
    a = (pc >= r).astype(int)
    cost = r * a.sum() + ((a == 0) & (yv == 1)).sum()
    rows.append((round(float(r), 3), int(a.sum()), round(float(cost), 2)))

cross = None
for r, a, c in rows:
    if c <= r * len(yte):
        cross = r
        break
print("crossover always:", cross)
for r, a, c in rows:
    if abs(r - 0.33) < 0.004:
        print("r=0.33 alerts", a, "cost", c)
    if abs(r - 0.09) < 0.004:
        print("r=0.09 alerts", a, "cost", c)

json.dump({"r": [o[0] for o in rows], "alerts": [o[1] for o in rows],
           "cost": [o[2] for o in rows], "crossover_always": cross,
           "ep_flags": flags}, open("reports_calibrated_sweep.json", "w"), indent=1)
print("saved")
