#!/usr/bin/env bash
# ERA5-grade L4 blended wind for the two densest REPHY station clusters (CMEMS, not open-meteo).
#
# Why CMEMS and not open-meteo: open-meteo's archive hard rate-limits bursts (HTTP 429 on every
# request after ~170 calls, still blocked hours later), which silently degraded the wind feature
# set to 2% coverage. The CMEMS wind product is one consistent global source, we already hold
# credentials for it, and it has no such limit.
#
# Boxes (cover the Thau/Sète Mediterranean cluster and the Brittany Atlantic cluster):
#   Med:       lon 2.5 .. 6.0 E   lat 42.5 .. 44.0 N
#   Atlantic:  lon -5.5 .. -2.0 E lat 47.0 .. 49.0 N
# Variables: eastward_wind, northward_wind at 10 m (hourly) -> monthly means computed locally.
#
# Usage: bash data/scripts/fetch_rephy_wind_cmems.sh [START] [END]
set -u
source "$(dirname "$0")/cmems_env.sh" || exit 1
START="${1:-2015-01-01}"
END="${2:-2022-12-31}"
OUT="/root/bloomshield Latest/data/raw/global_sites"
mkdir -p "$OUT"
DS=cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H

for spec in "med:2.5:6.0:42.5:44.0" "atl:-5.5:-2.0:47.0:49.0"; do
  IFS=: read -r name xmin xmax ymin ymax <<< "$spec"
  echo "=== [$name] $DS  $START -> $END"
  copernicusmarine subset -i $DS -x "$xmin" -X "$xmax" -y "$ymin" -Y "$ymax" \
    -t "$START" -T "$END" -v eastward_wind -v northward_wind \
    -o "$OUT" -f "rephy_wind_${name}.nc" 2>&1 | tail -4
  [ -f "$OUT/rephy_wind_${name}.nc" ] && du -h "$OUT/rephy_wind_${name}.nc"
done
