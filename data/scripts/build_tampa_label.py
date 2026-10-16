#!/usr/bin/env python3
"""Build the Tampa Bay (Florida) bloom LABEL series from FWC / FWRI cell counts.

Case study #2. Unlike the California PoC — where the label is a chlorophyll
percentile proxy (chl above a seasonal p90) — this label is the actual harmful
organism: **Karenia brevis cell counts per litre**, sampled per station and day.

Source: FWC / FWRI Harmful Algal Bloom sampling, published as open ArcGIS REST
services on gis.myfwc.com (no key, no registration):
    Open_Data/Historic_Harmful_Algal_Bloom_Events_2007___2014   (layer 1)
    Open_Data/Historic_Harmful_Algal_Bloom_Events_2015___2023   (layer 12)
    Open_Data/Recent_Harmful_Algal_Bloom__HAB__Events_2024_present (layer 7)
Fetch: data/scripts/fetch_tampa_hab_events.py

LABEL DEFINITION (Florida's own reporting categories):
    very low   < 1e3     low 1e3-1e4     medium 1e4-1e5
    high       1e5-1e6   very high > 1e6        cells/L
  A day is a BLOOM DAY when the day's maximum K. brevis count across the Tampa
  Bay network reaches the "high" category (>= 1e5 cells/L).

Intake reference: Tampa Bay Seawater Desalination Plant, Apollo Beach, FL
(co-located with TECO Big Bend Power Station), 27.7953 N, -82.4034 W.
"""
from __future__ import annotations

import csv
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "raw" / "florida_tampa_hab" / "hab_samples_tampa.csv"
OUT_DAILY = HERE.parent / "raw" / "florida_tampa_hab" / "tampa_daily_label.csv"
PLANT = (27.7953, -82.4034)
NETWORK_KM = 40.0          # radius of the label network around the intake
BLOOM = 1e5                # "high" category, cells/L


def haversine(lat1, lon1, lat2, lon2):
    import math
    R = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def main() -> int:
    df = pd.read_csv(RAW)
    df["date"] = pd.to_datetime(df["SAMPLE_DATE"], unit="ms").dt.normalize()
    df["count"] = pd.to_numeric(df["COUNT_"], errors="coerce")
    df["km"] = [haversine(PLANT[0], PLANT[1], la, lo)
                for la, lo in zip(df["LATITUDE"], df["LONGITUDE"])]
    net = df[(df["km"] < NETWORK_KM) & df["count"].notna()]

    daily = (net.groupby("date")
                .agg(max_count=("count", "max"),
                     stations=("LOCATION", "nunique"),
                     samples=("count", "size"))
                .reset_index())
    daily["bloom"] = (daily["max_count"] >= BLOOM).astype(int)
    daily["year"] = daily["date"].dt.year
    daily["month"] = daily["date"].dt.month
    daily.to_csv(OUT_DAILY, index=False)

    print(f"samples in file            : {len(df)}")
    print(f"samples within {NETWORK_KM:.0f} km of the intake: {len(net)}")
    print(f"date range                 : {daily['date'].min().date()} -> {daily['date'].max().date()}")
    print(f"sampled days               : {len(daily)}")
    print(f"BLOOM days (>= {BLOOM:,.0f} cells/L): {int(daily['bloom'].sum())}"
          f"  ({daily['bloom'].mean():.1%} of sampled days)")
    print(f"peak count                 : {daily['max_count'].max():,.0f} cells/L")
    print("\nper year:")
    per = daily.groupby("year").agg(sampled_days=("bloom", "size"), bloom_days=("bloom", "sum"),
                                    peak=("max_count", "max"))
    print(per.to_string())
    print("\nbloom days by month (all years):")
    print(daily[daily.bloom == 1].groupby("month").size().to_string())
    print(f"\nwrote {OUT_DAILY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
