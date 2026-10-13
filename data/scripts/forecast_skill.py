#!/usr/bin/env python3
"""
BloomShield — does the measured record actually support a FORECAST?

The question this answers: can the project claim a prediction layer, and if so of
what kind? The answer depends entirely on whether a forecast built from this data
beats a SEASONAL climatology baseline. A seasonal baseline is the honest competitor
because the project has already measured the season (every bloom day falls in
Nov-Apr) — so "persistence beats the overall base rate" is not enough. It has to
beat "just use the monthly average".

If it does not beat the seasonal baseline, the truthful claim is a SEASONAL RISK
MODEL, not a short-horizon forecast. This script exists so that claim is made on
evidence rather than on hope.

Read-only. Prints a report; writes nothing.

Run: python3 data/scripts/forecast_skill.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import xarray as xr

NC = "data/raw/gulf_oman/oc_4km_multi.nc"
THRESHOLDS = [2.0, 3.0, 5.0, 8.0]     # ug/L
LAGS = [1, 2, 3, 5, 7, 14]             # days ahead


def load_series() -> tuple[pd.Series, pd.Series]:
    ds = xr.open_dataset(NC)
    chl = ds["CHL"]
    mean_s = chl.mean(dim=["latitude", "longitude"]).to_pandas().dropna()
    max_s = chl.max(dim=["latitude", "longitude"]).to_pandas().dropna()
    return mean_s.sort_index(), max_s.sort_index()


def brier(p: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((p - y) ** 2))


def evaluate(s: pd.Series, thr: float, tag: str) -> list[dict]:
    """Compare a persistence forecast against two climatology baselines."""
    obs = (s > thr).astype(int)
    month = s.index.month

    base = float(obs.mean())                       # overall base rate
    by_month = obs.groupby(month).mean()           # seasonal climatology
    clim_seasonal = month.map(by_month).to_numpy(float)

    rows = []
    for h in LAGS:
        # Persistence: predict the state h days ago. Only where both endpoints exist.
        prev = obs.shift(h)
        cur = obs
        ok = prev.notna() & cur.notna()
        # Contiguity: require the h-day window to be densest-possible (drop gaps)
        idx = s.index
        contiguous = np.ones(len(idx), dtype=bool)
        for k in range(1, h + 1):
            contiguous &= np.isin(idx, idx - pd.Timedelta(days=k))
        ok = ok.to_numpy() & contiguous

        if ok.sum() < 200:
            continue
        y = cur.to_numpy(float)[ok]
        p_persist = prev.to_numpy(float)[ok]
        p_clim = np.full(len(y), base)
        p_seas = clim_seasonal[ok]

        bs_p = brier(p_persist, y)
        bs_c = brier(p_clim, y)
        bs_s = brier(p_seas, y)
        rows.append({
            "h": h, "n": int(ok.sum()),
            "base": base * 100,
            "lift": (p_persist[y == 1].mean() if (y == 1).any() else 0) * 100,
            "bss_vs_flat": (1 - bs_p / bs_c) * 100 if bs_c else 0,
            "bss_vs_seasonal": (1 - bs_p / bs_s) * 100 if bs_s else 0,
        })
    return rows


def main() -> None:
    mean_s, max_s = load_series()
    print("=" * 82)
    print("BLOOMSHIELD — FORECAST SKILL TEST")
    print("=" * 82)
    print(f"series: {len(mean_s)} valid days, {mean_s.index.min().date()} -> {mean_s.index.max().date()}")
    print()
    print("Brier skill score = 1 - BS(forecast)/BS(baseline).")
    print("  > 0  the forecast beats that baseline")
    print("  <= 0 it does not; the baseline is as good or better")
    print("The SEASONAL baseline is the one that matters: it already knows the Nov-Apr season.")

    for s, tag in ((mean_s, "SPATIAL MEAN"), (max_s, "SPATIAL MAX (worst pixel)")):
        print()
        print("=" * 82)
        print(f"{tag}")
        print("=" * 82)
        for thr in THRESHOLDS:
            rows = evaluate(s, thr, tag)
            if not rows:
                continue
            print(f"\n  threshold CHL > {thr:g} ug/L   (overall base rate "
                  f"{rows[0]['base']:.2f}% of days)")
            print(f"    {'lead':>5} {'n':>6} {'persist says yes':>17} "
                  f"{'BSS vs flat':>12} {'BSS vs SEASONAL':>16}")
            for r in rows:
                flag = ""
                if r["h"] <= 3:
                    flag = "  <-- beats season" if r["bss_vs_seasonal"] > 0 else "  (no edge)"
                print(f"    {r['h']:>4}d {r['n']:>6} {r['lift']:>16.1f}% "
                      f"{r['bss_vs_flat']:>11.1f}% {r['bss_vs_seasonal']:>15.1f}%{flag}")


if __name__ == "__main__":
    main()
