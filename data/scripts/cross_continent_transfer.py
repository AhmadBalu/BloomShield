#!/usr/bin/env python3
"""Cross-CONTINENT transfer: train on Europe (REPHY), test on North America (US WQP).

The user's idea in full: "some in Europe, some in America, some in South America, some in
Africa, then use wind with them". This script tests the Europe->America half, which is the
half the public data actually supports.

Design (deliberately conservative):
  * one shared variable on both sides: chlorophyll a;
  * one shared, site-relative label: a station-month above that station's own 90th percentile;
  * features rebuilt identically on both sides (lags, rolling means, seasonality) — no site id,
    no coordinates, so the model cannot learn "which station am I";
  * the null is persistence (last month's chlorophyll) on the same test rows.

Output: prints the cross-continent AUC and the null, plus coverage caveats.
Run:    python3 data/scripts/cross_continent_transfer.py
"""
from __future__ import annotations

import csv
import io
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
FEATS = ["chl_lag1", "chl_lag2", "chl_lag3", "chl_lag6", "chl_mean3", "chl_mean6",
         "chl_slope", "doy_sin", "doy_cos"]


def wqp_monthly(statecode: str, y0: int, y1: int, min_samples: int = 40) -> pd.DataFrame:
    """US Water Quality Portal: chlorophyll a by station-month, stations with enough history."""
    params = {"characteristicName": "Chlorophyll a", "statecode": statecode, "mimeType": "csv",
              "zip": "no", "startDateLo": f"01-01-{y0}", "startDateHi": f"12-31-{y1}"}
    url = "https://www.waterqualitydata.us/data/Result/search?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research)"})
    txt = urllib.request.urlopen(req, timeout=900).read().decode("utf-8", "replace")
    # NOTE: the WQP *Result* export has no coordinates (they live in the Station file),
    # so request only what exists here.
    df = pd.read_csv(io.StringIO(txt), low_memory=False,
                     usecols=["MonitoringLocationIdentifier", "ActivityStartDate",
                              "ResultMeasureValue"])
    df = df.rename(columns={"MonitoringLocationIdentifier": "sid", "ActivityStartDate": "date",
                            "ResultMeasureValue": "chl"})
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["chl"] = pd.to_numeric(df["chl"], errors="coerce")
    df = df.dropna(subset=["date", "chl"])
    keep = df.groupby("sid").size()
    df = df[df["sid"].isin(keep[keep >= min_samples].index)]
    df["ym"] = df["date"].dt.to_period("M").dt.to_timestamp()
    g = df.groupby(["sid", "ym"], as_index=False).agg(chl=("chl", "mean"))
    return g


def add_features(s: pd.DataFrame) -> pd.DataFrame:
    s = s.sort_values("ym").copy()
    s["month"] = s["ym"].dt.month
    thr = s["chl"].quantile(0.90)
    s["bloom"] = (s["chl"] > thr).astype(float)
    for k in (1, 2, 3, 6):
        s[f"chl_lag{k}"] = s["chl"].shift(k)
    for w in (3, 6):
        s[f"chl_mean{w}"] = s["chl"].shift(1).rolling(w, min_periods=2).mean()
    s["chl_slope"] = s["chl"].shift(1) - s["chl"].shift(3)
    s["doy_sin"] = np.sin(2 * np.pi * s["month"] / 12)
    s["doy_cos"] = np.cos(2 * np.pi * s["month"] / 12)
    return s


def rephy_chl_months() -> pd.DataFrame:
    df = pd.read_csv(GS / "rephy_extract.csv", dtype={"station_id": str},
                     usecols=["station_id", "date", "param", "value"])
    df = df[df["param"] == "Chlorophylle a"]
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    # Guard: the extract must be ISO (YYYY-MM-DD). REPHY's native format is DD/MM/YYYY, and
    # parsing that as MM/DD once dropped 59% of the rows by turning days >12 into NaT.
    assert df["date"].astype(str).str.match(r"^\d{4}-\d{2}-\d{2}").mean() > 0.99, (
        "rephy_extract.csv is not ISO-dated — rebuild it with build_rephy_extract.py")
    df = df.dropna(subset=["date", "value"])
    df["ym"] = df["date"].dt.to_period("M").dt.to_timestamp()
    g = df.groupby(["station_id", "ym"], as_index=False).agg(chl=("value", "mean"))
    return g.rename(columns={"station_id": "sid"})


def main() -> int:
    print("building Europe (REPHY chlorophyll) station-months ...")
    eu = rephy_chl_months()
    eu_frames = [add_features(g).assign(sid=sid, region="EU")
                 for sid, g in eu.groupby("sid") if len(g) >= 60]
    eu_all = pd.concat(eu_frames, ignore_index=True)
    eu_all = eu_all.dropna(subset=["bloom"])
    print(f"  Europe: {len(eu_all):,} station-months, {eu_all['sid'].nunique()} stations, "
          f"{eu_all['bloom'].mean():.1%} bloom months")

    print("pulling North America (US WQP chlorophyll) ...")
    us_all = []
    for st, nm in (("US:12", "Florida"), ("US:06", "California")):
        try:
            g = wqp_monthly(st, 2015, 2022)
            f = pd.concat([add_features(x).assign(sid=sid, region="US")
                           for sid, x in g.groupby("sid") if len(x) >= 60], ignore_index=True)
            f = f.dropna(subset=["bloom"])
            print(f"  {nm}: {len(f):,} station-months from {f['sid'].nunique()} stations, "
                  f"{f['bloom'].mean():.1%} bloom months")
            us_all.append(f)
        except Exception as e:
            print(f"  {nm}: FAILED {str(e)[:80]}")
    if not us_all:
        print("no US data — aborting cross-continent test")
        return 1
    us = pd.concat(us_all, ignore_index=True)

    if not len(us) or not len(eu_all):
        print("insufficient data for the cross-continent test")
        return 1

    both = pd.concat([eu_all, us], ignore_index=True)
    Xtr = eu_all.dropna(subset=FEATS)
    Xte = us.dropna(subset=FEATS)
    print(f"\ntrain (Europe): {len(Xtr):,} rows | test (North America): {len(Xte):,} rows")
    m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=300,
                                       max_leaf_nodes=31, min_samples_leaf=20,
                                       random_state=0).fit(Xtr[FEATS], Xtr["bloom"])
    p = m.predict_proba(Xte[FEATS])[:, 1]
    auc = roc_auc_score(Xte["bloom"], p)
    pers = roc_auc_score(Xte["bloom"], Xte["chl_lag1"].fillna(Xte["chl"].median()))
    print(f"\n=== TRAIN EUROPE -> TEST NORTH AMERICA (chlorophyll, site-relative label) ===")
    print(f"  model       AUC {auc:.3f}")
    print(f"  persistence AUC {pers:.3f}   (null)")
    print(f"  verdict: {'model beats persistence' if auc > pers else 'MODEL LOSES TO PERSISTENCE'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
