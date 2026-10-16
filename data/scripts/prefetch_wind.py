#!/usr/bin/env python3
"""Prefetch monthly wind (ERA5 via open-meteo) for REPHY stations, incrementally.

Why a separate script: open-meteo's archive rate-limits bursts hard (HTTP 429) — 155 of our
first 162 requests were rejected, which silently produced a 2%-coverage feature set and a
crashed experiment. So: prefetch here, slowly, writing after every station (partial progress
survives a kill), then run the experiment against the cache only.

Run: python3 data/scripts/prefetch_wind.py [N_STATIONS] [SLEEP_SECONDS]
Out: data/raw/global_sites/wind_by_station.json   (keyed by station id -> {YYYY-MM-DD: [max, mean]})
"""
from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
CACHE = GS / "wind_by_station.json"


def main() -> int:
    n_stations = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    sleep_s = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0

    df = pd.read_csv(GS / "rephy_extract.csv", dtype={"station_id": str},
                     usecols=["station_id", "date", "lat", "lon"])
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["ym"] = df["date"].dt.to_period("M").dt.to_timestamp()
    ev = df.groupby(["station_id", "ym"]).size().reset_index()
    count = ev.groupby("station_id").size().sort_values(ascending=False)
    loc = df.dropna(subset=["lat", "lon"]).groupby("station_id")[["lat", "lon"]].first()

    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    todo = [s for s in count.index[:n_stations] if s not in cache]
    print(f"target {len(todo)} stations ({len(cache)} already cached)", flush=True)

    for i, sid in enumerate(todo, 1):
        if sid not in loc.index:
            continue
        lat, lon = float(loc.loc[sid, "lat"]), float(loc.loc[sid, "lon"])
        span = ev[ev.station_id == sid]["ym"]
        url = ("https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode({
            "latitude": lat, "longitude": lon,
            "start_date": str(span.min().date()), "end_date": str(span.max().date()),
            "daily": "wind_speed_10m_max,wind_speed_10m_mean"}))
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research)"})
                j = json.loads(urllib.request.urlopen(req, timeout=120).read())
                d = pd.DataFrame(j["daily"])
                d["ym"] = pd.to_datetime(d["time"]).dt.to_period("M").dt.to_timestamp()
                m = d.groupby("ym").agg(w_max=("wind_speed_10m_max", "mean"),
                                        w_mean=("wind_speed_10m_mean", "mean"))
                cache[sid] = {str(k.date()): [float(v.w_max), float(v.w_mean)]
                              for k, v in m.iterrows()}
                print(f"  [{i}/{len(todo)}] {sid}: {len(cache[sid])} months", flush=True)
                break
            except Exception as e:
                if attempt == 2:
                    print(f"  [{i}/{len(todo)}] {sid}: FAILED {str(e)[:50]}", flush=True)
                else:
                    time.sleep(6)
        CACHE.write_text(json.dumps(cache))      # incremental: partial progress survives
        time.sleep(sleep_s)
    print(f"cached wind for {len(cache)} stations -> {CACHE}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
