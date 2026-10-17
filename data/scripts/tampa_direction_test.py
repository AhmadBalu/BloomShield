#!/usr/bin/env python3
"""Is a bloom's DIRECTION predictable? — testing the transport mechanism at Tampa Bay.

The user's idea, third part: detect a bloom (satellite) then predict which way it will go. That is
a TRANSPORT question, not a machine-learning one: a bloom moves with the surface flow, and on the
West Florida Shelf the onshore transport of Karenia brevis is classically WIND-driven
(upwelling/downwelling-favourable winds), not by a strong mean current.

So this script tests the mechanism directly, with CMEMS physics and the FWC bloom record:
  * weekly mean surface current (uo, vo) and 10 m wind (u10, v10) over Tampa Bay, 2015-2022;
  * project both onto the onshore axis (the bay mouth faces WSW: unit vector from the mouth
    inland), giving an "onshore transport" component;
  * compare bloom-onset weeks against all other weeks.

If bloom onsets coincide with onshore-favourable transport, a direction product has a physical
basis. If not, the direction idea dies here rather than in a deck.

Fetches via copernicusmarine (credentials in data/scripts/cmems_env.sh), caches to
data/raw/global_sites/tampa_{cur,wind}.nc.
Run: python3 data/scripts/tampa_direction_test.py
"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr

HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
REPO = HERE.parent.parent
BOX = (-82.90, -82.45, 27.45, 28.00)     # Tampa Bay + immediate Gulf
MOUTH = (27.588, -82.762)                # Egmont Key — the Gulf entrance
INLAND = (27.760, -82.631)               # FWRI / Bayboro Harbor — up the bay


def ensure(nc: Path, dataset: str, var: list[str], start: str, end: str,
           depth: tuple[float, float] | None = None) -> None:
    if nc.exists():
        print(f"cached: {nc.name}")
        return
    cmd = ["copernicusmarine", "subset", "-i", dataset,
           "-x", str(BOX[0]), "-X", str(BOX[1]), "-y", str(BOX[2]), "-Y", str(BOX[3]),
           "-t", start, "-T", end, "-o", str(GS), "-f", nc.name]
    for v in var:
        cmd += ["-v", v]
    if depth:                      # this product needs an explicit depth level
        cmd += ["-z", str(depth[0]), "-Z", str(depth[1])]
    print("fetching", nc.name, "...", flush=True)
    r = subprocess.run(["bash", "-lc", "source " + str(HERE / "cmems_env.sh") + " && " + " ".join(cmd)],
                       capture_output=True, text=True, timeout=1800)
    # Do NOT swallow this: the first version captured the output and ignored the return code, so a
    # failed fetch surfaced as "currents unavailable — aborting" with no reason. Print the tail.
    if r.returncode != 0 or not nc.exists():
        print(f"  FETCH FAILED ({nc.name}, rc={r.returncode}):")
        print("  " + "\n  ".join((r.stdout + r.stderr).strip().splitlines()[-6:]), flush=True)
        raise SystemExit(1)


def onshore_unit() -> tuple[float, float]:
    """Unit vector pointing from the Gulf mouth toward the inland station (onshore)."""
    dlat = INLAND[0] - MOUTH[0]
    dlon = (INLAND[1] - MOUTH[1]) * math.cos(math.radians(MOUTH[0]))
    n = math.hypot(dlat, dlon)
    return dlat / n, dlon / n


def weekly_mean(nc: Path, uvar: str, vvar: str, freq: str) -> pd.DataFrame:
    ds = xr.open_dataset(nc)
    u, v = ds[uvar], ds[vvar]
    t = pd.to_datetime(ds["time"].values).tz_localize(None)
    # nanmean, not mean: this product masks land with NaN, and a plain mean turns every
    # week into NaN (which silently produced an all-NaN transport column the first time).
    with np.errstate(all="ignore"):
        df = pd.DataFrame({"t": t,
                           "u": np.nanmean(u.values.reshape(len(t), -1), axis=1),
                           "v": np.nanmean(v.values.reshape(len(t), -1), axis=1)})
    df["wk"] = df["t"].dt.to_period("W").dt.to_timestamp()
    return df.groupby("wk").agg(u=("u", "mean"), v=("v", "mean")).reset_index()


def main() -> int:
    start, end = "2015-01-01", "2022-12-31"
    cur = GS / "tampa_cur.nc"
    wind = GS / "tampa_wind.nc"
    ensure(cur, "cmems_mod_glo_phy_my_0.083deg_P1D-m", ["uo", "vo"], start, end,
           depth=(0.494025, 0.494025))
    ensure(wind, "cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H", ["eastward_wind", "northward_wind"],
           start, end)
    if not cur.exists():                      # ensure() raises on failure, so this is a belt-and-braces
        print("currents unavailable — see the fetch error above")
        return 1

    # currents are m/s; wind is m/s at 10 m. Project both on the onshore axis.
    ou, ov = onshore_unit()
    c = weekly_mean(cur, "uo", "vo", "W")
    c["onshore_cur"] = c["u"] * ou + c["v"] * ov
    c["speed_cur"] = np.hypot(c["u"], c["v"])
    df = c[["wk", "onshore_cur", "speed_cur"]]
    if wind.exists():
        w = weekly_mean(wind, "eastward_wind", "northward_wind", "H")
        w["onshore_wind"] = w["u"] * ou + w["v"] * ov
        w["speed_wind"] = np.hypot(w["u"], w["v"])
        df = df.merge(w[["wk", "onshore_wind", "speed_wind"]], on="wk", how="left")

    # bloom onsets from the FWC weekly matrix
    mat = pd.read_pickle("/tmp/tampa_weekly.pkl")
    top = mat.columns[mat.notna().mean() > 0.85]
    bl = (mat[top] >= 1e5).any(axis=1)
    onset_wks = set(bl.index[(bl) & (~bl.shift(1).fillna(False))])
    df["bloom_onset"] = df["wk"].isin(onset_wks)
    df["bloom_any"] = df["wk"].isin(set(bl.index[bl]))

    print(f"\nweeks analysed: {len(df)} | bloom-onset weeks: {int(df['bloom_onset'].sum())} "
          f"| any-bloom weeks: {int(df['bloom_any'].sum())}")
    print(f"onshore unit vector (lat,lon-scaled): {ou:+.3f}, {ov:+.3f}")
    for col in ("onshore_cur", "onshore_wind", "speed_cur", "speed_wind"):
        if col not in df or df[col].isna().all():
            continue
        a = df.loc[df["bloom_onset"], col].dropna()
        b = df.loc[~df["bloom_onset"], col].dropna()
        if len(a) < 3:
            continue
        # Welch t-test without scipy dependency on assumptions: report means + a permutation p
        rng = np.random.default_rng(0)
        diff = a.mean() - b.mean()
        pool = np.concatenate([a.values, b.values])
        null = []
        for _ in range(4000):
            rng.shuffle(pool)
            null.append(pool[:len(a)].mean() - pool[len(a):].mean())
        p = float((np.abs(null) >= abs(diff)).mean())
        print(f"  {col:14s} onset {a.mean():+.4f} vs other {b.mean():+.4f} "
              f"| diff {diff:+.4f} | perm p {p:.3f} {'<-- signal' if p < 0.05 else ''}")
    # STRICTEST CONTROL: compare onset vs non-onset weeks WITHIN the same calendar month.
    # Without this the test just detects that blooms happen in autumn, when Florida's winds differ.
    print("\n--- within-month control (onset vs non-onset, same calendar month) ---")
    df["month"] = df["wk"].dt.month
    diffs, weights = [], []
    for m, g in df.groupby("month"):
        if "onshore_wind" not in g or g["onshore_wind"].isna().all():
            continue
        a = g.loc[g.bloom_onset, "onshore_wind"].dropna()
        b = g.loc[~g.bloom_onset, "onshore_wind"].dropna()
        if len(a) >= 3 and len(b) >= 3:
            diffs.append(a.mean() - b.mean()); weights.append(len(a))
    if diffs:
        diffs, weights = np.array(diffs), np.array(weights)
        print(f"  months compared: {len(diffs)} | weighted mean diff "
              f"{np.average(diffs, weights=weights):+.3f} | onset more offshore in "
              f"{int((diffs < 0).sum())}/{len(diffs)} months")
    df.to_csv(GS / "tampa_transport_weeks.csv", index=False)
    print(f"\nwrote {GS/'tampa_transport_weeks.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
