"""Calibration on a held-out validation year, tuned logistic, and a leakage audit.

Nothing here touches the holdout for fitting: the isotonic map and the logistic's
regularisation are chosen on 2023-08-12..2024-08-11, the last year of training.
"""
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, brier_score_loss,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

import train_champion as tc

VAL_START = pd.Timestamp("2023-08-11")

sites = tc.load_sites()
mp90 = tc.pooled_p90(sites)
d = sites["newport"]
y, is_bloom = tc.labels(d, mp90)
X = tc.build_features(d, mp90)
ok = X.notna().all(axis=1)
X, y = X[ok], y[ok]

Xfit, yfit = X[X.index <= VAL_START], y[X.index <= VAL_START]
Xval, yval = X[(X.index > VAL_START) & (X.index <= tc.CUTOFF)], y[(X.index > VAL_START) & (X.index <= tc.CUTOFF)]
Xte, yte = X[X.index > tc.CUTOFF], y[X.index > tc.CUTOFF]

def gbm():
    return HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                          max_iter=400, max_leaf_nodes=31,
                                          min_samples_leaf=40, random_state=0)

clf_fit = gbm().fit(Xfit, yfit)
p_val = clf_fit.predict_proba(Xval)[:, 1]
iso = IsotonicRegression(out_of_bounds="clip", y_min=0.0, y_max=1.0).fit(p_val, yval)

champ = gbm().fit(X[X.index <= tc.CUTOFF], y[X.index <= tc.CUTOFF])
p_te = champ.predict_proba(Xte)[:, 1]
p_cal = iso.predict(p_te)

def at(thr, y_true=yte, p=p_te):
    a = (p >= thr).astype(int)
    return dict(thr=round(float(thr), 3), alerts=int(a.sum()), rate=round(float(a.mean()), 3),
                precision=round(float(precision_score(y_true, a, zero_division=0)), 3),
                recall=round(float(recall_score(y_true, a, zero_division=0)), 3),
                cost=None)

def cost_of(a, y_true, r, m):
    hit = int(((a == 1) & (y_true == 1)).sum())
    miss = int(((a == 0) & (y_true == 1)).sum())
    return r * int(a.sum()) + (1 - m) * hit + miss

npos = int(yte.sum())
out = {"n_holdout": len(yte), "n_pos": npos,
       "val": {"n": len(yval), "pos": int(yval.sum()), "base": round(float(yval.mean()), 3)},
       "uncal": {"auc": round(float(roc_auc_score(yte, p_te)), 4),
                 "pr": round(float(average_precision_score(yte, p_te)), 4),
                 "brier": round(float(brier_score_loss(yte, p_te)), 4),
                 "mean_p": round(float(p_te.mean()), 4),
                 "at_9pct": at(0.09)},
       "cal": {"auc": round(float(roc_auc_score(yte, p_cal)), 4),
               "pr": round(float(average_precision_score(yte, p_cal)), 4),
               "brier": round(float(brier_score_loss(yte, p_cal)), 4),
               "mean_p": round(float(p_cal.mean()), 4),
               "observed": round(float(yte.mean()), 4)}}

# Murphy rule on calibrated probabilities: p* = r/m
for m in (1.0, 0.8, 0.5):
    pstar = 0.09 / m
    row = at(pstar, p_cal=p_cal) if False else None
    a = (p_cal >= pstar).astype(int)
    out[f"cal_rule_m{m}"] = {"pstar": round(pstar, 3), "alerts": int(a.sum()),
                             "rate": round(float(a.mean()), 3),
                             "precision": round(float(precision_score(yte, a, zero_division=0)), 3),
                             "recall": round(float(recall_score(yte, a, zero_division=0)), 3),
                             "cost": round(float(cost_of(a, yte, 0.09, m)), 2),
                             "never": npos, "always": round(float(0.09 * len(yte) + (1 - m) * npos), 2)}

# threshold chosen on the validation year for the same cost pair, then applied to the holdout
a_val = (p_val >= 0).astype(int)
grid = np.round(np.arange(0.01, 0.61, 0.01), 2)
best = {}
for m in (1.0, 0.8, 0.5):
    costs = [(cost_of((p_val >= t).astype(int), yval, 0.09, m), t) for t in grid]
    c, t = min(costs)
    a = (p_te >= t).astype(int)
    best[f"m{m}"] = {"thr_val": round(float(t), 2), "cost_val": float(c),
                     "alerts": int(a.sum()), "precision": round(float(precision_score(yte, a, zero_division=0)), 3),
                     "recall": round(float(recall_score(yte, a, zero_division=0)), 3),
                     "cost_hold": round(float(cost_of(a, yte, 0.09, m)), 2)}
out["selected_on_val"] = best

# tuned logistic on identical features, chosen on the validation year
logit = make_pipeline(StandardScaler(), LogisticRegression(max_iter=4000, random_state=0))
gs = GridSearchCV(logit, {"logisticregression__C": [0.003, 0.01, 0.03, 0.1, 0.3, 1, 3]},
                  scoring="average_precision", cv=3, n_jobs=1).fit(Xfit, yfit)
p_log = gs.best_estimator_.predict_proba(Xte)[:, 1]
a_log = (p_log >= np.sort(p_log)[-61]).astype(int)
out["logistic_tuned"] = {"C": float(gs.best_params_["logisticregression__C"]),
                         "auc": round(float(roc_auc_score(yte, p_log)), 4),
                         "pr": round(float(average_precision_score(yte, p_log)), 4),
                         "precision": round(float(precision_score(yte, a_log, zero_division=0)), 3),
                         "recall": round(float(recall_score(yte, a_log, zero_division=0)), 3)}

# ---------------- leakage audit ----------------
# (a) which features at day t change when only day t's chlorophyll changes?
i = 300
j = X.index[i]
d2 = d.copy()
d2.loc[j, "chl"] = d2.loc[j, "chl"] + 5.0
X2 = tc.build_features(d2, mp90).reindex(X.index)
diff_same = [c for c in X.columns if not np.isclose(X.loc[j, c], X2.loc[j, c], equal_nan=True)]
# (b) do features at day t change when every observation after t is destroyed?
d3 = d.copy()
future = d3.index > j
d3.loc[future, ["chl", "temp"]] = np.nan
X3 = tc.build_features(d3, mp90).reindex(X.index)
diff_future = [c for c in X.columns if not np.isclose(X.loc[j, c], X3.loc[j, c], equal_nan=True)]
out["leak"] = {"same_day_features": diff_same, "future_perturbation_features": diff_future,
               "row": str(j.date()), "n_features": len(X.columns)}

json.dump(out, open("data/calibration_audit.json", "w"), indent=1)
print(json.dumps(out, indent=1))
