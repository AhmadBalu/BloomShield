#!/usr/bin/env bash
# Download the Tampa Bay (Florida) HAB feature matrix from Copernicus Marine.
#
# CASE STUDY #2 — a second desalination plant, and the first with a REAL
# species-level bloom LABEL instead of a chlorophyll percentile proxy:
#   Tampa Bay Seawater Desalination Plant (Apollo Beach, FL), co-located with
#   TECO's Big Bend Power Station; seawater intake is the Big Bend cooling canal
#   (up to 50 MGD) on the eastern shore of Tampa Bay.
#   Label source: FWC / FWRI Harmful Algal Bloom sampling — Karenia brevis cell
#   counts per litre, per station, per day (open ArcGIS REST, no key).
#
# Box (52 x 61 km) covers the label network: lon -82.75..-82.20, lat 27.50..28.05
# Sources mirror fetch_gulf_oman_cmems.sh so the two sites share a feature recipe:
#   ocean colour (chl + phytoplankton functional types), modelled BGC, physics.
#
# Usage: bash fetch_tampa_cmems.sh [START] [END]
set -u
source "$(dirname "$0")/cmems_env.sh" || exit 1

START="${1:-2015-01-01}"
END="${2:-2026-10-11}"
BOX=(-x -82.75 -X -82.20 -y 27.50 -Y 28.05)
OUT="/root/bloomshield Latest/data/raw/florida_tampa_hab"
mkdir -p "$OUT"

echo "=== Tampa Bay CMEMS fetch: $START -> $END"
echo "=== box: lon -82.75..-82.20  lat 27.50..28.05"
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

DEPTH=()   # surface-only products, no depth axis

# 1. Ocean colour 4 km multi-sensor: bulk chl + functional types.
#    DINO = dinophytes — the group that CONTAINS Karenia brevis, so this is the
#    most HAB-specific satellite signal available, and it is the reason this
#    product is used at both sites.
run "ocean-colour-4km" cmems_obs-oc_glo_bgc-plankton_my_l3-multi-4km_P1D \
    tb_oc_4km_multi.nc CHL CHL_uncertainty DINO DIATO HAPTO GREEN PICO NANO MICRO flags

# 2. Modelled BGC hindcast: gap-free chl + nutrients (no cloud holes).
# NOTE: this product's first level is 0.50576 m — '0.505' is out of bounds.
DEPTH=(-z 0.5057600140571594 -Z 0.5057600140571594)
run "bgc-hindcast" cmems_mod_glo_bgc_my_0.25deg_P1D-m \
    tb_bgc_025.nc chl no3 po4 o2 si

# 3. Physics reanalysis: SST, salinity, currents, SSH, mixed layer depth.
DEPTH=(-z 0.494025 -Z 0.494025)
run "physics-glorys" cmems_mod_glo_phy_my_0.083deg_P1D-m \
    tb_phy_glorys.nc thetao so uo vo zos mlotst

echo
echo "=== done. contents:"
ls -la "$OUT"
