#!/usr/bin/env python3
"""NCM Weather API puller for BloomShield.

Credentials are NEVER hardcoded and never committed. Provide them one of two ways:

  1. a file  data/scripts/ncm_env.sh  (gitignored) containing:
         export NCM_USER='...'
         export NCM_PASS='...'
  2. environment variables NCM_USER / NCM_PASS

Usage:
    # see the exact URLs without needing credentials
    python ncm_pull.py find --lat 17.7 --lon 41.9 --start 2019-01-01T00Z --end 2019-02-01T00Z \
        --params t_sea_sfc:C,salinity:psu,wind_speed_10m:ms,wind_dir_10m:d,significant_wave_height:m --dry

    # locate the nearest coastal station that has our parameters over our period
    python ncm_pull.py find --lat 17.7 --lon 41.9 --start 2019-01-01T00Z --end 2019-02-01T00Z \
        --params t_sea_sfc:C,salinity:psu,wind_speed_10m:ms,wind_dir_10m:d,significant_wave_height:m

    # pull raw hourly observations (no interpolation; gaps stay as -999)
    python ncm_pull.py pull --station 164 --start 2019-01-01T00Z --end 2020-01-01T00Z \
        --params t_sea_sfc:C,salinity:psu --out ncm_station164.csv
"""
import argparse
import base64
import csv
import io
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api-mm.ncm.gov.sa"
# Documented reserved values: mean "not valid". Mask, never average.
INVALID = {-999.0, -888.0}


def _parse_env_sh(path):
    """Read `export K='V'` lines from a shell file without executing it."""
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            m = re.match(r"\s*export\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)\s*$", line)
            if m:
                out[m.group(1)] = m.group(2).strip().strip("'\"")
    return out


def creds():
    user, pw = os.environ.get("NCM_USER"), os.environ.get("NCM_PASS")
    if not (user and pw):
        here = os.path.dirname(os.path.abspath(__file__))
        env = _parse_env_sh(os.path.join(here, "ncm_env.sh"))
        user = user or env.get("NCM_USER")
        pw = pw or env.get("NCM_PASS")
    if not (user and pw):
        sys.exit(
            "No NCM credentials found.\n"
            "Create data/scripts/ncm_env.sh with:\n"
            "    export NCM_USER='...'\n"
            "    export NCM_PASS='...'\n"
            "(or set NCM_USER / NCM_PASS). Use --dry to preview URLs without credentials."
        )
    return user, pw


def url_for(path):
    return BASE + path


def fetch(path, user=None, pw=None, timeout=300):
    req = urllib.request.Request(url_for(path), headers={"Accept": "*/*"})
    if user and pw:
        token = base64.b64encode(f"{user}:{pw}".encode()).decode()
        req.add_header("Authorization", "Basic " + token)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:400]
        sys.exit(f"HTTP {e.code} from NCM for {path}\n{body}")
    except urllib.error.URLError as e:
        sys.exit(f"Network error reaching NCM: {e}")


def find_path(lat, lon, start, end, params):
    q = urllib.parse.urlencode(
        {
            "location": f"{lat},{lon}",
            "startdate": start,
            "enddate": end,
            "parameters": params,
        }
    )
    return f"/find_station?{q}"


def pull_path(station, start, end, params):
    # raw observations only: no temporal interpolation, gaps remain -999
    return (
        f"/{start}--{end}:PT1H/{params}/id_{station}/csv"
        "?model=mix-obs&temporal_interpolation=none"
    )


def mask_invalid(rows):
    return [
        [(None if (isinstance(c, float) and c in INVALID) else c) for c in r] for r in rows
    ]


def cmd_find(a):
    path = find_path(a.lat, a.lon, a.start, a.end, a.params)
    if a.dry:
        print(url_for(path))
        return
    u, p = creds()
    print(fetch(path, u, p, timeout=600))


def cmd_pull(a):
    path = pull_path(a.station, a.start, a.end, a.params)
    if a.dry:
        print(url_for(path))
        return
    u, p = creds()
    raw = fetch(path, u, p, timeout=900)
    rd = list(csv.reader(io.StringIO(raw), delimiter=";"))
    if not rd:
        sys.exit("Empty response from NCM.")
    head, body = rd[0], rd[1:]

    def num(x):
        try:
            return float(x)
        except ValueError:
            return x

    rows = [[num(c) for c in r] for r in body]
    rows = mask_invalid(rows)

    masked = sum(1 for r in rows for v in r[1:] if v is None)
    total = sum(1 for r in rows for _ in r[1:])
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(head)
        w.writerows(rows)
    print(f"{len(rows)} rows -> {a.out}")
    if total:
        print(f"masked invalid values ({(', '.join(str(int(i)) for i in sorted(INVALID)))}): "
              f"{masked}/{total} = {100*masked/total:.1f}%  <- report this as gap fraction")


def main():
    ap = argparse.ArgumentParser(description="NCM Weather API puller (BloomShield)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("find", help="locate the nearest station with these parameters/period")
    f.add_argument("--lat", type=float, required=True)
    f.add_argument("--lon", type=float, required=True)
    f.add_argument("--start", required=True, help="e.g. 2019-01-01T00Z")
    f.add_argument("--end", required=True, help="e.g. 2019-02-01T00Z")
    f.add_argument("--params", required=True)
    f.add_argument("--dry", action="store_true", help="print the URL only")
    f.set_defaults(func=cmd_find)

    p = sub.add_parser("pull", help="pull raw hourly observations for a station id")
    p.add_argument("--station", required=True, help="station id, e.g. 164 (id_164)")
    p.add_argument("--start", required=True)
    p.add_argument("--end", required=True)
    p.add_argument("--params", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--dry", action="store_true", help="print the URL only")
    p.set_defaults(func=cmd_pull)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
