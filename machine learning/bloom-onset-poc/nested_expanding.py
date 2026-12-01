"""Nested expanding-origin evaluation with per-fold thresholds.

Reviewer objection: the earlier nested run used thresholds computed once at the frozen
split, so test years 2019--2023 were labelled with water from after their own test
window. Here every fold recomputes its thresholds from its own training window only.
"""
import json
import sys

sys.path.insert(0, "/root/bloomshield Latest/machine learning/bloom-onset-poc")

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score

import train_champion as tc

sites = tc.load_sites()
out = []

for year in range(2019, 2024):
    cut = pd.Timestamp(f"{year}-08-11")
    nxt = pd.Timestamp(f"{year + 1}-08-11")
    pool = pd.concat([s[s.index <= cut] for s in sites.values()])
    mp = pool.groupby(pool.index.month)["chl"].quantile(tc.PCTL)

    d = sites["newport"]
    y, _ = tc.labels(d, mp)
    X = tc.build_features(d, mp)
    ok = X.notna().all(axis=1)
    X, y = X[ok], y[ok]
    tr = X.index <= cut
    te = (X.index > cut) & (X.index <= nxt)
    if te.sum() < 100:
        continue
    clf = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                         max_iter=400, max_leaf_nodes=31,
                                         min_samples_leaf=40, random_state=0).fit(X[tr], y[tr])
    p = clf.predict_proba(X[te])[:, 1]
    auc = roc_auc_score(y[te], p)
    pr = average_precision_score(y[te], p)

    a = (p >= tc.WATCH).astype(int)
    hit = int(((a == 1) & (y[te].values == 1)).sum())
    miss = int(((a == 0) & (y[te].values == 1)).sum())
    model_cost = 0.09 * int(a.sum()) + (1 - 0.5) * hit + miss
    never = float(y[te].sum())
    out.append({"fold": year, "n": int(te.sum()), "pos": int(y[te].sum()),
                "auc": round(float(auc), 4), "pr": round(float(pr), 4),
                "alerts": int(a.sum()), "model_cost": round(float(model_cost), 2),
                "never": never, "saving": round(1 - model_cost / never, 4) if never else None})
    print(out[-1])

aucs = [o["auc"] for o in out]
sav = [o["saving"] for o in out if o["saving"] is not None]
print("mean auc", round(float(np.mean(aucs)), 4), "min", min(aucs), "max", max(aucs))
print("mean saving", round(float(np.mean(sav)), 4))
json.dump({"folds": out, "mean_auc": float(np.mean(aucs)),
           "mean_saving": float(np.mean(sav))},
          open("/root/bloomshield Latest/machine learning/bloom-onset-poc/analysis/nested_expanding.json", "w"), indent=1)
