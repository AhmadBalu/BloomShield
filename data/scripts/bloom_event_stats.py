#!/usr/bin/env python3
"""
BloomShield — REAL bloom-event statistics for the Gulf of Oman / Fujairah intake.

Purpose: replace every INVENTED number in the demo with a measured one, or show
why the demo's scenario is not defensible at this site.

Source: data/raw/gulf_oman/oc_4km_multi.nc — Copernicus Marine
cmems_obs-oc_glo_bgc-plankton_my_l3-multi-4km_P1D, box lon 56.8-57.6, lat 24.8-25.6,
19x19 grid at 4 km, daily, 1998-01-01 to 2026-10-03.

UNIT NOTE: the file stores CHL in mg/m3. 1 mg/m3 == 1 ug/L, so mg/m3 and ug/L are
interchangeable here. This matters: the demo asserts a headline of 84 ug/L.

Read-only. Prints a report; writes nothing except stdout.
"""
import numpy as np
import pandas as pd
import xarray as xr

NC = "data/raw/gulf_oman/oc_4km_multi.nc"


def runs_above(mask: pd.Series) -> list[int]:
    """Lengths of contiguous True runs (bloom events)."""
    out, cur = [], 0
    for v in mask.values:
        if v:
            cur += 1
        elif cur:
            out.append(cur)
            cur = 0
    if cur:
        out.append(cur)
    return out


def main() -> None:
    ds = xr.open_dataset(NC)
    chl = ds["CHL"]

    # Two views: the spatial MEAN (what the region looks like) and the spatial MAX
    # (the worst single 4 km pixel). The mean smooths peaks, so reporting only the
    # mean would understate what an intake could actually see. Report both.
    mean_s = chl.mean(dim=["latitude", "longitude"]).to_pandas().dropna()
    max_s = chl.max(dim=["latitude", "longitude"]).to_pandas().dropna()

    span_years = (mean_s.index.max() - mean_s.index.min()).days / 365.25

    print("=" * 72)
    print("BLOOMSHIELD — REAL BLOOM STATISTICS, GULF OF OMAN / FUJAIRAH")
    print("=" * 72)
    print(f"record          : {mean_s.index.min().date()} -> {mean_s.index.max().date()}"
          f"  ({span_years:.1f} yr)")
    print(f"valid days      : {len(mean_s)} of 10503  ({100*len(mean_s)/10503:.1f}% coverage)")
    print("units           : mg/m3 == ug/L")

    print()
    print("--- CHL distribution (mg/m3 == ug/L) ---")
    print(f"{'':>14}{'mean':>10}{'max':>10}")
    for label, s in (("spatial mean", mean_s), ("spatial MAX", max_s)):
        print(f"{label:>14}{s.mean():>10.3f}{s.max():>10.3f}")
    print()
    print("percentiles (spatial mean / spatial MAX):")
    for q in (50, 75, 90, 95, 99, 99.9):
        print(f"  p{q:<6} {np.percentile(mean_s, q):>8.3f}  {np.percentile(max_s, q):>8.3f}")

    print()
    print("--- the demo's headline scenario, checked against the record ---")
    DEMO_CHL = 84.0  # ug/L claimed on screen
    obs_max_mean = mean_s.max()
    obs_max_pixel = max_s.max()
    print(f"demo asserts            : {DEMO_CHL:.0f} ug/L")
    print(f"site max, spatial mean  : {obs_max_mean:.1f} ug/L  on {mean_s.idxmax().date()}")
    print(f"site max, single pixel  : {obs_max_pixel:.1f} ug/L  on {max_s.idxmax().date()}")
    print(f"demo / observed max     : {DEMO_CHL/obs_max_mean:.2f}x the spatial-mean maximum")
    print(f"                        : {DEMO_CHL/obs_max_pixel:.2f}x the single-pixel maximum")
    verdict = ("OUT OF RANGE — the demo's scenario exceeds anything observed at this site"
               if DEMO_CHL > obs_max_pixel else "within the observed range")
    print(f"verdict                 : {verdict}")

    print()
    print("--- bloom events and BASE RATE (the real prior for p) ---")
    print("The demo assumes p = 62%. The record gives the actual frequency instead.")
    print()
    print(f"{'threshold':>10} {'days':>7} {'base rate':>11} {'events':>7} {'ev/yr':>7} "
          f"{'med dur':>8} {'max dur':>8}")
    for thr in (2.0, 3.0, 5.0, 8.0, 10.0, 15.0):
        m = mean_s > thr
        ev = runs_above(m)
        med = int(np.median(ev)) if ev else 0
        mx = max(ev) if ev else 0
        print(f"{thr:>10.1f} {m.sum():>7} {100*m.mean():>10.2f}% {len(ev):>7} "
              f"{len(ev)/span_years:>7.2f} {med:>8} {mx:>8}")

    print()
    print("--- top 10 bloom days on record (spatial mean) ---")
    for d, v in mean_s.nlargest(10).items():
        print(f"  {d.date()}  {v:>7.2f} ug/L")

    print()
    print("--- seasonality of bloom days (CHL > 5) ---")
    b = mean_s[mean_s > 5]
    by_month = b.groupby(b.index.month).size()
    names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for m in range(1, 13):
        n = int(by_month.get(m, 0))
        print(f"  {names[m-1]}  {'#'*min(n, 60)} {n}")

    print()
    print("=" * 72)
    print("WHAT THIS MEANS FOR THE PITCH")
    print("=" * 72)
    br5 = 100 * (mean_s > 5).mean()
    print(f"* Bloom days (CHL>5) are {br5:.2f}% of observed days.")
    print("  A raw forecast saying 'P = 62%' is therefore a RARE, high-information")
    print("  state, not a routine one -- which is the argument FOR the decision layer.")
    print(f"* The site's ceiling is ~{obs_max_pixel:.0f} ug/L (single pixel), not 84 ug/L.")
    print("  Either recalibrate the demo to the record, or label it a stress scenario")
    print("  beyond the observed range. Do not present it as this site's expected event.")
    print("* These are satellite surface chlorophyll-a, not a plant measurement:")
    print("  a surrogate, not a cell count and not TEP.")


if __name__ == "__main__":
    main()
