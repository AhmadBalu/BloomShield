#!/usr/bin/env python3
"""Fetch the global harmful-algal-EVENT record (HAEDAT) and its geolocated points.

HAEDAT = Harmful Algae Event Database (IOC-UNESCO / ICES / PICES). One row per documented
harmful event, with date, country, region, causative species, effects, and lat/lon.

Why this matters to us: it is the ONLY global bloom record, and it is a map of MONITORING
PROGRAMMES, not of blooms. Measured on the pull below: the top 3 reporters hold 45% of all
events, and every Gulf state combined holds 28 (0.20%). Absence of a record is absence of
monitoring — which is exactly why a Saudi claim requires the plant's own intake record.

Output: data/raw/hab_global/haedat_events.csv + haedat_points.json
Run:    python3 data/scripts/fetch_haedat_events.py
"""
from __future__ import annotations

import csv
import io
import json
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "raw" / "hab_global"
URL = "https://haedat.iode.org/events/export/csv/"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (research)"})
    data = urllib.request.urlopen(req, timeout=300).read()
    (OUT / "haedat_events.csv").write_bytes(data)

    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8", "replace"))))
    pts = []
    for r in rows:
        try:
            la, lo = float(r["Latitude"]), float(r["Longitude"])
        except (TypeError, ValueError):
            continue
        if not (-90 <= la <= 90 and -180 <= lo <= 180):
            continue
        pts.append({"la": round(la, 3), "lo": round(lo, 3), "y": (r.get("Year") or "")[:4],
                    "c": (r.get("Country") or "").title(),
                    "s": (r.get("Causative Species") or "")[:28]})
    (OUT / "haedat_points.json").write_text(json.dumps(pts, separators=(",", ":")))
    print(f"{len(rows)} events, {len(pts)} geolocated -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
