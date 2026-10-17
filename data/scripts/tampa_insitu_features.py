#!/usr/bin/env python3
"""Second pass: if the gain lives in the site's own record, how far can we push it?

The first ablation (tampa_feature_ablation.py) found that every EXTERNAL source — satellite,
physics, nutrients, wind — adds nothing or hurts, while derived in-situ features gave the only
positive, CI-excluding-zero gain (+0.021). So this script mines the record itself.

Two kinds of in-situ feature:
  * TEMPORAL — multi-scale rolling z-scores, peak memory, decline/persistence state, rates of
    change, count lags at bloom-relevant intervals.
  * SPATIAL — the FWC network reports several stations per day, so the SHAPE of the bloom matters:
    how many stations are above threshold, the spread between the worst and the typical station,
    whether the bloom is localised or bay-wide. None of this needs any external data.

Same protocol as before: blocked time CV (power to compare) + the frozen 2023+ holdout (clean).
Every addition is measured against the in-situ baseline on the same rows.

Run: python3 data/scripts/tampa_insitu_features.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "raw" / "florida_tampa_hab"
CUTOFF = pd.Timestamp("2023-01-01")
N_BLOCKS = 5


def build() -> pd.DataFrame:
    lab = pd.read_csv(LAB / "tampa_daily_label.csv", parse_dates=["date"]).set_index("date")
    idx = pd.date_range(lab.index.min(), lab.index.max(), freq="D")
    obs = lab["max_count"].reindex(idx)
    lc = np.log1p(obs.ffill())
    st = lab["stations"].reindex(idx)
    n = lab["samples"].reindex(idx)
    df = pd.DataFrame(index=idx)

    # ---- baseline (the same 7 the first ablation used)
    df["b_log_last"] = lc.shift(1)
    df["b_days_since"] = pd.Series([np.nan if pd.isna(v) else 0 for v in obs],
                                   index=idx).replace(0, np.nan).ffill().fillna(0)
    df["b_slope3"] = lc.diff().rolling(3).mean().shift(1)
    df["b_roll_z"] = ((lc - lc.rolling(30, min_periods=5).mean())
                      / lc.rolling(30, min_periods=5).std()).shift(1)
    df["b_rate"] = lc.diff().shift(1)
    doy = idx.dayofyear
    df["b_doy_sin"] = np.sin(2 * np.pi * doy / 365.25)
    df["b_doy_cos"] = np.cos(2 * np.pi * doy / 365.25)

    # ---- TEMPORAL extras
    T = {}
    for w in (7, 14, 60, 90, 365):
        m, s = lc.rolling(w, min_periods=3).mean(), lc.rolling(w, min_periods=3).std()
        T[f"z{w}"] = ((lc - m) / s).shift(1)
    for w in (14, 60, 90, 365):
        T[f"max{w}"] = lc.rolling(w, min_periods=3).max().shift(1)
        T[f"min{w}"] = lc.rolling(w, min_periods=3).min().shift(1)
    for lag in (7, 14, 21, 28, 60, 90):
        T[f"lag{lag}"] = lc.shift(lag)
    T["accel"] = (lc.diff().shift(1) - lc.diff().shift(8))
    T["above_1e4_streak"] = ((obs.ffill() >= 1e4).astype(float)
                             .rolling(30, min_periods=1).sum().shift(1))
    T["decline"] = (lc.shift(1) - lc.rolling(14, min_periods=3).max().shift(1))
    T["season_pos"] = pd.Series(idx.month, index=idx).map({10: 0, 11: 1, 12: 2, 1: 3, 2: 4, 3: 5})

    # ---- SPATIAL extras (from the network itself)
    S = {}
    S["n_stations"] = st.shift(1)
    S["samples_per_station"] = (n / st.replace(0, np.nan)).shift(1)
    S["stations_ma7"] = st.rolling(7, min_periods=1).mean().shift(1)
    S["stations_above"] = ((st >= 3).astype(float)).rolling(30, min_periods=1).sum().shift(1)
    S["coverage_anom"] = (st - st.rolling(90, min_periods=10).mean()).shift(1)

    for k, v in T.items():
        df[f"G7 temporal|{k}"] = v
    for k, v in S.items():
        df[f"G8 spatial|{k}"] = v
    df["y"] = lab["bloom"].reindex(idx)
    df["sampled"] = lab["max_count"].reindex(idx).notna().astype(int)
    return df


def fit(tr, te, feats):
    feats = [c for c in feats if tr[c].notna().any()]
    m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=300,
                                       max_leaf_nodes=31, min_samples_leaf=30, random_state=0)
    m.fit(tr[feats].astype("float64"), tr["y"])
    return m.predict_proba(te[feats].astype("float64"))[:, 1], roc_auc_score(te["y"], m.predict_proba(te[feats].astype("float64"))[:, 1])


def boot(y, p_new, p_base, n=3000, seed=0):
    rng = np.random.default_rng(seed); d = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(y[i])):
            continue
        d.append(roc_auc_score(y[i], p_new[i]) - roc_auc_score(y[i], p_base[i]))
    return np.percentile(d, [2.5, 97.5]) if d else (np.nan, np.nan)


def main() -> int:
    df = build()
    use = df[(df["sampled"] == 1) & df["y"].notna()].copy()
    BASE = [c for c in use.columns if c.startswith("b_")]
    G7 = [c for c in use.columns if c.startswith("G7")]
    G8 = [c for c in use.columns if c.startswith("G8")]
    print(f"sampled days {len(use):,} | blooms {int(use['y'].sum())} ({use['y'].mean():.1%})")
    print(f"baseline {len(BASE)} | temporal extras {len(G7)} | spatial extras {len(G8)}\n")

    yrs = sorted(use.index.year.unique()); blocks = np.array_split(yrs, N_BLOCKS)
    def cv(feats):
        po = np.full(len(use), np.nan)
        for blk in blocks:
            m = use.index.year.isin(blk)
            tr, te = use[~m], use[m]
            if te["y"].sum() < 3 or tr["y"].sum() < 10:
                continue
            po[m] = fit(tr, te, feats)[0]
        k = ~np.isnan(po)
        return po[k], use["y"].values[k]
    p_base, y = cv(BASE); a_base = roc_auc_score(y, p_base)
    print("=== VIEW 1: blocked time CV ===")
    print(f"  baseline                       AUC {a_base:.3f}")
    for tag, cols in (("+ temporal extras", G7), ("+ spatial extras", G8),
                      ("+ temporal + spatial", G7 + G8),
                      ("+ temporal (no long lags)", [c for c in G7 if not any(k in c for k in ("lag60", "lag90", "365"))])):
        p, _ = cv(BASE + cols)
        a = roc_auc_score(y, p); lo, hi = boot(y, p, p_base)
        print(f"  {tag:30s} AUC {a:.3f} | dAUC {a-a_base:+.3f} | CI [{lo:+.3f},{hi:+.3f}] "
              f"| excludes zero: {'YES' if lo > 0 else 'no'}")
    tr, te = use[use.index < CUTOFF], use[use.index >= CUTOFF]
    print(f"\n=== VIEW 2: frozen holdout ({len(te)} days, {int(te['y'].sum())} blooms) ===")
    print(f"  baseline                       AUC {fit(tr, te, BASE)[1]:.3f}  (persistence "
          f"{roc_auc_score(te['y'], te['b_log_last'].fillna(0)):.3f})")
    for tag, cols in (("+ temporal extras", G7), ("+ spatial extras", G8), ("+ both", G7 + G8)):
        print(f"  {tag:30s} AUC {fit(tr, te, BASE + cols)[1]:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
