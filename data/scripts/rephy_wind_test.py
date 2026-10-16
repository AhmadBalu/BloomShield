#!/usr/bin/env python3
"""Does wind add skill? — tested on Europe's REPHY stations with CMEMS wind.

The user's question was explicit: pool in-situ data across continents "then use wind with them".
This script answers the wind half with a number, using the same leave-one-station-out protocol as
global_monthly_transfer.py so the comparison is apples-to-apples:

    same stations, same label, same folds, same null — with and without wind features.

Wind source: CMEMS `cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H` (10 m hourly, blended L4),
fetched by data/scripts/fetch_rephy_wind_cmems.sh, reduced here to monthly means/maxes and
direction components. Chosen over open-meteo because that API rate-limits bursts hard and
silently degraded coverage to 2%.

Run: python3 data/scripts/rephy_wind_test.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
MIN_MONTHS = 60
MIN_POS = 8

BASE = ["hab_lag1", "hab_lag2", "hab_lag3", "hab_lag6", "hab_lag12",
        "hab_mean3", "hab_mean12", "hab_slope3", "chl_lag1", "chl_mean3",
        "temp", "sal", "doy_sin", "doy_cos"]
WIND = ["w_speed", "w_speed_max", "w_u", "w_v", "w_speed_lag1", "w_upwelling_proxy"]


def wind_monthly(nc: Path) -> pd.DataFrame:
    """Hourly 10 m wind -> per-gridcell monthly statistics."""
    ds = xr.open_dataset(nc)
    u, v = ds["eastward_wind"], ds["northward_wind"]
    speed = np.sqrt(u ** 2 + v ** 2)
    # one row per hour, reduced over the (latitude, longitude) box — the box is small
    # (12 x 28 cells here), so a plain spatial mean/max is the right summary.
    df = pd.DataFrame({
        "t": pd.to_datetime(ds["time"].values).tz_localize(None),
        "u": u.values.reshape(len(ds["time"]), -1).mean(axis=1),
        "v": v.values.reshape(len(ds["time"]), -1).mean(axis=1),
        "speed": speed.values.reshape(len(ds["time"]), -1).mean(axis=1),
        "speed_max": speed.values.reshape(len(ds["time"]), -1).max(axis=1),
    })
    df["ym"] = df["t"].dt.to_period("M").dt.to_timestamp()
    g = df.groupby("ym").agg(w_speed=("speed", "mean"), w_speed_max=("speed_max", "mean"),
                             w_u=("u", "mean"), w_v=("v", "mean")).reset_index()
    # along-shore proxy: the meridional component (upwelling-favourable along these coasts)
    g["w_upwelling_proxy"] = -g["w_v"]
    return g


def station_month() -> pd.DataFrame:
    df = pd.read_csv(GS / "rephy_extract.csv", dtype={"station_id": str},
                     usecols=["station_id", "date", "lat", "lon", "param", "value"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date", "value"])
    df["ym"] = df["date"].dt.to_period("M").dt.to_timestamp()
    df = df.assign(
        chl_v=df["value"].where(df["param"] == "Chlorophylle a"),
        hab_v=df["value"].where(df["param"].str.contains("Indicatrice", na=False)),
        temp_v=df["value"].where(df["param"].str.contains("Temp", na=False)),
        sal_v=df["value"].where(df["param"] == "Salinité"))
    return df.groupby(["station_id", "ym"], as_index=False).agg(
        chl=("chl_v", "mean"), hab=("hab_v", "max"), temp=("temp_v", "mean"),
        sal=("sal_v", "mean"), lat=("lat", "first"), lon=("lon", "first"))


def features(s: pd.DataFrame) -> pd.DataFrame:
    s = s.sort_values("ym").copy()
    s["month"] = s["ym"].dt.month
    thr = s["hab"].quantile(0.90)
    s["bloom"] = ((s["hab"] > thr).astype(float) if s["hab"].notna().sum() > 20 else np.nan)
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
    if "w_speed" in s.columns:
        s["w_speed_lag1"] = s["w_speed"].shift(1)
    return s


def run(data: pd.DataFrame, feats: list[str], tag: str) -> tuple[float, float, int]:
    a, b, n = [], [], 0
    for sid in sorted(data["station"].unique()):
        te = data[data["station"] == sid]
        tr = data[data["station"] != sid]
        if te["bloom"].sum() < MIN_POS or len(te) < MIN_MONTHS:
            continue
        if "w_speed" in feats and te["w_speed"].isna().mean() > 0.2:
            continue
        keep = [c for c in feats if tr[c].notna().any()]
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=300,
                                           max_leaf_nodes=31, min_samples_leaf=20,
                                           random_state=0).fit(tr[keep], tr["bloom"])
        p = m.predict_proba(te[keep])[:, 1]
        a.append(roc_auc_score(te["bloom"], p))
        b.append(roc_auc_score(te["bloom"], te["hab_lag1"].fillna(0)))
        n += 1
    a, b = np.array(a), np.array(b)
    if not n:
        print(f"  {tag}: no testable stations")
        return np.nan, np.nan, 0
    print(f"  {tag}: model AUC {a.mean():.3f} (median {np.median(a):.3f}) | "
          f"persistence {b.mean():.3f} | beats null {int((a > b).sum())}/{n} | gain {np.mean(a - b):+.3f}")
    return a, b, n


BOXES = {  # name -> (lon_min, lon_max, lat_min, lat_max), matching fetch_rephy_wind_cmems.sh
    "med": (2.5, 6.0, 42.5, 44.0),
    "atl": (-5.5, -2.0, 47.0, 49.0),
}


def box_of(lat: float, lon: float) -> str | None:
    for nm, (x0, x1, y0, y1) in BOXES.items():
        if x0 <= lon <= x1 and y0 <= lat <= y1:
            return nm
    return None


def main() -> int:
    winds = {}
    for nm in BOXES:
        nc = GS / f"rephy_wind_{nm}.nc"
        if not nc.exists():
            print(f"missing {nc} — run data/scripts/fetch_rephy_wind_cmems.sh first")
            return 1
        winds[nm] = wind_monthly(nc)
        w = winds[nm]
        print(f"wind {nm}: {len(w)} months {w['ym'].min().date()} -> {w['ym'].max().date()}"
              f" | mean speed {w['w_speed'].mean():.2f} m/s")

    sm = station_month()
    rows = []
    for sid, g in sm.groupby("station_id"):
        if len(g) < MIN_MONTHS:
            continue
        f = features(g)
        # station-specific wind: a station only gets the box it actually sits in
        bx = box_of(float(g["lat"].iloc[0]) if g["lat"].notna().any() else np.nan,
                    float(g["lon"].iloc[0]) if g["lon"].notna().any() else np.nan)
        if bx:
            f = f.merge(winds[bx], on="ym", how="left")
        else:
            f["w_speed"] = np.nan
        if "w_speed" in f.columns:      # lag after the merge: wind must be known in advance
            f["w_speed_lag1"] = f["w_speed"].shift(1)
        f["station"] = sid
        rows.append(f)
    data = pd.concat(rows, ignore_index=True)
    data = data[data["bloom"].notna()]
    # restrict BOTH arms to the wind period so the comparison differs only in features
    period = data[data["ym"] >= pd.Timestamp("2015-01-01")].copy()
    print(f"\nfull period : {len(data):,} station-months, {data['station'].nunique()} stations"
          f" | wind coverage {data['w_speed'].notna().mean():.0%}")
    print(f"wind period : {len(period):,} station-months (2015-2022), "
          f"{period['station'].nunique()} stations | wind coverage {period['w_speed'].notna().mean():.0%}")
    # PAIRED comparison: both arms on the SAME stations (those with real wind coverage),
    # otherwise the two numbers are not comparable — different folds, different n.
    cov_by_station = period.groupby("station")["w_speed"].apply(lambda x: x.notna().mean())
    windy = cov_by_station[cov_by_station >= 0.8].index
    paired = period[period["station"].isin(windy)]
    print(f"\npaired subset: {len(paired):,} station-months, {len(windy)} stations with >=80% wind")
    print("\n=== leave-one-station-out, SAME stations: does wind help? ===")
    a0, b0, n0 = run(paired, BASE, "WITHOUT wind")
    a1, b1, n1 = run(paired, BASE + WIND, "WITH wind   ")
    if n0 and n1 and n0 == n1:
        d = np.array(a1) - np.array(a0)
        rng = np.random.default_rng(0)
        boot = np.array([rng.choice(d, len(d), replace=True).mean() for _ in range(4000)])
        lo, hi = np.percentile(boot, [2.5, 97.5])
        print(f"\n  paired delta: AUC {d.mean():+.3f} from wind, on {n1} stations"
              f" | 95% CI [{lo:+.3f}, {hi:+.3f}]")
        print(f"  -> {'CI excludes zero' if lo > 0 or hi < 0 else 'CI INCLUDES zero: not distinguishable from noise'}")
        print(f"  stations where wind helped: {int((d > 0).sum())}/{len(d)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
