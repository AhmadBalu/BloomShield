#!/usr/bin/env python3
"""
BloomShield — does the "May–Oct records zero" claim survive a lower threshold?

WHY THIS EXISTS (self-check, not a pitch asset):
The project's own analysis reported that every bloom day in 28.8 years falls in
Nov–Apr, with **zero** bloom days in May–October. That claim was placed on the
pitch's strongest slide.

Published literature on this exact sea region does NOT agree. Peer-reviewed work
on the Gulf of Oman / Arabian Sea reports TWO climatological blooms — a winter
bloom peaking in February AND a **summertime bloom peaking in September**
(e.g. "Global models for investigation of phytoplankton blooms in the Oman Sea
and the northwest of Arabian Sea"; and 2014 MODIS seasonal mapping of the Arabian
Gulf + Gulf of Oman).

If the summer bloom exists, one of two things is true, and they lead to opposite
conclusions:
  (a) The bloom is present but BELOW the 5 ug/L threshold used earlier -> the
      "zero in May–Oct" claim is a THRESHOLD ARTIFACT and must be withdrawn.
  (b) The bloom genuinely is absent in this specific coastal box -> the claim
      holds, but its scope must be narrowed to "this box", not "this sea".

This script distinguishes (a) from (b) by printing the monthly distribution at a
range of thresholds. Read-only.

Run: python3 data/scripts/bloom_window_by_threshold.py
"""
import numpy as np
import xarray as xr

NC = "data/raw/gulf_oman/oc_4km_multi.nc"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def main() -> None:
    ds = xr.open_dataset(NC)
    s = ds["CHL"].mean(dim=["latitude", "longitude"]).to_pandas().dropna()
    months = s.index.month
    span = (s.index.max() - s.index.min()).days / 365.25

    print("=" * 78)
    print("DOES 'MAY-OCTOBER RECORDS ZERO' SURVIVE A LOWER THRESHOLD?")
    print("=" * 78)
    print(f"valid days: {len(s)}   span: {span:.1f} yr   units: mg/m3 == ug/L")
    print()
    print("Literature for this sea region reports a SECOND, summer bloom peaking")
    print("in September. Watch the May-Oct columns as the threshold comes down.")
    print()

    header = f"{'thr':>6} {'days':>6} {'rate':>7} | " + " ".join(f"{m:>4}" for m in MONTHS)
    print(header)
    print("-" * len(header))

    for thr in (10.0, 8.0, 5.0, 4.0, 3.0, 2.0, 1.5, 1.0):
        mask = s > thr
        counts = [int((mask & (months == i)).sum()) for i in range(1, 13)]
        rate = 100 * mask.mean()
        cells = " ".join(f"{c:>4}" for c in counts)
        print(f"{thr:>6.1f} {int(mask.sum()):>6} {rate:>6.2f}% | {cells}")

    print()
    print("=" * 78)
    print("VERDICT")
    print("=" * 78)
    summer = [2, 3, 4]   # zero-based indices for Jun, Jul, Aug
    for thr in (5.0, 3.0, 2.0, 1.0):
        mask = s > thr
        sj = sum(int((mask & (months == i)).sum()) for i in [6, 7, 8, 9, 10])
        print(f"  > {thr:>4.1f} ug/L : Jun-Oct bloom days = {sj}")
    print()
    print("If Jun-Oct stays 0 at every threshold, the claim is real for this box.")
    print("If it rises as the threshold falls, the earlier claim was a threshold")
    print("artifact and must be withdrawn from the deck.")


if __name__ == "__main__":
    main()
