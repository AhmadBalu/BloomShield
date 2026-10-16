#!/usr/bin/env python3
"""Extract the useful columns from the REPHY (France) archive into a compact CSV.

Source: SEANOE dataset 00361/47248 — REPHY, the French phytoplankton monitoring programme,
1987-2022, Atlantic/Channel + Mediterranean, 592 stations. Open licence. Download the zip to
data/raw/global_sites/rephy.zip first (the file is ~37 MB compressed / ~1.2 GB of CSV inside).

Columns kept: station, date, coordinates, parameter, taxon, value — for chlorophyll a, total
phytoplankton abundance, harmful-indicator species abundance, temperature and salinity.

TRAP (cost us a 59% data loss once): REPHY dates are **DD/MM/YYYY**. pandas' default parsing
treats them as MM/DD, which swaps day and month for every day <= 12 and coerces every day > 12
to NaT. This script parses with an explicit "%d/%m/%Y" format, and then ASSERTS that some rows
had a day-token above 12 — if none do, the format is wrong.

Out: data/raw/global_sites/rephy_extract.csv (gitignored: 144 MB)
Run: python3 data/scripts/build_rephy_extract.py
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import sys
import zipfile
from pathlib import Path

csv.field_size_limit(10 ** 7)
HERE = Path(__file__).resolve().parent
GS = HERE.parent / "raw" / "global_sites"
ZIP = GS / "rephy.zip"
OUT = GS / "rephy_extract.csv"

KEEP = {
    "Chlorophylle a",
    "Flore Totale - abondance de cellules",
    "Flore Partielle - abondance de cellules",
    "Flore Partielle Indicatrice - abondance de cellules",
    "Température de l'eau",
    "Salinité",
}
C_ST, C_LAB, C_DATE, C_MINX, C_MINY, C_PLAB, C_TAX, C_VAL = 1, 3, 5, 9, 11, 38, 44, 48


def main() -> int:
    z = zipfile.ZipFile(ZIP)
    rows, bad, day_over_12 = 0, 0, 0
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["basin", "station_id", "station", "date", "lat", "lon", "param", "taxon", "value"])
        for fname in z.namelist():
            if not fname.endswith(".csv"):
                continue
            basin = "Med" if "Med" in fname else "Manche_Atlantique"
            with z.open(fname) as fz:
                rd = csv.reader(io.TextIOWrapper(fz, encoding="latin-1", newline=""), delimiter=";")
                next(rd, None)
                for r in rd:
                    if len(r) <= C_VAL:
                        continue
                    param = (r[C_PLAB] or "").strip()
                    if param not in KEEP:
                        continue
                    raw = (r[C_DATE] or "").strip()[:10]
                    iso = ""
                    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
                        try:
                            iso = dt.datetime.strptime(raw, fmt).date().isoformat()
                            if fmt == "%d/%m/%Y" and int(raw[:2]) > 12:
                                day_over_12 += 1
                            break
                        except ValueError:
                            continue
                    if not iso:
                        bad += 1
                        continue
                    try:
                        val = float((r[C_VAL] or "").replace(",", "."))
                    except ValueError:
                        val = None
                    w.writerow([basin, r[C_ST].strip(), r[C_LAB].strip(), iso,
                                r[C_MINY].strip(), r[C_MINX].strip(), param,
                                r[C_TAX].strip()[:60], val])
                    rows += 1
    print(f"wrote {rows:,} rows -> {OUT} ({OUT.stat().st_size/1e6:.0f} MB)")
    print(f"unparsable dates: {bad:,} | rows with day-token > 12 (format check): {day_over_12:,}")
    if day_over_12 == 0:
        print("FATAL: no day-token exceeded 12 — the date format is probably wrong (day/month swapped).")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
