#!/usr/bin/env python3
"""The decisive wind test: proper upwelling features at DAILY resolution (California).

Why this file: the Tampa Bay label is built from *weekly* grab samples, so a synoptic wind->onset
relationship cannot be resolved there even if it exists — a real measurement limitation, not a
verdict on wind. California is the one site with a **daily** chlorophyll series (13 years), and we
already hold daily alongshore/onshore wind components. So this is the strongest test of the
hypothesis "wind drives blooms".

Wind features built the physically-correct way (see the NOAA NCCOS/Bakun formulation):
  * wind STRESS  tau = rho_air * Cd * |U| * U   (not wind speed)
  * the alongshore component of that stress, in the equatorward convention
  * Bakun cross-shore Ekman transport  M = tau_along / (rho_w * f)
  * CUMULATIVE upwelling over 3/7/14/30 days — blooms integrate forcing over days
  * anomalies of the cumulative index

Protocol: identical to train_champion.py (same sites, same label construction, frozen cutoff
2024-08-11, same model parameters). Arm A reproduces the shipped model as a parity check.

Run: python3 data/scripts/california_wind_upwelling_test.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from california_feature_test import (CHAMPION, CUTOFF, DATA, WATCH, build, labels,  # noqa: E402
                                     load_sites, pooled_p90)

RHO_AIR, CD, RHO_W = 1.22, 1.3e-3, 1025.0
F_COR = 2 * 7.2921e-5 * np.sin(np.radians(33.6))     # Newport Beach


def wind_upwelling() -> pd.DataFrame:
    w = pd.read_csv(HERE.parent.parent / "machine learning" / "data_sources" /
                    "ca_wind_components.csv")
    w["date"] = pd.to_datetime(w["time"], utc=True).dt.tz_localize(None).dt.normalize()
    w = w.set_index("date").sort_index()
    spd = w["wind_mean"].astype("float64")
    # components are already alongshore/onshore projections of the wind vector
    along, onshore = w["along"].astype("float64"), w["onshore"].astype("float64")
    tau = RHO_AIR * CD * spd
    out = pd.DataFrame(index=w.index)
    out["w_tau_mag"] = tau * spd
    out["w_tau_along"] = tau * along
    out["w_tau_along_eq"] = -tau * along          # equatorward = upwelling-favourable
    out["w_tau_onshore"] = tau * onshore
    out["w_ekman_offshore"] = out["w_tau_along_eq"] / (RHO_W * F_COR)
    for d in (3, 7, 14, 30):
        out[f"w_ekman_cum{d}"] = out["w_ekman_offshore"].rolling(d, min_periods=1).sum()
    out["w_ekman_cum14_anom"] = (out["w_ekman_cum14"]
                                 - out["w_ekman_cum14"].rolling(90, min_periods=20).mean())
    out["w_ekman_cum7_anom"] = (out["w_ekman_cum7"]
                                - out["w_ekman_cum7"].rolling(90, min_periods=20).mean())
    out["w_tau_along_eq_smooth"] = out["w_tau_along_eq"].rolling(3, min_periods=1).mean()
    return out


WIND = ["w_tau_mag", "w_tau_along", "w_tau_along_eq", "w_tau_onshore", "w_ekman_offshore",
        "w_ekman_cum3", "w_ekman_cum7", "w_ekman_cum14", "w_ekman_cum30",
        "w_ekman_cum14_anom", "w_ekman_cum7_anom", "w_tau_along_eq_smooth"]


def run(X: pd.DataFrame, y: pd.Series, feats: list[str], tag: str):
    Xtr, ytr = X[X.index <= CUTOFF][feats], y[X.index <= CUTOFF]
    Xte, yte = X[X.index > CUTOFF][feats], y[X.index > CUTOFF]
    m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=400,
                                       max_leaf_nodes=31, min_samples_leaf=40,
                                       random_state=0).fit(Xtr, ytr)
    p = m.predict_proba(Xte)[:, 1]
    auc = roc_auc_score(yte, p)
    print(f"  {tag:38s} n_te {len(Xte):4d} pos {int(yte.sum()):3d} | AUC {auc:.4f}")
    return auc, p, yte


def main() -> int:
    sites = load_sites()
    mp90 = pooled_p90(sites)
    d = sites["newport"]
    y, _ = labels(d, mp90)

    Xc = build(d, mp90, extra=False)
    wf = wind_upwelling().reindex(d.index)
    Xw = Xc.join(wf)                       # stress/upwelling features, lagged 1 day below
    for c in WIND:
        Xw[c] = Xw[c].shift(1)

    ok = Xw[CHAMPION + WIND].notna().all(axis=1)
    print(f"Newport daily rows with all features: {int(ok.sum())} "
          f"({Xw.index[ok].min().date()} -> {Xw.index[ok].max().date()})")
    print("\n=== champion protocol, frozen cutoff 2024-08-11 ===")
    aA, pA, yA = run(Xw[ok], y[ok], CHAMPION, "A champion as shipped")
    aW, pW, _ = run(Xw[ok], y[ok], CHAMPION + WIND, "W + wind stress / upwelling")

    rng = np.random.default_rng(0); dl = []
    yv = yA.values if hasattr(yA, "values") else np.asarray(yA)
    for _ in range(4000):
        i = rng.integers(0, len(yv), len(yv))
        if yv[i].sum() in (0, len(i)):
            continue
        dl.append(roc_auc_score(yv[i], pW[i]) - roc_auc_score(yv[i], pA[i]))
    lo, hi = np.percentile(dl, [2.5, 97.5])
    print(f"\n  WIND EFFECT: dAUC {aW - aA:+.4f} | 95% CI [{lo:+.4f}, {hi:+.4f}] "
          f"| {'excludes zero' if lo > 0 or hi < 0 else 'INCLUDES zero'}")
    print(f"  parity check (A must be 0.899): {aA:.4f} "
          f"{'OK' if abs(aA - 0.899) < 0.002 else 'MISMATCH'}")
    # how strong is the raw signal at all? rank correlation of cumulative upwelling vs onset
    cu = wf["w_ekman_cum14"].reindex(d.index).shift(1)
    for lag in (0, 7, 14, 21, 30):
        r = pd.Series(y.values, index=d.index).corr(cu.shift(lag), method="spearman")
        print(f"  spearman(onset, ekman_cum14 lag {lag:2d}d) = {r:+.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
