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
    else:                      # matched operating point: exactly k alerts, ties broken by position
        k = max(1, int(round(rate * len(p))))
        order = np.argsort(-np.asarray(p), kind="stable")
        a = np.zeros(len(p), dtype=int)
        a[order[:k]] = 1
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

    # ---- episodic structure: how many episodes the holdout actually contains ----
    hold = pd.DataFrame({"chl": chl_te, "isb": bloom_te.values,
                         "p": p, "alert": (p >= tc.WATCH).astype(int)}, index=Xte.index)
    periods, cur = [], None
    for ts, r_ in hold.iterrows():
        if r_.isb == 1:
            if cur is None:
                cur = {"start": ts, "days": 0, "peak": 0.0}
            cur["days"] += 1
            cur["peak"] = max(cur["peak"], float(r_.chl))
        elif cur is not None:
            periods.append(cur)
            cur = None
    if cur is not None:
        periods.append(cur)

    # "flagged before onset" = at least one alert day (p >= 9%) in the k days
    # immediately preceding the episode's first bloom day. k = LEAD_WINDOW.
    LEAD_WINDOW = 7

    def lead(row):
        pre = hold[(hold.index < row["start"])
                   & (hold.index >= row["start"] - pd.Timedelta(days=LEAD_WINDOW))
                   & (hold["alert"] == 1)]
        return None if pre.empty else int((row["start"] - pre.index.min()).days)

    res["episodes"] = [
        {"start": str(q["start"].date()), "days": q["days"], "peak": round(q["peak"], 1),
         "tier": ("major" if q["peak"] >= 35 else "medium" if q["peak"] >= 15 else "minor"),
         "lead_days": lead(q)}
        for q in periods
    ]
    leads = [q["lead_days"] for q in res["episodes"] if q["lead_days"] is not None]
    res["episode_summary"] = {
        "n_episodes": len(periods),
        "n_major": sum(1 for q in periods if q["peak"] >= 35),
        "n_medium": sum(1 for q in periods if 15 <= q["peak"] < 35),
        "n_minor": sum(1 for q in periods if q["peak"] < 15),
        "bloom_days": int(sum(q["days"] for q in periods)),
        "positive_days": int(yte.sum()),
        "lead_window": LEAD_WINDOW,
        "n_flagged": len(leads),
        "median_lead": float(np.median(leads)) if leads else None,
        "lead_min": int(min(leads)) if leads else None,
        "lead_max": int(max(leads)) if leads else None,
        "leads_sorted": sorted(leads),
    }

    # ---- test 11: is the model reconstructing the label's own threshold? ----
    # (a) give the logistic the margin over the monthly threshold, and lagged
    #     margin, so a linear model can rebuild the threshold directly;
    # (b) give the logistic explicit seasonal x lag interactions.
    ytr_, yte_ = ytr, yte
    margin = (d.loc[X.index, "chl"] - X.index.map(lambda x: mp90.get(x.month, np.nan)))
    M = pd.DataFrame(index=X.index)
    for k in (1, 3, 5, 7):
        M[f"margin_lag{k}"] = margin.shift(k)
    Mtr, Mte = M[tr], M[~tr]
    inter_cols = [c for c in tc.FEATURES if c.startswith("chl_") or c == "bloom_margin"]
    I = pd.DataFrame(index=X.index)
    for c in inter_cols:
        for s in ("doy_sin", "doy_cos"):
            I[f"{c}_x_{s}"] = X[c] * X[s]
    Itr, Ite = I[tr], I[~tr]

    def fit_lr(cols_tr, cols_te):
        m = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                          LogisticRegression(max_iter=4000, C=1.0, random_state=0))
        m.fit(cols_tr, ytr_)
        return m.predict_proba(cols_te)[:, 1]

    variants = {
        "logistic_base_22": (Xtr, Xte),
        "logistic_margin_only": (margin[tr].to_frame(), margin[~tr].to_frame()),
        "logistic_plus_margin_lags": (pd.concat([Xtr, Mtr], axis=1), pd.concat([Xte, Mte], axis=1)),
        "logistic_plus_interactions": (pd.concat([Xtr, Itr], axis=1), pd.concat([Xte, Ite], axis=1)),
        "logistic_plus_both": (pd.concat([Xtr, Mtr, Itr], axis=1), pd.concat([Xte, Mte, Ite], axis=1)),
    }
    res["label_reconstruction"] = {}
    for name, (ctr, cte) in variants.items():
        v = fit_lr(ctr, cte)
        sc = scores(yte_.values, v, rate=rate)
        res["label_reconstruction"][name] = {
            "n_features": int(ctr.shape[1]),
            "auc": float(roc_auc_score(yte_, v)),
            "pr_auc": float(average_precision_score(yte_, v)),
            "matched_precision": float(sc["precision"]),
            "matched_recall": float(sc["recall"]),
            "matched_alert_rate": float(sc["alert_rate"]),
        }
    res["label_reconstruction_note"] = ("bloom_margin (today's chlorophyll minus this "
                                        "month's threshold) is already feature 22 of the "
                                        "logistic baseline, so (a) is partly the existing model; "
                                        "the margin-lag variants add the threshold at lags 1/3/5/7.")

    # ---- economic sweep under Murphy cost-loss with mitigation factor m ----
    # Action avoids a fraction m of the loss, so per day:
    #   alert & event: r + (1-m) | alert & no event: r | event & no alert: 1 | else 0
    # total = r*alerts + (1-m)*[events alerted] + [events not alerted]
    # optimal threshold p* = r/m  (m=1 recovers Murphy p* = r)
    ev = yte_.values.astype(int)

    def cost_at_m(pred, r, m):
        a = (pred >= r / m).astype(int) if m > 0 else np.zeros(len(pred), int)
        return float(r * a.sum() + (1 - m) * int(((a == 1) & (ev == 1)).sum())
                     + int(((a == 0) & (ev == 1)).sum()))

    res["cost_sweep"] = {}
    for m in (1.0, 0.8, 0.5):
        res["cost_sweep"][f"m={m:g}"] = {
            f"{r:g}": {"model": cost_at_m(p, r, m), "climatology": cost_at_m(clim, r, m),
                       "never_act": float(ev.sum()), "always_act": float(len(ev) * r + (1 - m) * ev.sum()),
                       "threshold": r / m}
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
