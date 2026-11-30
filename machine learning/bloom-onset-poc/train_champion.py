#!/usr/bin/env python3
"""
BloomShield — champion trainer + browser exporter (THE missing piece).

WHY THIS FILE EXISTS
--------------------
The documented numbers and the numbers the website actually ran disagreed (the docs
quoted AUC 0.887; the browser model measured 0.870). The root cause was that there was
no committed recipe: training happened in an interactive session and only its outputs
were saved, so nothing could be re-derived — and the browser's feature builder quietly
drifted away from the research feature builder.

This script is now the single source of truth. It trains the champion, measures it on
the frozen holdout, trains the severity model, and exports BOTH to
webapp/public/model.json in a form the browser can execute.

Run:  python3 train_champion.py            (from machine learning/bloom-onset-poc/)
Out:  data/bloomshield_champion.joblib  +  ../../webapp/public/model.json

Everything here is deterministic (random_state=0), so re-running reproduces the
same model and the same measured numbers.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.metrics import (average_precision_score, precision_score,
                            recall_score, roc_auc_score)

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
WEB_MODEL = HERE.parent.parent / "webapp" / "public" / "model.json"

HORIZON = 7          # onset = a bloom day within the next 7 days
PCTL = 0.90          # bloom day = chl above the pooled seasonal 90th percentile
CUTOFF = pd.Timestamp("2024-08-11")   # frozen split: train <= cutoff < holdout
SEV_HORIZON = 10     # severity target: rolling forward max over 10 days
WATCH = 0.09         # operating point (cost ratio R >= 9)
LAGS = (1, 2, 3, 5, 7, 14, 30, 60)
WINDOWS = (7, 30, 90)
FEATURES = ([f"chl_lag{k}" for k in LAGS]
            + [f"chl_mean{w}" for w in WINDOWS] + [f"chl_max{w}" for w in WINDOWS]
            + ["chl_ratio7", "chl_slope7", "chl_slope14", "temp", "temp_drop7",
               "doy_sin", "doy_cos", "bloom_margin"])


def load_sites() -> dict[str, pd.DataFrame]:
    sites = {}
    for name in ("newport", "santamonica", "scripps", "stearns"):
        p = DATA / f"{name}_daily.csv"
        d = pd.read_csv(p, parse_dates=[0], index_col=0)
        d.index = pd.to_datetime(d.index, utc=True).tz_localize(None)
        sites[name] = d[d["chl"].notna()]
    return sites


def pooled_p90(sites: dict[str, pd.DataFrame]) -> pd.Series:
    """Seasonal thresholds from TRAIN-period observations at every training site.

    The slices are truncated at the frozen split date: no observation dated after
    CUTOFF enters the threshold, at any station. (The earlier version used Stearns
    Wharf in full, which let holdout-period water into the label definition.)
    """
    train_slices = [sites["newport"].iloc[: int(len(sites["newport"]) * 0.75)],
                    sites["santamonica"].iloc[: int(len(sites["santamonica"]) * 0.75)],
                    sites["stearns"]]
    train_slices = [s[s.index <= CUTOFF] for s in train_slices]
    pool = pd.concat(train_slices)
    return pool.groupby(pool.index.month)["chl"].quantile(PCTL)


def build_features(d: pd.DataFrame, mp90: pd.Series) -> pd.DataFrame:
    """The feature recipe the browser MUST mirror exactly (see webapp/src/lib/features.ts)."""
    f = pd.DataFrame(index=d.index)
    for k in LAGS:
        f[f"chl_lag{k}"] = d["chl"].shift(k)
    for w in WINDOWS:
        # lagged by one day: today's decision may only use information up to yesterday
        f[f"chl_mean{w}"] = d["chl"].shift(1).rolling(w).mean()
        f[f"chl_max{w}"] = d["chl"].shift(1).rolling(w).max()
    f["chl_ratio7"] = d["chl"].shift(1) / (d["chl"].shift(1).rolling(30).mean() + 0.1)
    f["chl_slope7"] = d["chl"].shift(1) - d["chl"].shift(8)
    f["chl_slope14"] = d["chl"].shift(1) - d["chl"].shift(15)
    f["temp"] = d["temp"].shift(1)
    f["temp_drop7"] = d["temp"].shift(1) - d["temp"].shift(8)
    f["doy_sin"] = np.sin(2 * np.pi * d.index.dayofyear / 365.25)
    f["doy_cos"] = np.cos(2 * np.pi * d.index.dayofyear / 365.25)
    # distance above this month's seasonal threshold — the label's own yardstick
    f["bloom_margin"] = d["chl"] - d.index.map(lambda x: mp90.get(x.month, np.nan))
    return f[FEATURES]


def labels(d: pd.DataFrame, mp90: pd.Series) -> tuple[pd.Series, pd.Series]:
    thr = d.index.map(lambda x: mp90.get(x.month, np.nan))
    is_bloom = pd.Series((d["chl"].values > np.asarray(thr)).astype(int), index=d.index)
    fut = is_bloom.rolling(HORIZON).max().shift(-HORIZON)
    y = ((fut >= 1) & (is_bloom == 0)).astype(int)          # onset only
    return y, is_bloom


def main() -> int:
    sites = load_sites()
    mp90 = pooled_p90(sites)
    d = sites["newport"]

    y, is_bloom = labels(d, mp90)
    X = build_features(d, mp90)
    ok = X.notna().all(axis=1)
    X, y = X[ok], y[ok]

    Xtr, ytr = X[X.index <= CUTOFF], y[X.index <= CUTOFF]
    Xte, yte = X[X.index > CUTOFF], y[X.index > CUTOFF]

    clf = HistGradientBoostingClassifier(
        learning_rate=0.05, l2_regularization=1.0, max_iter=400, max_leaf_nodes=31,
        min_samples_leaf=40, random_state=0).fit(Xtr, ytr)
    p_te = clf.predict_proba(Xte)[:, 1]
    alert = (p_te >= WATCH).astype(int)

    metrics = {
        "onset_auc": round(float(roc_auc_score(yte, p_te)), 4),
        "onset_pr_auc": round(float(average_precision_score(yte, p_te)), 4),
        "onset_precision_at_9": round(float(precision_score(yte, alert, zero_division=0)), 4),
        "onset_recall_at_9": round(float(recall_score(yte, alert, zero_division=0)), 4),
    }

    # ---- severity: predicted forward peak (the second model the panel needs) ----
    # max chlorophyll over the NEXT 10 days, at the decision time (no leakage: window starts at t+1)
    fwd_peak = d["chl"][::-1].rolling(SEV_HORIZON, min_periods=1).max()[::-1].shift(-1)
    sev_y = np.log1p(fwd_peak.reindex(X.index)).dropna()
    sev_X = X.reindex(sev_y.index)
    reg = HistGradientBoostingRegressor(
        learning_rate=0.05, l2_regularization=1.0, max_iter=400, max_leaf_nodes=31,
        min_samples_leaf=40, random_state=0).fit(sev_X[sev_X.index <= CUTOFF], sev_y[sev_y.index <= CUTOFF])
    sev_pred = reg.predict(sev_X[sev_X.index > CUTOFF])
    sev_true = sev_y[sev_y.index > CUTOFF]
    metrics["severity_r2_log"] = round(float(1 - ((sev_true - sev_pred) ** 2).sum() / ((sev_true - sev_true.mean()) ** 2).sum()), 4)
    metrics["severity_spearman"] = round(float(pd.Series(sev_true.values).corr(pd.Series(sev_pred), method="spearman")), 4)

    # ---- dependent claims, recomputed on THIS model so nothing drifts ----
    hold = pd.DataFrame({"chl": d.loc[Xte.index, "chl"], "is_bloom": is_bloom.loc[Xte.index],
                         "alert": alert}, index=Xte.index)
    periods, cur = [], None
    for ts, r in hold.iterrows():
        if r.is_bloom == 1:
            if cur is None:
                cur = {"start": ts, "days": 0, "peak": 0.0}
            cur["days"] += 1
            cur["peak"] = max(cur["peak"], r.chl)
        elif cur is not None:
            periods.append(cur); cur = None
    if cur is not None:
        periods.append(cur)

    def lead_days(start, cap=30):
        pre = hold[(hold.index < start) & (hold["alert"] == 1)
                   & (hold.index >= start - pd.Timedelta(days=cap))]
        return None if pre.empty else int((start - pre.index.min()).days)

    tier = [p for p in periods if p["peak"] >= 35]
    medium = [p for p in periods if 15 <= p["peak"] < 35]
    tier_leads = [lead_days(p["start"]) for p in tier]
    caught = [x for x in tier_leads if x is not None]
    claims = {
        "majors": len(tier), "majors_caught": len(caught),
        "medium": len(medium), "medium_caught": sum(1 for p in medium if lead_days(p["start"]) is not None),
        "periods": len(periods), "periods_covered": sum(1 for p in periods if lead_days(p["start"]) is not None),
        "median_lead_days": int(np.median(caught)) if caught else None,
        "lead_range": [min(caught), max(caught)] if caught else None,
    }

    print("=== champion, measured on the frozen holdout ===")
    print(f"n_train {len(Xtr)} | n_holdout {len(Xte)} | onset rate {yte.mean():.1%}")
    for k, v in metrics.items():
        print(f"  {k}: {v}")
    print(f"  claims: {claims}")

    # ---- export ----
    joblib.dump({"model": clf, "severity": reg, "features": FEATURES, "mp90": mp90,
                 "cutoff": str(CUTOFF), "watch": WATCH, "metrics": metrics, "claims": claims},
                DATA / "bloomshield_champion.joblib")

    def export_ensemble(est, n_out: int) -> dict:
        trees = []
        for it in est._predictors:
            for tp in it:                       # binary -> one tree per iteration
                nodes = tp.nodes
                f_, bt, l_, r_, v_, m_ = [], [], [], [], [], []
                for nd in nodes:
                    if nd["is_leaf"]:
                        f_.append(0); bt.append(-1.0); l_.append(-1); r_.append(-1)
                        v_.append(float(nd["value"])); m_.append(0)
                    else:
                        # HistGB compares BIN indices, not raw values: the node carries the
                        # bin threshold and the caller bins the feature first. Comparing raw
                        # values against num_threshold is only approximately equivalent and
                        # diverges whenever two values land in the same bin.
                        f_.append(int(nd["feature_idx"])); bt.append(float(nd["bin_threshold"]))
                        l_.append(int(nd["left"])); r_.append(int(nd["right"])); v_.append(0.0)
                        m_.append(1 if nd["missing_go_to_left"] else 0)
                trees.append({"f": f_, "bt": bt, "l": l_, "r": r_, "v": v_, "m": m_})
        base = float(np.ravel(est._baseline_prediction)[0])
        return {"trees": trees, "lr": 1.0, "init": float(base), "n_estimators": len(trees)}

    med = Xtr.median()
    payload = {
        "version": "web-2.0",
        "trained_on": {"station": "Newport Beach Pier (SCCOOS/CALOOS)",
                       "n_train": int(len(Xtr)), "n_holdout": int(len(Xte)),
                       "train_end": str(CUTOFF.date()), "holdout": f"{Xte.index.min().date()}..{Xte.index.max().date()}"},
        "metrics": metrics, "claims": claims,
        "features": FEATURES,
        "imputer_median": [float(med[f]) for f in FEATURES],
        "bins": [[float(e) for e in clf._bin_mapper.bin_thresholds_[j]]
                 for j in range(len(clf._bin_mapper.bin_thresholds_))],
        "n_bins": int(clf._bin_mapper.n_bins),
        "missing_bin": int(clf._bin_mapper.missing_values_bin_idx_),
        "onset": export_ensemble(clf, 2),
        "severity": export_ensemble(reg, 1),
        "labels": {"p90_by_month": {str(k): float(v) for k, v in mp90.items()},
                   "mean_by_month": {str(k): float(v) for k, v in mp90.groupby(level=0).mean().items()}},
        "thresholds": {"operating_point": WATCH, "watch": WATCH, "major_peak": 35, "medium_peak": 15,
                       "prepare_severity_peak": 20, "act_cusum_h": 1.75, "act_cusum_drift": 0.5,
                       "p_null": round(float(ytr.mean()), 4)},
        "provenance": {"note": ("Trained by machine learning/bloom-onset-poc/train_champion.py; reproducible "
                                "(random_state=0). The browser executes this exact ensemble - the numbers in "
                                "'metrics' are measured on the frozen holdout and are the numbers the panel shows.")},
    }
    WEB_MODEL.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(f"\nwrote {WEB_MODEL} ({WEB_MODEL.stat().st_size//1024} KB) and data/bloomshield_champion.joblib")
    return 0


if __name__ == "__main__":
    sys.exit(main())
