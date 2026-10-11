#!/usr/bin/env bash
# Download Gulf of Oman / Fujairah HAB feature matrix from Copernicus Marine.
# Box: lon 56.8..57.6  lat 24.8..25.6  (Fujairah coastal intake, UAE)
# Sources mirror the 2026 Arabian Gulf / Sea of Oman HAB-forecasting paper:
#   ocean colour (chl + phytoplankton functional types), modelled BGC
#   (gap-free chl + nutrients), physics (SST, salinity, currents), wind.
#
# Usage: bash fetch_gulf_oman_cmems.sh [START] [END]
set -u
source "$(dirname "$0")/cmems_env.sh" || exit 1

START="${1:-1998-01-01}"
END="${2:-2026-10-11}"
BOX=(-x 56.8 -X 57.6 -y 24.8 -Y 25.6)
OUT="/root/bloomshield/data/raw/gulf_oman"
mkdir -p "$OUT"

echo "=== Gulf of Oman CMEMS fetch: $START -> $END"
echo "=== box: lon 56.8..57.6  lat 24.8..25.6"
echo "=== out: $OUT"

run () {  # name dataset file varlist...
  local name="$1" ds="$2" file="$3"; shift 3
  local vargs=(); for v in "$@"; do vargs+=(-v "$v"); done
  echo
  echo "---------- [$name] $ds"
  if copernicusmarine subset -i "$ds" "${BOX[@]}" -t "$START" -T "$END" \
       "${vargs[@]}" "${DEPTH[@]}" -o "$OUT" -f "$file" 2>&1 | tail -6; then
    [ -f "$OUT/$file" ] && echo "   OK  $(du -h "$OUT/$file" | cut -f1)  $file" || echo "   MISSING $file"
  else
    echo "   FAILED $name"
  fi
}

DEPTH=()   # default: no depth constraint (surface-only products)

# 1. Ocean colour 4 km multi-sensor (1997-ongoing): bulk chl + functional types.
#    DINO = dinophytes -- the group that contains K. brevis, Noctiluca,
#    and the Gulf's Cochlodinium/Margalefidinium. Most HAB-specific signal.
run "ocean-colour-4km" cmems_obs-oc_glo_bgc-plankton_my_l3-multi-4km_P1D \
    oc_4km_multi.nc CHL CHL_uncertainty DINO DIATO HAPTO GREEN PICO NANO MICRO flags

# 2. Modelled BGC hindcast, gap-free chl + nutrients + oxygen (no cloud holes).
#    surface only: depth 0.5 m level.
DEPTH=(-z 0.505 -Z 0.505)
run "bgc-hindcast" cmems_mod_glo_bgc_my_0.25deg_P1D-m \
    bgc_025.nc chl no3 po4 o2 si

# 3. Physics reanalysis: SST, salinity, currents, SSH, mixed layer depth.
#    SURFACE ONLY -- without this the download is all 50 levels (huge).
DEPTH=(-z 0.494025 -Z 0.494025)
run "physics-glorys" cmems_mod_glo_phy_my_0.083deg_P1D-m \
    phy_glorys.nc thetao so uo vo zos mlotst

# 4. Wind. NOTE: the 0.25deg variant of this product STOPS in 2009; only the
#    0.125deg one reaches the modern era (2007-01-11 -> 2026-05-21). Hourly.
DEPTH=()
run "wind-0125" cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H \
    wind_0125.nc eastward_wind northward_wind

echo
echo "=== done. contents:"
ls -la "$OUT"
