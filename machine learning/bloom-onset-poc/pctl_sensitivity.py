"""Percentile-definition sensitivity: how much does the 'bloom day' cut matter?

Re-runs the champion recipe at the 85th, 90th and 95th seasonal percentile with
everything else fixed, and reports holdout AUC / PR-AUC and the bloom-day count.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, roc_auc_score

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import train_champion as tc  # noqa: E402


def run(pctl: float) -> dict:
    tc.PCTL = pctl
    sites = tc.load_sites()
    mp = tc.pooled_p90(sites)
    d = sites["newport"]
    y, is_bloom = tc.labels(d, mp)
    X = tc.build_features(d, mp)

    keep = X.notna().all(axis=1) & y.notna()
    X, y, bloom = X[keep], y[keep], is_bloom[keep]

    Xtr, ytr = X[X.index <= tc.CUTOFF], y[X.index <= tc.CUTOFF]
    Xte, yte = X[X.index > tc.CUTOFF], y[X.index > tc.CUTOFF]

    clf = HistGradientBoostingClassifier(
        max_iter=400, learning_rate=0.05, max_leaf_nodes=31,
        min_samples_leaf=40, l2_regularization=1.0, random_state=0).fit(Xtr, ytr)
    p = clf.predict_proba(Xte)[:, 1]

    hold_bloom = bloom[bloom.index > tc.CUTOFF]
    return {
        "percentile": pctl,
        "holdout_days": int(len(yte)),
        "onset_rate": round(float(yte.mean()), 4),
        "bloom_days": int(hold_bloom.sum()),
        "bloom_day_share": round(float(hold_bloom.mean()), 4),
        "auc": round(float(roc_auc_score(yte, p)), 4),
        "pr_auc": round(float(average_precision_score(yte, p)), 4),
    }


if __name__ == "__main__":
    out = [run(q) for q in (0.85, 0.90, 0.95)]
    json.dump(out, open(HERE / "reports_pctl_sensitivity.json", "w"), indent=1)
    for r in out:
        print(r)
