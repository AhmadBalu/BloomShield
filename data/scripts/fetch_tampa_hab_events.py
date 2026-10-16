#!/usr/bin/env python3
"""Fetch FWC / FWRI Harmful Algal Bloom samples (Karenia brevis cell counts) for Tampa Bay.

Case study #2's LABEL source. Open ArcGIS REST on gis.myfwc.com — no key, no registration.

Why this script exists rather than a one-liner: the API caps a query at 2,000 records and its
resultOffset paging silently under-returns on long series. Pulling with offsets "found" a
2018-2023 gap in Tampa Bay that does not exist. This pulls YEAR BY YEAR with an ArcGIS date
literal, which is the only reliable way to get the full record.

Output: data/raw/florida_tampa_hab/hab_samples_tampa.csv
Run:    python3 data/scripts/fetch_tampa_hab_events.py [START_YEAR] [END_YEAR]
"""
from __future__ import annotations

import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "raw" / "florida_tampa_hab" / "hab_samples_tampa.csv"
BASE = "https://gis.myfwc.com/mapping/rest/services/Open_Data/"
# Apollo Beach / Tampa Bay Water desalination plant (TECO Big Bend), eastern Tampa Bay
BOX = {"xmin": -82.75, "ymin": 27.50, "xmax": -82.20, "ymax": 28.05,
       "spatialReference": {"wkid": 4326}}
SERVICES = [("Historic_Harmful_Algal_Bloom_Events_2007___2014", 1),
            ("Historic_Harmful_Algal_Bloom_Events_2015___2023", 12),
            ("Recent_Harmful_Algal_Bloom__HAB__Events_2024_present", 7)]
FIELDS = "OBJECTID,SAMPLE_DATE,TIME,DEPTH,LOCATION,LATITUDE,LONGITUDE,NAME,COUNT_,HAB_ID"
COLS = FIELDS.split(",")


def get(url: str, params: dict, tries: int = 3) -> dict:
    q = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(tries):
        try:
            req = urllib.request.Request(q, headers={"User-Agent": "Mozilla/5.0 (research)"})
            with urllib.request.urlopen(req, timeout=200) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))
    return {}


def main() -> int:
    y0 = int(sys.argv[1]) if len(sys.argv) > 1 else 2007
    y1 = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    rows, seen = [], set()
    for svc, lid in SERVICES:
        url = f"{BASE}{svc}/MapServer/{lid}/query"
        for year in range(y0, y1 + 1):
            where = f"SAMPLE_DATE >= DATE '{year}-01-01' AND SAMPLE_DATE < DATE '{year+1}-01-01'"
            offset, got = 0, 0
            while True:
                r = get(url, {"where": where, "geometry": json.dumps(BOX),
                              "geometryType": "esriGeometryEnvelope", "inSR": "4326",
                              "spatialRel": "esriSpatialRelIntersects", "outFields": FIELDS,
                              "returnGeometry": "false", "resultOffset": offset,
                              "resultRecordCount": 2000, "orderByFields": "SAMPLE_DATE",
                              "f": "json"})
                feats = r.get("features", [])
                for f in feats:
                    a = f["attributes"]
                    key = (a.get("HAB_ID"), a.get("SAMPLE_DATE"), a.get("LATITUDE"),
                           a.get("LONGITUDE"), a.get("COUNT_"))
                    if key in seen:
                        continue
                    seen.add(key)
                    rows.append(a)
                    got += 1
                if len(feats) < 2000:
                    break
                offset += 2000
            if got:
                print(f"  {svc[:44]:46s} {year}: {got}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    print(f"\nwrote {len(rows)} unique samples -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
