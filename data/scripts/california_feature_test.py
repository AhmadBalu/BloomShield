#!/usr/bin/env python3
"""Does the Tampa feature gain transfer to the SHIPPING California champion?

Everything here replicates train_champion.py's protocol exactly — same sites, same pooled
seasonal-p90 label built from TRAIN slices only, same frozen cutoff (2024-08-11), same model
parameters, same operating point. Nothing in the shipping trainer is touched; this script only
*measures* an alternative.

Three arms, so the comparison is honest:
  A  champion features, champion row set      -> must reproduce the documented 0.899 (parity check)
  B0 champion features, restricted to the rows B can use  -> isolates the row-subset effect
  B  champion features + temporal in-situ features, same rows as B0
     => B - B0 is the true feature effect; B0 - A is the effect of dropping warm-up rows.

The added features are the ones that gave the only CI-excluding-zero gain at Tampa Bay: multi-scale
rolling z-scores, peak/min memory, decline-from-peak, acceleration, and bloom-history state. All
lagged >= 1 day, so nothing is assumed known at the decision instant.

Run: python3 data/scripts/california_feature_test.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score, roc_auc_score

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DATA = REPO / "machine learning" / "bloom-onset-poc" / "data"

HORIZON, PCTL = 7, 0.90
CUTOFF = pd.Timestamp("2024-08-11")
WATCH = 0.09
LAGS = (1, 2, 3, 5, 7, 14, 30, 60)
WINDOWS = (7, 30, 90)
CHAMPION = ([f"chl_lag{k}" for k in LAGS]
            + [f"chl_mean{w}" for w in WINDOWS] + [f"chl_max{w}" for w in WINDOWS]
            + ["chl_ratio7", "chl_slope7", "chl_slope14", "temp", "temp_drop7",
               "doy_sin", "doy_cos", "bloom_margin"])
# --- the Tampa-winning temporal set, adapted to this protocol
ZT = (7, 14, 30, 60, 90, 365)
MEM = (14, 60, 90, 365)
EXTRA = ([f"t_z{w}" for w in ZT] + [f"t_max{w}" for w in MEM] + [f"t_min{w}" for w in MEM]
         + ["t_decline", "t_accel", "t_streak_above", "t_days_since_bloom", "t_ratio30_90"])


def load_sites() -> dict[str, pd.DataFrame]:
    sites = {}
    for name in ("newport", "santamonica", "scripps", "stearns"):
        d = pd.read_csv(DATA / f"{name}_daily.csv", parse_dates=[0], index_col=0)
        d.index = pd.to_datetime(d.index, utc=True).tz_localize(None)
        sites[name] = d[d["chl"].notna()]
    return sites


def pooled_p90(sites: dict[str, pd.DataFrame]) -> pd.Series:
    train_slices = [sites["newport"].iloc[: int(len(sites["newport"]) * 0.75)],
                    sites["santamonica"].iloc[: int(len(sites["santamonica"]) * 0.75)],
                    sites["stearns"]]
    pool = pd.concat(train_slices)
    return pool.groupby(pool.index.month)["chl"].quantile(PCTL)


def build(d: pd.DataFrame, mp90: pd.Series, extra: bool) -> pd.DataFrame:
    f = pd.DataFrame(index=d.index)
    for k in LAGS:
        f[f"chl_lag{k}"] = d["chl"].shift(k)
    for w in WINDOWS:
        f[f"chl_mean{w}"] = d["chl"].shift(1).rolling(w).mean()
        f[f"chl_max{w}"] = d["chl"].shift(1).rolling(w).max()
    f["chl_ratio7"] = d["chl"].shift(1) / (d["chl"].shift(1).rolling(30).mean() + 0.1)
    f["chl_slope7"] = d["chl"].shift(1) - d["chl"].shift(8)
    f["chl_slope14"] = d["chl"].shift(1) - d["chl"].shift(15)
    f["temp"] = d["temp"].shift(1)
    f["temp_drop7"] = d["temp"].shift(1) - d["temp"].shift(8)
    f["doy_sin"] = np.sin(2 * np.pi * d.index.dayofyear / 365.25)
    f["doy_cos"] = np.cos(2 * np.pi * d.index.dayofyear / 365.25)
    f["bloom_margin"] = d["chl"] - d.index.map(lambda x: mp90.get(x.month, np.nan))
    if extra:
        c = d["chl"]
        for w in ZT:
            m, s = c.rolling(w, min_periods=max(3, w // 6)).mean(), c.rolling(w, min_periods=max(3, w // 6)).std()
            f[f"t_z{w}"] = ((c - m) / s).shift(1)
        for w in MEM:
            f[f"t_max{w}"] = c.shift(1).rolling(w, min_periods=max(3, w // 6)).max()
            f[f"t_min{w}"] = c.shift(1).rolling(w, min_periods=max(3, w // 6)).min()
        f["t_decline"] = c.shift(1) - c.shift(1).rolling(14, min_periods=3).max()
        f["t_accel"] = f["chl_slope7"] - f["chl_slope14"]
        thr = d.index.map(lambda x: mp90.get(x.month, np.nan))
        above = (d["chl"].values > np.asarray(thr)).astype(float)
        f["t_streak_above"] = pd.Series(above, index=d.index).rolling(30, min_periods=1).sum().shift(1)
        ab = pd.Series(above, index=d.index)
        # days since the last above-threshold day (365-day lookback)
        def since(x):
            nz = np.nonzero(x)[0]
            return len(x) - 1 - np.max(nz) if len(nz) else len(x)
        f["t_days_since_bloom"] = ab.rolling(365, min_periods=1).apply(since, raw=True).shift(1)
        f["t_ratio30_90"] = (c.shift(1).rolling(30, min_periods=5).mean()
                             / (c.shift(1).rolling(90, min_periods=10).mean() + 0.1))
    return f


def labels(d: pd.DataFrame, mp90: pd.Series):
    thr = np.asarray(d.index.map(lambda x: mp90.get(x.month, np.nan)))
    is_bloom = pd.Series((d["chl"].values > thr).astype(int), index=d.index)
    fut = is_bloom.rolling(HORIZON).max().shift(-HORIZON)
    return ((fut >= 1) & (is_bloom == 0)).astype(int), is_bloom


def run(X: pd.DataFrame, y: pd.Series, feats: list[str], tag: str):
    Xtr, ytr = X[X.index <= CUTOFF][feats], y[X.index <= CUTOFF]
    Xte, yte = X[X.index > CUTOFF][feats], y[X.index > CUTOFF]
    m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=400,
                                       max_leaf_nodes=31, min_samples_leaf=40,
                                       random_state=0).fit(Xtr, ytr)
    p = m.predict_proba(Xte)[:, 1]
    alert = (p >= WATCH).astype(int)
    r = {"tag": tag, "n_train": len(Xtr), "n_holdout": len(Xte), "pos": int(yte.sum()),
         "auc": roc_auc_score(yte, p), "pr": average_precision_score(yte, p),
         "prec": precision_score(yte, alert, zero_division=0),
         "rec": recall_score(yte, alert, zero_division=0)}
    print(f"  {tag:34s} n_tr {r['n_train']:5d} n_te {len(Xte):4d} pos {r['pos']:3d} | "
          f"AUC {r['auc']:.4f} | PR {r['pr']:.4f} | P@9 {r['prec']:.3f} | R@9 {r['rec']:.3f}")
    return r, p, yte


def main() -> int:
    sites = load_sites()
    mp90 = pooled_p90(sites)
    d = sites["newport"]
    y, is_bloom = labels(d, mp90)

    Xc = build(d, mp90, extra=False)
    Xe = build(d, mp90, extra=True)
    print("=== arms (frozen holdout: train <= 2024-08-11) ===")
    # A: champion exactly as shipped
    okA = Xc.notna().all(axis=1)
    rA, pA, yA = run(Xc[okA], y[okA], CHAMPION, "A champion (as shipped)")

    # B0/B: same row set, with and without the extra features
    okB = Xe[CHAMPION + EXTRA].notna().all(axis=1)
    Xb, yb = Xe[okB], y[okB]
    rB0, pB0, yB = run(Xb, yb, CHAMPION, "B0 champion feats, B's rows")
    rB, pB, _ = run(Xb, yb, CHAMPION + EXTRA, "B  + temporal in-situ feats")

    # paired bootstrap on the SAME rows: B vs B0
    rng = np.random.default_rng(0); d_ = []
    for _ in range(3000):
        i = rng.integers(0, len(yB), len(yB))
        if yB.values[i].sum() in (0, len(i)):
            continue
        d_.append(roc_auc_score(yB.values[i], pB[i]) - roc_auc_score(yB.values[i], pB0[i]))
    lo, hi = np.percentile(d_, [2.5, 97.5])
    print(f"\n  TRUE FEATURE EFFECT (B - B0, same rows): dAUC {rB['auc']-rB0['auc']:+.4f} "
          f"| 95% CI [{lo:+.4f}, {hi:+.4f}] | {'excludes zero' if lo > 0 or hi < 0 else 'INCLUDES zero'}")
    print(f"  row-subset effect (B0 - A): {rB0['auc']-rA['auc']:+.4f}")
    print(f"\n  parity check: arm A must reproduce the shipped 0.899 -> got {rA['auc']:.4f} "
          f"{'OK' if abs(rA['auc'] - 0.899) < 0.002 else 'MISMATCH'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
