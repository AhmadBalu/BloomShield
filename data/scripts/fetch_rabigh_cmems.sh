#!/usr/bin/env bash
# Rabigh (Red Sea) feature matrix for the public-data bloom-onset prototype.
#
# No plant data is used or required. The target is the GAP-FREE MODELLED
# chlorophyll series, so the label is MODELLED, not observed. That is the honest
# framing: this prototype measures whether onset is learnable from public data,
# not whether the forecast is right at a real intake.
#
# Sources mirror fetch_gulf_oman_cmems.sh:
#   modelled BGC hindcast  -- gap-free chl + nutrients (no cloud holes)
#   physics reanalysis     -- SST, salinity, currents, SSH, mixed-layer depth
#   wind                   -- eastward/northward at the surface
#
# Credentials come from cmems_env.sh and are never echoed.
#
# Usage: bash fetch_rabigh_cmems.sh [START] [END]
set -u
source "$(dirname "$0")/cmems_env.sh" || exit 1

START="${1:-2012-01-01}"
END="${2:-2021-12-31}"
# Rabigh SWRO intake, Red Sea coast (~22.72N, 39.02E)
BOX=(-x 38.7 -X 39.4 -y 22.5 -Y 23.1)
OUT="/root/bloomshield Latest/data/raw/rabigh"
mkdir -p "$OUT"

echo "=== Rabigh CMEMS fetch: $START -> $END"
echo "=== box: lon 38.7..39.4  lat 22.5..23.1"
echo "=== out: $OUT"

run () {  # name dataset file varlist...
  local name="$1" ds="$2" file="$3"; shift 3
  local vargs=(); for v in "$@"; do vargs+=(-v "$v"); done
  echo
  echo "---------- [$name] $ds"
  if copernicusmarine subset -i "$ds" "${BOX[@]}" -t "$START" -T "$END" \
       "${vargs[@]}" "${DEPTH[@]}" -o "$OUT" -f "$file" 2>&1 | tail -8; then
    if [ -f "$OUT/$file" ]; then echo "   OK  $(du -h "$OUT/$file" | cut -f1)  $file"; else echo "   MISSING $file"; fi
  else
    echo "   FAILED $name"
  fi
}

# 1. Modelled BGC hindcast: gap-free chl is the TARGET; nutrients are predictors.
DEPTH=(-z 0.505 -Z 0.505)
run "bgc-hindcast" cmems_mod_glo_bgc_my_0.25deg_P1D-m \
    bgc_025.nc chl no3 po4 o2 si

# 2. Physics reanalysis, surface only (otherwise all 50 levels = huge).
DEPTH=(-z 0.494025 -Z 0.494025)
run "physics-glorys" cmems_mod_glo_phy_my_0.083deg_P1D-m \
    phy_glorys.nc thetao so uo vo zos mlotst

# 3. Wind, surface, hourly (the 0.25deg variant stops in 2009).
DEPTH=()
run "wind-0125" cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H \
    wind_0125.nc eastward_wind northward_wind

echo
echo "=== done. contents:"
ls -la "$OUT"
