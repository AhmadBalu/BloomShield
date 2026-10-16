#!/usr/bin/env python3
"""Global in-situ bloom prediction — run at the cadence the data actually supports.

WHAT WE LEARNED THE HARD WAY (this is the point of the file)
-----------------------------------------------------------
Pooling public in-situ monitoring into one global model is possible ONLY at the cadence the
sources actually have. Measured cadence:

  SCCOOS pier (California)      daily          -> our case study #1
  FWC / FWRI (Florida)          ~daily in season (grab samples) -> case study #2
  REPHY (France)                MONTHLY, ~10 samples/station/year, 1987-2022, 232 stations
  WQP (US national)             irregular grab samples, millions of records

So a *daily* global model is not buildable from public data; a *monthly* global model is. This
script runs the monthly version on Europe's longest species-level programme, with the wind
question answered explicitly.

Experiments
  1. LEAVE-ONE-STATION-OUT (REPHY): train on every station but one, test on the held-out
     station. Measures whether a model learned on other sites generalizes to a new one.
  2. WIND: same protocol with monthly ERA5 wind (open-meteo archive, keyless) added, to answer
     "do we add wind?" with a number instead of an opinion.
  3. NULL: persistence, on the same test rows.

Label (site-relative, so it survives a change of instrument or programme):
  a bloom month = the station-month whose harmful-indicator cell count is above that station's
  own 90th percentile.

Run: python3 data/scripts/global_monthly_transfer.py
"""
from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
WIND_CACHE = GS / "wind_monthly.json"
MIN_MONTHS = 60          # a station needs 5+ years of monthly data to be testable
MIN_POS = 8


def station_month() -> pd.DataFrame:
    df = pd.read_csv(GS / "rephy_extract.csv", dtype={"station_id": str},
                     usecols=["station_id", "date", "lat", "lon", "param", "value"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    # Guard: the extract must be ISO (YYYY-MM-DD). REPHY's native format is DD/MM/YYYY, and
    # parsing that as MM/DD once dropped 59% of the rows by turning days >12 into NaT.
    assert df["date"].astype(str).str.match(r"^\d{4}-\d{2}-\d{2}").mean() > 0.99, (
        "rephy_extract.csv is not ISO-dated — rebuild it with build_rephy_extract.py")
    df = df.dropna(subset=["date", "value"])
    df["ym"] = df["date"].dt.to_period("M").dt.to_timestamp()
    df["is_chl"] = df["param"] == "Chlorophylle a"
    df["is_hab"] = df["param"].str.contains("Indicatrice", na=False)
    df["is_tot"] = df["param"].str.contains("Flore Totale", na=False)
    df["is_temp"] = df["param"].str.contains("Temp", na=False)
    df["is_sal"] = df["param"] == "Salinité"
    g = df.groupby(["station_id", "ym"], as_index=False).agg(
        chl=("value", lambda s: np.nan),  # placeholder, replaced below
    )
    agg = df.assign(
        chl_v=df["value"].where(df["is_chl"]),
        hab_v=df["value"].where(df["is_hab"]),
        tot_v=df["value"].where(df["is_tot"]),
        temp_v=df["value"].where(df["is_temp"]),
        sal_v=df["value"].where(df["is_sal"]),
    ).groupby(["station_id", "ym"], as_index=False).agg(
        chl=("chl_v", "mean"), hab=("hab_v", "max"), tot=("tot_v", "sum"),
        temp=("temp_v", "mean"), sal=("sal_v", "mean"),
        lat=("lat", "first"), lon=("lon", "first"), n=("value", "size"))
    return agg


WIND_BY_STATION = GS / "wind_by_station.json"


def wind_for_station(sid: str) -> dict:
    """Monthly wind means for one station, from the prefetch cache (see prefetch_wind.py).

    Deliberately cache-only: open-meteo rate-limits bursts (HTTP 429) and a mid-experiment
    fetch both stalls the run and silently degrades coverage.
    """
    if not WIND_BY_STATION.exists():
        return {}
    cache = json.loads(WIND_BY_STATION.read_text())
    return cache.get(sid, {})


def features(s: pd.DataFrame) -> pd.DataFrame:
    s = s.sort_values("ym").copy()
    s["month"] = s["ym"].dt.month
    thr = s["hab"].quantile(0.90)
    s["bloom"] = (s["hab"] > thr).astype(float) if s["hab"].notna().sum() > 20 else np.nan
    for k in (1, 2, 3, 6, 12):
        s[f"hab_lag{k}"] = s["hab"].shift(k)
        s[f"chl_lag{k}"] = s["chl"].shift(k)
    s["hab_mean3"] = s["hab"].shift(1).rolling(3, min_periods=1).mean()
    s["hab_mean12"] = s["hab"].shift(1).rolling(12, min_periods=4).mean()
    s["hab_slope3"] = s["hab"].shift(1) - s["hab"].shift(4)
    s["chl_mean3"] = s["chl"].shift(1).rolling(3, min_periods=1).mean()
    s["temp"] = s["temp"].shift(1)
    s["sal"] = s["sal"].shift(1)
    s["doy_sin"] = np.sin(2 * np.pi * s["month"] / 12)
    s["doy_cos"] = np.cos(2 * np.pi * s["month"] / 12)
    return s


BASE_FEATS = ["hab_lag1", "hab_lag2", "hab_lag3", "hab_lag6", "hab_lag12",
              "hab_mean3", "hab_mean12", "hab_slope3", "chl_lag1", "chl_mean3",
              "temp", "sal", "doy_sin", "doy_cos"]
WIND_FEATS = ["w_max", "w_mean", "w_max_lag1", "w_mean_lag1"]


def main() -> int:
    sm = station_month()
    print(f"REPHY station-months: {len(sm):,} across {sm['station_id'].nunique()} stations")

    frames, wind_calls = [], 0
    for sid, g in sm.groupby("station_id"):
        if len(g) < MIN_MONTHS:
            continue
        f = features(g)
        # wind for this station's span (cached; capped so the run stays bounded)
        w = wind_for_station(sid)
        if w:
            wind_calls += 1
            if True:
                ws = pd.DataFrame([{"ym": pd.Timestamp(k), **{"w_max": v[0], "w_mean": v[1]}}
                                   for k, v in w.items()])
                f = f.merge(ws, on="ym", how="left")
                f["w_max_lag1"] = f["w_max"].shift(1)
                f["w_mean_lag1"] = f["w_mean"].shift(1)
        f["station"] = sid
        frames.append(f)
    data = pd.concat(frames, ignore_index=True)
    data = data[data["bloom"].notna()]
    has_wind = data["w_max"].notna().mean() if "w_max" in data.columns else 0.0
    print(f"usable station-months: {len(data):,} | stations: {data['station'].nunique()} "
          f"| bloom months: {int(data['bloom'].sum())} ({data['bloom'].mean():.1%}) "
          f"| wind coverage: {has_wind:.0%}")

    stations = sorted(data["station"].unique())
    arms = [("WITHOUT wind", BASE_FEATS)]
    if wind_calls:
        arms.append(("WITH wind", BASE_FEATS + WIND_FEATS))
    else:
        print("\n[wind arm skipped: no cached wind — open-meteo rate-limited this host]")
    for label, feats in arms:
        a, b, n = [], [], 0
        for sid in stations:
            te = data[(data["station"] == sid)]
            if te["bloom"].sum() < MIN_POS or len(te) < MIN_MONTHS:
                continue
            if "w_max" in feats and (te["w_max"].isna().mean() > 0.5 or tr["w_max"].isna().mean() > 0.5):
                continue
            tr = data[data["station"] != sid]
            X, Y = tr[feats].astype("float64"), tr["bloom"]
            keep = [c for c in feats if X[c].notna().any()]
            X, te_X = X[keep], te[keep].astype("float64")
            m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                               max_iter=300, max_leaf_nodes=31,
                                               min_samples_leaf=20, random_state=0).fit(X, Y)
            p = m.predict_proba(te_X)[:, 1]
            a.append(roc_auc_score(te["bloom"], p))
            b.append(roc_auc_score(te["bloom"], te["hab_lag1"].fillna(0)))
            n += 1
        a, b = np.array(a), np.array(b)
        print(f"\n=== leave-one-station-out, {label} ({n} held-out stations) ===")
        print(f"  model       mean AUC {a.mean():.3f} (median {np.median(a):.3f})")
        print(f"  persistence mean AUC {b.mean():.3f}")
        print(f"  model beats persistence on {(a > b).sum()}/{n} stations | mean gain {np.mean(a - b):+.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
