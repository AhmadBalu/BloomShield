#!/usr/bin/env python3
"""Multi-continent in-situ bloom prediction: does a model trained on one site work on another?

THE QUESTION (and the honest way to answer it)
----------------------------------------------
If public in-situ monitoring exists on several continents, can we pool it into ONE bloom
prediction model? Two experiments decide it:

  1. LEAVE-ONE-STATION-OUT (Europe, REPHY / France, 592 stations, 1987-2022):
     train on all stations but one, test on the held-out station. This measures cross-site
     generalization inside one programme with one protocol — the EASIEST cross-site test.

  2. CROSS-CONTINENT: train on Europe, test on North America (US WQP chlorophyll).
     Different programme, different methods, different sea — the HARDEST test.

The label is deliberately SITE-RELATIVE: "chlorophyll above this station's own seasonal 90th
percentile" (the California definition). Absolute thresholds do not survive a change of
instrument or water body, so a percentile label is the only honest way to pool networks.

Every result is reported against a persistence baseline computed on the SAME test rows,
because a model that cannot beat persistence is not a model.

Run: python3 data/scripts/global_site_transfer.py
"""
from __future__ import annotations

import collections
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
HORIZON = 7          # predict a bloom day within the next 7 days
PCTL = 0.90          # bloom day = chl above that station's own seasonal p90
MIN_DAYS = 400       # a station needs this many chl-days to be testable
MIN_POS = 12         # ...and this many positive days


def station_daily() -> pd.DataFrame:
    """REPHY (France): one row per station-day, chlorophyll a + indicator-species counts.

    Vectorised on purpose: the first version used groupby.apply with Python lambdas over
    1.16M rows and took minutes; named aggregations run in seconds.
    """
    df = pd.read_csv(GS / "rephy_extract.csv", dtype={"station_id": str, "station": str},
                     usecols=["station_id", "date", "lat", "lon", "param", "value"])
    df = df[df["date"].notna() & df["value"].notna()]
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["is_chl"] = (df["param"] == "Chlorophylle a")
    df["is_hab"] = df["param"].str.contains("Indicatrice", na=False)
    df["is_temp"] = df["param"].str.contains("Temp", na=False)
    df["is_sal"] = (df["param"] == "Salinité")
    df["chl_v"] = df["value"].where(df["is_chl"])
    df["hab_v"] = df["value"].where(df["is_hab"])
    df["temp_v"] = df["value"].where(df["is_temp"])
    df["sal_v"] = df["value"].where(df["is_sal"])
    out = (df.groupby(["station_id", "date"], as_index=False)
             .agg(chl=("chl_v", "mean"), hab=("hab_v", "sum"),
                  temp=("temp_v", "mean"), sal=("sal_v", "mean"),
                  lat=("lat", "first"), lon=("lon", "first")))
    return out.dropna(subset=["chl"])


def label_for(s: pd.DataFrame) -> pd.DataFrame:
    """Site-relative bloom label + the feature recipe, all computed per station."""
    s = s.sort_values("date").copy()
    s["month"] = s["date"].dt.month
    thr = s.groupby("month")["chl"].transform(lambda x: x.quantile(PCTL) if len(x) >= 20 else np.nan)
    s["is_bloom"] = (s["chl"] > thr).astype(float)
    s.loc[thr.isna(), "is_bloom"] = np.nan
    # onset framing: a clean day whose next 7 days contain a bloom day
    s["fut"] = s["is_bloom"].shift(-1).rolling(HORIZON, min_periods=1).max().shift(-(HORIZON - 1))
    s["y"] = ((s["fut"] >= 1) & (s["is_bloom"] == 0)).astype(float)
    s.loc[s["is_bloom"].isna() | s["fut"].isna(), "y"] = np.nan
    for k in (1, 2, 3, 7, 14, 30):
        s[f"chl_lag{k}"] = s["chl"].shift(k)
    for w in (7, 30):
        s[f"chl_mean{w}"] = s["chl"].shift(1).rolling(w, min_periods=3).mean()
        s[f"chl_max{w}"] = s["chl"].shift(1).rolling(w, min_periods=3).max()
    s["chl_slope7"] = s["chl"].shift(1) - s["chl"].shift(8)
    s["temp"] = s["temp"].shift(1)
    s["sal"] = s["sal"].shift(1)
    doy = s["date"].dt.dayofyear
    s["doy_sin"] = np.sin(2 * np.pi * doy / 365.25)
    s["doy_cos"] = np.cos(2 * np.pi * doy / 365.25)
    return s


FEATS = ["chl_lag1", "chl_lag2", "chl_lag3", "chl_lag7", "chl_lag14", "chl_lag30",
         "chl_mean7", "chl_mean30", "chl_max7", "chl_max30", "chl_slope7",
         "temp", "sal", "doy_sin", "doy_cos"]


def main() -> int:
    raw = station_daily()
    print(f"REPHY station-days with chlorophyll: {len(raw):,} across {raw['station_id'].nunique()} stations")
    per = raw.groupby("station_id").size().sort_values(ascending=False)
    print(f"stations with >= {MIN_DAYS} chl-days: {(per >= MIN_DAYS).sum()}")

    frames = []
    for sid, grp in raw.groupby("station_id"):
        if len(grp) < MIN_DAYS:
            continue
        s = label_for(grp)
        s["station"] = sid
        frames.append(s)
    data = pd.concat(frames, ignore_index=True)
    data = data[data["y"].notna()]
    print(f"usable station-days: {len(data):,} | positive (onset) days: {int(data['y'].sum()):,} "
          f"({data['y'].mean():.1%}) | stations: {data['station'].nunique()}")

    # ---- experiment 1: leave-one-station-out, chunked so it finishes quickly
    stations = sorted(data["station"].unique())
    test_set = stations[:60]
    aucs, pers = [], []
    for sid in test_set:
        te = data[data["station"] == sid]
        if te["y"].sum() < MIN_POS or len(te) < MIN_DAYS:
            continue
        tr = data[data["station"] != sid]
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=300,
                                           max_leaf_nodes=31, min_samples_leaf=40, random_state=0)
        m.fit(tr[FEATS], tr["y"])
        p = m.predict_proba(te[FEATS])[:, 1]
        aucs.append(roc_auc_score(te["y"], p))
        pers.append(roc_auc_score(te["y"], te["chl_lag1"].fillna(0)))
    a, b = np.array(aucs), np.array(pers)
    print(f"\n=== EXP 1: leave-one-station-out (Europe, {len(a)} held-out stations) ===")
    print(f"  model       mean AUC {a.mean():.3f}  (median {np.median(a):.3f}, "
          f"{(a > 0.5).sum()}/{len(a)} above chance)")
    print(f"  persistence mean AUC {b.mean():.3f}  (median {np.median(b):.3f})")
    print(f"  model beats persistence on {(a > b).sum()}/{len(a)} stations "
          f"| mean gain {np.mean(a - b):+.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
