#!/usr/bin/env python3
"""Strict holdout evaluation for the paper: baselines, block-bootstrap CIs, ablation.

Everything here reads the frozen split and the champion recipe in train_champion.py;
nothing is tuned on the holdout.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_score, recall_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
import train_champion as tc

rng = np.random.default_rng(0)


def scores(y, p, rate=None):
    if rate is None:
        a = (p >= tc.WATCH).astype(int)
    else:                      # matched operating point: top-k scores, same alert rate
        k = max(1, int(round(rate * len(p))))
        a = (p >= np.sort(p)[-k]).astype(int)
    return {
        "auc": roc_auc_score(y, p),
        "pr_auc": average_precision_score(y, p),
        "precision": precision_score(y, a, zero_division=0),
        "recall": recall_score(y, a, zero_division=0),
        "alert_rate": float(a.mean()),
    }


def block_bootstrap(y, p, blocks=30, n=2000):
    """Moving-block bootstrap: preserves short-range dependence in daily labels."""
    m = len(y)
    starts = np.arange(0, m - blocks + 1)
    out = {"auc": [], "pr_auc": [], "precision": [], "recall": []}
    for _ in range(n):
        s = rng.choice(starts)
        # concatenate random blocks until m days are covered
        idx = []
        while len(idx) < m:
            st = rng.choice(starts)
            idx.extend(range(st, st + blocks))
        idx = np.array(idx[:m])
        yy, pp = y[idx], p[idx]
        if yy.sum() == 0 or yy.sum() == len(yy):
            continue
        sc = scores(yy, pp)
        for k in out:
            out[k].append(sc[k])
    return {k: (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)), float(np.std(v)))
            for k, v in out.items() if v}


def main():
    sites = tc.load_sites()
    mp90 = tc.pooled_p90(sites)
    d = sites["newport"]
    y, is_bloom = tc.labels(d, mp90)
    X = tc.build_features(d, mp90)
    ok = X.notna().all(axis=1)
    X, y, is_bloom = X[ok], y[ok], is_bloom[ok]

    tr = X.index <= tc.CUTOFF
    Xtr, ytr, Xte, yte = X[tr], y[tr], X[~tr], y[~tr]
    chl_te = d.loc[Xte.index, "chl"]
    bloom_te = is_bloom.loc[Xte.index]

    # ---- champion ----
    clf = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                         max_iter=400, max_leaf_nodes=31,
                                         min_samples_leaf=40, random_state=0).fit(Xtr, ytr)
    p = clf.predict_proba(Xte)[:, 1]

    res = {"n_holdout": int(len(yte)), "onset_rate": float(yte.mean()),
           "champion": scores(yte.values, p),
           "champion_ci": block_bootstrap(yte.values, p)}

    # ---- baselines (no fitting on holdout) ----
    rate = res["champion"]["alert_rate"]
    base = {}
    pers = bloom_te.shift(1).fillna(0).astype(float).values
    margin_today = (chl_te - chl_te.index.map(lambda x: mp90.get(x.month, np.nan))).values
    month_rate = ytr.groupby(ytr.index.month).mean()
    clim = pd.Series(Xte.index.month, index=Xte.index).map(month_rate).fillna(ytr.mean()).values
    lr = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                       LogisticRegression(max_iter=2000, C=1.0, random_state=0)).fit(Xtr, ytr)

    vectors = {
        "persistence_state": pers + 1e-6 * margin_today,
        "margin_today": margin_today,
        "climatology": clim,
        "logistic_regression": lr.predict_proba(Xte)[:, 1],
        # fair persistence analogue: 3-day chlorophyll slope, cut at the TRAIN 90th
        # percentile. Uses information up to yesterday only and is not conditioned on
        # today's bloom state, so the non-bloom-day population does not handicap it.
        "rising_trend_3d": (d.loc[Xte.index, "chl"].shift(1) - d.loc[Xte.index, "chl"].shift(4)
                            ).fillna(0).values,
    }
    for name, v in vectors.items():
        base[name] = {**scores(yte.values, v), **{("matched_" + k): val for k, val in
                       scores(yte.values, v, rate=rate).items() if k in ("precision", "recall", "alert_rate")}}
    res["baselines"] = base
    res["matched_alert_rate"] = rate

    res["ablation"] = {}
    groups = {
        "lags only": [c for c in tc.FEATURES if c.startswith("chl_lag")],
        "+ rolling stats": [c for c in tc.FEATURES if c.startswith(("chl_lag", "chl_mean", "chl_max", "chl_ratio", "chl_slope"))],
        "+ seasonality": [c for c in tc.FEATURES if not c.startswith("temp")],
        "full (incl. SST)": list(tc.FEATURES),
    }
    for name, cols in groups.items():
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                           max_iter=400, max_leaf_nodes=31,
                                           min_samples_leaf=40, random_state=0).fit(Xtr[cols], ytr)
        pp = m.predict_proba(Xte[cols])[:, 1]
        res["ablation"][name] = {"n_features": len(cols), **scores(yte.values, pp)}

    res["reliability"] = {
        "brier": float(np.mean((p - yte.values) ** 2)),
        "brier_climatology": float(np.mean((clim - yte.values) ** 2)),
        "mean_predicted": float(p.mean()),
        "observed": float(yte.mean()),
    }

    # ---- economic sweep under Murphy cost-loss: act when p >= r, cost = r*alerts + misses
    def cost_at(pred, r):
        a = (pred >= r).astype(int)
        return float(r * a.sum() + int(((a == 0) & (yte.values == 1)).sum()))
    res["cost_sweep"] = {
        f"{r:g}": {"model": cost_at(p, r), "climatology": cost_at(clim, r),
                   "never_act": float(yte.sum()), "always_act": float(len(yte) * r)}
        for r in (0.02, 0.09, 0.1, 0.2, 0.33)
    }

    # ---- rolling origin inside the training period (AUC spread, not a selection tool)
    res["rolling_origin"] = []
    for c in ("2018-08-11", "2019-08-11", "2020-08-11", "2021-08-11", "2022-08-11"):
        c = pd.Timestamp(c)
        nxt = c + pd.DateOffset(years=1)
        trm, tem = X.index <= c, (X.index > c) & (X.index <= nxt)
        if y[tem].sum() < 5:
            continue
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                           max_iter=400, max_leaf_nodes=31,
                                           min_samples_leaf=40, random_state=0).fit(X[trm], y[trm])
        pp = m.predict_proba(X[tem])[:, 1]
        res["rolling_origin"].append({
            "origin": str(c.date()), "n_train": int(trm.sum()), "n_test": int(tem.sum()),
            "positives": int(y[tem].sum()),
            "auc": float(roc_auc_score(y[tem], pp)),
            "pr_auc": float(average_precision_score(y[tem], pp))})

    out = Path(__file__).resolve().parent / "data" / "strict_eval.json"
    out.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))
    print("\nwrote", out)


if __name__ == "__main__":
    main()
