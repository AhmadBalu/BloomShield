#!/usr/bin/env python3
"""Build the BloomShield feature-schema artefacts: workbook, MySQL DDL, CSV templates.

WHY THIS SHAPE
--------------
The schema is designed from what this project MEASURED, not from what is collectable. Three findings
drive every decision:

  1. ONE ROW PER (site_id, obs_date). A daily grid, always. Never let a source's cadence dictate the
     table shape - cadence is the binding constraint (REPHY's median gap is 14 days, and a 7-day
     warning cannot come from a 14-day series). Slow sources leave NULLs and a quality flag.
  2. STORE RAW OBSERVATIONS, DERIVE FEATURES IN CODE. Derived columns that a human maintains rot and
     silently drift from the recipe (this project already lost a model to exactly that). The
     `derived_features` sheet is a specification for code, not a set of columns to fill in.
  3. TAG EVERY COLUMN WITH WHAT IT MEASURABLY BOUGHT. STRONG / WEAK / CONTEXT / MOVEMENT /
     GROUND TRUTH. Most of what is collectable measured at or below zero; the schema says so
     out loud so nobody builds a pipeline around satellite chlorophyll again.

Outputs:
  docs/data/BloomShield_Feature_Schema.xlsx
  docs/data/schema.sql
  docs/data/templates/*.csv
Run: python3 data/scripts/build_feature_schema.py
"""
from __future__ import annotations

import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "docs" / "data"
TPL = OUT / "templates"

HDR = PatternFill("solid", fgColor="0D1C2B")
HDR_F = Font(color="EAF4FC", bold=True, size=10)
TITLE_F = Font(color="1F3B52", bold=True, size=13)
CELL_F = Font(size=9.5)
WRAP = Alignment(wrap_text=True, vertical="top")

P_STRONG = PatternFill("solid", fgColor="D6F5E3")
P_WEAK = PatternFill("solid", fgColor="FFF3D6")
P_CTX = PatternFill("solid", fgColor="F2F2F2")
P_MOVE = PatternFill("solid", fgColor="DCEBFA")
P_GT = PatternFill("solid", fgColor="FBE0DC")
P_REQ = PatternFill("solid", fgColor="EDE3F7")
PRIO_FILL = {"STRONG": P_STRONG, "WEAK": P_WEAK, "CONTEXT": P_CTX, "MOVEMENT": P_MOVE,
             "GROUND TRUTH": P_GT, "REQUIRED": P_REQ}

# ---------------------------------------------------------------- the dictionary
# (table, column, sql type, unit, source, cadence, priority, note)
D = [
 ("sites", "site_id", "VARCHAR(24) PK", "-", "you", "once", "REQUIRED", "Stable key. Used by every other table."),
 ("sites", "site_name", "VARCHAR(120)", "-", "you", "once", "REQUIRED", "Human label."),
 ("sites", "country", "VARCHAR(60)", "-", "you", "once", "REQUIRED", "-"),
 ("sites", "lat", "DECIMAL(9,6)", "deg", "you", "once", "REQUIRED", "Observation point (pier/buoy)."),
 ("sites", "lon", "DECIMAL(9,6)", "deg", "you", "once", "REQUIRED", "-"),
 ("sites", "intake_lat", "DECIMAL(9,6)", "deg", "plant", "once", "REQUIRED", "The intake is the point that matters; the record may be km away."),
 ("sites", "intake_lon", "DECIMAL(9,6)", "deg", "plant", "once", "REQUIRED", "-"),
 ("sites", "coast_alongshore_deg", "DECIMAL(6,2)", "deg", "derive", "once", "STRONG", "Bearing of the coastline. REQUIRED to decompose wind into alongshore/onshore - wind speed alone measured as a non-feature."),
 ("sites", "coast_onshore_deg", "DECIMAL(6,2)", "deg", "derive", "once", "STRONG", "Landward normal = alongshore + 90 deg."),
 ("sites", "plant_name", "VARCHAR(160)", "-", "plant", "once", "REQUIRED", "-"),
 ("sites", "plant_capacity_m3_day", "INT", "m3/day", "plant", "once", "REQUIRED", "Scales the cost-loss ratio, hence the alert threshold."),
 ("sites", "tz", "VARCHAR(40)", "-", "you", "once", "REQUIRED", "Local timezone. Store all dates as UTC + a local date column."),
 ("sites", "record_start", "DATE", "-", "you", "once", "REQUIRED", "-"),
 ("sites", "record_end", "DATE", "-", "you", "once", "REQUIRED", "-"),

 ("daily_insitu", "site_id", "VARCHAR(24) FK", "-", "you", "daily", "REQUIRED", "Join key. THE SPINE TABLE."),
 ("daily_insitu", "obs_date", "DATE", "-", "you", "daily", "REQUIRED", "One row per site per day, always - gaps are NULL rows, never missing rows."),
 ("daily_insitu", "chl_ugL", "DECIMAL(8,3)", "ug/L", "fluorometer/grab", "daily if sensor", "STRONG", "The workhorse variable. Measured: the site's own record carries nearly all the signal."),
 ("daily_insitu", "chl_source", "VARCHAR(20)", "-", "you", "daily", "REQUIRED", "fluorometer | grab | lab. A grab series is weekly - it cannot support a 7-day warning."),
 ("daily_insitu", "turb_NTU", "DECIMAL(8,3)", "NTU", "plant", "daily", "STRONG", "Already logged at every SWRO plant. Fouling-relevant and free to obtain - the cheapest real gain."),
 ("daily_insitu", "temp_C", "DECIMAL(6,2)", "degC", "sensor/grab", "daily", "STRONG", "Measured as a real contributor in the champion (temp, temp_drop7)."),
 ("daily_insitu", "sal_PSU", "DECIMAL(6,2)", "PSU", "sensor/grab", "daily", "WEAK", "Freshwater-input proxy; tested, small."),
 ("daily_insitu", "do_mgL", "DECIMAL(6,2)", "mg/L", "sensor", "daily", "WEAK", "Tested; did not move the model."),
 ("daily_insitu", "ph", "DECIMAL(5,2)", "pH", "sensor", "daily", "WEAK", "Tested; did not move the model."),
 ("daily_insitu", "sdi15", "DECIMAL(6,2)", "-", "plant", "daily", "STRONG", "Silt Density Index - the plant's own fouling metric. Free, already logged, and directly the thing being predicted."),
 ("daily_insitu", "n_samples", "INT", "-", "you", "daily", "REQUIRED", "How many readings were averaged. Cadence transparency."),
 ("daily_insitu", "qc_flag", "VARCHAR(12)", "-", "you", "daily", "REQUIRED", "ok | suspect | missing. Never silently drop."),
 ("daily_insitu", "notes", "TEXT", "-", "you", "daily", "REQUIRED", "Free text: sensor cleaning, outage, calibration."),

 ("lab_species", "site_id", "VARCHAR(24) FK", "-", "you", "per sample", "REQUIRED", "-"),
 ("lab_species", "sample_date", "DATE", "-", "lab", "per sample", "REQUIRED", "-"),
 ("lab_species", "sample_time", "TIME", "-", "lab", "per sample", "REQUIRED", "-"),
 ("lab_species", "species", "VARCHAR(80)", "-", "lab", "per sample", "GROUND TRUTH", "Genus/species. THE LABEL. Species-level counts are the label type where feature engineering paid (Tampa +0.040 AUC)."),
 ("lab_species", "cells_per_L", "DECIMAL(14,2)", "cells/L", "lab", "per sample", "GROUND TRUTH", "Bloom threshold in Florida: >=1e5 = high, >=1e6 = very high."),
 ("lab_species", "method", "VARCHAR(40)", "-", "lab", "per sample", "REQUIRED", "Utermohl | IFCB | imaging. Method changes comparability."),
 ("lab_species", "depth_m", "DECIMAL(5,2)", "m", "lab", "per sample", "REQUIRED", "Surface grab vs integrated sample are different measurements."),
 ("lab_species", "lab", "VARCHAR(80)", "-", "lab", "per sample", "REQUIRED", "Which laboratory; inter-lab bias is real."),
 ("lab_species", "qc_flag", "VARCHAR(12)", "-", "you", "per sample", "REQUIRED", "-"),

 ("satellite_daily", "site_id", "VARCHAR(24) FK", "-", "you", "daily", "REQUIRED", "-"),
 ("satellite_daily", "obs_date", "DATE", "-", "you", "daily", "REQUIRED", "-"),
 ("satellite_daily", "sensor", "VARCHAR(24)", "-", "CMEMS/NASA", "daily", "REQUIRED", "olci | modis | viirs | pace."),
 ("satellite_daily", "box_radius_km", "DECIMAL(6,2)", "km", "you", "daily", "REQUIRED", "Record it: the statistic is meaningless without the box."),
 ("satellite_daily", "chl_box_mean_ugL", "DECIMAL(8,3)", "ug/L", "CMEMS", "daily", "CONTEXT", "MEASURED: adding this to the in-situ model gave +0.001 AUC. Context, not detection."),
 ("satellite_daily", "chl_box_max_ugL", "DECIMAL(8,3)", "ug/L", "CMEMS", "daily", "CONTEXT", "Measured 0.607 AUC alone for same-day detection."),
 ("satellite_daily", "chl_valid_frac", "DECIMAL(4,3)", "0-1", "CMEMS", "daily", "REQUIRED", "CRITICAL. Measured: only 21% of box pixels carry data on an average day. A statistic without this is uninterpretable."),
 ("satellite_daily", "water_type", "VARCHAR(10)", "-", "you", "daily", "REQUIRED", "case1 | case2. Case-2 turbid water is where ocean colour is least reliable - Tampa Bay is case-2."),
 ("satellite_daily", "kd490", "DECIMAL(7,4)", "1/m", "CMEMS", "daily", "CONTEXT", "Turbidity/diffuse attenuation."),
 ("satellite_daily", "spm_gm3", "DECIMAL(8,3)", "g/m3", "CMEMS", "daily", "CONTEXT", "Suspended particulate matter."),
 ("satellite_daily", "sst_sat_C", "DECIMAL(6,2)", "degC", "CMEMS", "daily", "CONTEXT", "Fills temp where no in-situ sensor exists."),
 ("satellite_daily", "patch_present", "TINYINT", "0/1", "derive", "daily", "MOVEMENT", "Is there a surface expression at all? This is satellite's ONE legitimate role."),
 ("satellite_daily", "patch_area_km2", "DECIMAL(10,2)", "km2", "derive", "daily", "MOVEMENT", "Initial condition for a drift run."),
 ("satellite_daily", "patch_lat", "DECIMAL(9,6)", "deg", "derive", "daily", "MOVEMENT", "Patch centroid."),
 ("satellite_daily", "patch_lon", "DECIMAL(9,6)", "deg", "derive", "daily", "MOVEMENT", "-"),
 ("satellite_daily", "patch_dist_intake_km", "DECIMAL(8,2)", "km", "derive", "daily", "MOVEMENT", "Distance from patch centroid to intake."),
 ("satellite_daily", "patch_bearing_deg", "DECIMAL(6,2)", "deg", "derive", "daily", "MOVEMENT", "Bearing to intake; with currents this is the whole movement question."),

 ("physics_daily", "site_id", "VARCHAR(24) FK", "-", "you", "daily", "REQUIRED", "-"),
 ("physics_daily", "obs_date", "DATE", "-", "you", "daily", "REQUIRED", "-"),
 ("physics_daily", "cur_u_ms", "DECIMAL(7,4)", "m/s", "CMEMS", "daily", "MOVEMENT", "Depth 0.494025 m. CONSUME this model, do not build one."),
 ("physics_daily", "cur_v_ms", "DECIMAL(7,4)", "m/s", "CMEMS", "daily", "MOVEMENT", "-"),
 ("physics_daily", "wind_u_ms", "DECIMAL(7,3)", "m/s", "CMEMS", "hourly->daily", "WEAK", "Store HOURLY if you can; a daily mean destroys the synoptic signal."),
 ("physics_daily", "wind_v_ms", "DECIMAL(7,3)", "m/s", "CMEMS", "hourly->daily", "WEAK", "-"),
 ("physics_daily", "wind_speed_ms", "DECIMAL(7,3)", "m/s", "CMEMS", "daily", "CONTEXT", "MEASURED: monthly mean wind SPEED as a feature scored -0.019. It is an error, not a feature."),
 ("physics_daily", "zos_m", "DECIMAL(7,4)", "m", "CMEMS", "daily", "CONTEXT", "Sea surface height; weak but occasionally informative (ssh_d7 +0.0049)."),
 ("physics_daily", "mld_m", "DECIMAL(7,3)", "m", "CMEMS", "daily", "CONTEXT", "Mixed-layer depth - stratification proxy."),
 ("physics_daily", "tide_m", "DECIMAL(6,3)", "m", "TPXO/FES", "hourly->daily", "MOVEMENT", "Tidal flushing matters in the shallow Gulf; tide-dominated regime."),
 ("physics_daily", "river_q_m3s", "DECIMAL(12,3)", "m3/s", "USGS/national", "daily", "WEAK", "Nutrient/runoff driver. Tested: -0.021 AUC at Tampa. Collect it; do not expect it to carry the model."),

 ("plant_ops", "site_id", "VARCHAR(24) FK", "-", "you", "daily", "REQUIRED", "THE PLANT'S OWN RECORD - no new hardware, and the ground truth for the action layer."),
 ("plant_ops", "obs_date", "DATE", "-", "plant", "daily", "REQUIRED", "-"),
 ("plant_ops", "intake_turb_NTU", "DECIMAL(8,3)", "NTU", "plant", "daily", "GROUND TRUTH", "Already logged everywhere. Ask for this first."),
 ("plant_ops", "sdi15", "DECIMAL(6,2)", "-", "plant", "daily", "GROUND TRUTH", "-"),
 ("plant_ops", "cip_event", "TINYINT", "0/1", "plant", "event", "GROUND TRUTH", "Cleaning-in-place. The realised cost the model is meant to avoid."),
 ("plant_ops", "coag_dose_mgL", "DECIMAL(7,3)", "mg/L", "plant", "daily", "GROUND TRUTH", "Chemical response - the action the plant actually took."),
 ("plant_ops", "antiscalant_dose_mgL", "DECIMAL(7,3)", "mg/L", "plant", "daily", "GROUND TRUTH", "-"),
 ("plant_ops", "production_m3", "DECIMAL(12,2)", "m3", "plant", "daily", "GROUND TRUTH", "Lost production = the loss being avoided."),
 ("plant_ops", "downtime_h", "DECIMAL(6,2)", "h", "plant", "daily", "GROUND TRUTH", "-"),
 ("plant_ops", "mem_replacements", "INT", "-", "plant", "event", "GROUND TRUTH", "Membrane replacement events."),
 ("plant_ops", "notes", "TEXT", "-", "plant", "daily", "REQUIRED", "-"),

 ("p90_lookup", "site_id", "VARCHAR(24) FK", "-", "derive", "once/refit", "REQUIRED", "NEVER pool this across sites."),
 ("p90_lookup", "month", "TINYINT", "1-12", "derive", "once/refit", "REQUIRED", "-"),
 ("p90_lookup", "p50_chl", "DECIMAL(8,3)", "ug/L", "derive", "once/refit", "REQUIRED", "Site-relative baseline."),
 ("p90_lookup", "p90_chl", "DECIMAL(8,3)", "ug/L", "derive", "once/refit", "STRONG", "The bloom threshold. MEASURED: pooling Newport (p90 16.1) with Santa Monica (49.3) moved the holdout from 78 to 96 positives and the baseline AUC from 0.8987 to 0.8360. Labelling is a modelling decision."),
 ("p90_lookup", "computed_from", "VARCHAR(80)", "-", "derive", "once/refit", "REQUIRED", "Which date range - must be TRAIN ONLY, never including the evaluation period."),
 ("p90_lookup", "n_obs", "INT", "-", "derive", "once/refit", "REQUIRED", "Thresholds from few observations are noise."),
]

DERIVED = [
 ("lags", "chl_lag{1,2,3,5,7,14,30,60}", "chl.shift(k)", "daily_insitu.chl_ugL", "STRONG", "The champion's core. Every lag must be shifted so the decision uses only data up to yesterday."),
 ("rolling", "chl_mean{7,30,90}", "chl.shift(1).rolling(w).mean()", "daily_insitu.chl_ugL", "STRONG", "-"),
 ("rolling", "chl_max{7,30,90,180,365}", "chl.shift(1).rolling(w).max()", "daily_insitu.chl_ugL", "STRONG", "PEAK MEMORY is the single strongest measured family: b_max90 permutation importance +0.0547."),
 ("zscore", "chl_z{30,90,365}", "(chl - rolling_mean)/(rolling_std)", "daily_insitu.chl_ugL", "STRONG", "b_z30 +0.0292 - second strongest."),
 ("memory", "days_since_bloom", "days since chl last exceeded the site-month p90", "daily_insitu.chl_ugL, p90_lookup", "STRONG", "Shifted by 1 day."),
 ("memory", "bloom_days90", "count of bloom days in the last 90", "daily_insitu.chl_ugL, p90_lookup", "STRONG", "-"),
 ("shape", "chl_decline30", "rolling_max30 - chl", "daily_insitu.chl_ugL", "STRONG", "Decline-from-peak."),
 ("shape", "chl_accel", "(chl_lag1-chl_lag8) - (chl_lag8-chl_lag15)", "daily_insitu.chl_ugL", "STRONG", "Acceleration."),
 ("shape", "chl_std{30,90}", "rolling std", "daily_insitu.chl_ugL", "WEAK", "Volatility."),
 ("seasonal", "bloom_margin", "chl - p90_lookup.p90_chl[month]", "daily_insitu.chl_ugL, p90_lookup", "STRONG", "The label's own yardstick, usable as a feature."),
 ("seasonal", "chl_anom_seas", "chl - monthly mean", "daily_insitu.chl_ugL", "WEAK", "MEASURED LEAK: if the monthly mean is computed over the WHOLE series it leaks the holdout into the feature. Compute from TRAIN ONLY."),
 ("seasonal", "doy_sin / doy_cos", "sin/cos(2*pi*dayofyear/365.25)", "obs_date", "WEAK", "Seasonality; keep both."),
 ("thermal", "temp, temp_drop7", "temp.shift(1), temp.shift(1)-temp.shift(8)", "daily_insitu.temp_C", "STRONG", "Both in the shipped champion."),
 ("wind", "tau_mag", "rho_air * Cd * |U| * |U|", "physics_daily.wind_u/v", "WEAK", "STRESS, not speed. rho_air=1.22, Cd=1.3e-3."),
 ("wind", "tau_alongshore_eq", "-tau . alongshore_unit", "physics_daily.wind_u/v, sites.coast_alongshore_deg", "WEAK", "Equatorward component. Needs the coastline bearing from `sites`."),
 ("wind", "ekman_offshore", "tau_alongshore_eq / (rho_w * f)", "physics_daily.wind_u/v, sites.lat", "WEAK", "Bakun cross-shore Ekman transport. f = 2*Omega*sin(lat)."),
 ("wind", "ekman_cum{3,7,14,30}", "rolling sum of ekman_offshore", "derived", "WEAK", "MEASURED: blooms integrate forcing over days. Cumulative upwelling correlates with onset at rho +0.089, peaking at a 14-day lag - correctly signed, weak, and only visible at daily cadence."),
 ("river", "q_cum{7,14,30,90}, q_lag{1,3,7,14}", "rolling sums and lags of log1p(Q)", "physics_daily.river_q_m3s", "WEAK", "Tested at -0.021; collect, do not rely."),
]

RULES = [
 ("1", "One row per (site_id, obs_date). Always a daily grid.",
  "A 14-day series cannot produce a 7-day warning. Let slow sources leave NULLs + a qc_flag; never let cadence reshape the table."),
 ("2", "Store RAW observations; derive features in code with a versioned recipe.",
  "Hand-maintained derived columns drift from the recipe silently. This project already lost a model to exactly that, which is why train_champion.py exists."),
 ("3", "Every feature column is tagged with what it measurably bought.",
  "STRONG / WEAK / CONTEXT / MOVEMENT / GROUND TRUTH. Most collectable data measured at or below zero - the tag stops the next person building on satellite chlorophyll."),
 ("4", "NEVER pool the bloom threshold across sites.",
  "Newport p90 16.1 vs Santa Monica 49.3: pooling them moved the holdout from 78 to 96 positives and the baseline AUC from 0.8987 to 0.8360. Keep p90_lookup per site AND per month."),
 ("5", "Store the coastline bearing per site.",
  "Wind only became a correct-signed feature when decomposed into alongshore stress (Bakun). Raw speed measured -0.019 - it is an error, not a feature."),
 ("6", "Record the cadence and the box radius next to every statistic.",
  "A satellite box mean without valid_frac is uninterpretable (21% of pixels valid on an average day). A statistic without its sampling interval cannot be judged."),
 ("7", "All thresholds and normalisers must be computed from TRAIN data only.",
  "A monthly mean over the whole series leaks the holdout into a holdout feature. That leak was found in this project's own code."),
]

READ_ME = [
 ("BloomShield - feature schema for a HAB early-warning database", "title"),
 ("", ""),
 ("What this is: the table and column specification for collecting bloom data at a desalination plant, designed from what this project MEASURED rather than from what is collectable.", ""),
 ("", ""),
 ("Design rules", "head"),
 ("Read the `Rules` sheet first - the seven rules explain every column decision.", ""),
 ("", ""),
 ("Sheets", "head"),
 ("Rules              - the seven design rules and why each exists", ""),
 ("Feature_Dictionary - every table and column: type, unit, source, cadence, and what it measurably bought", ""),
 ("derived_features   - the feature recipe (computed in code, NOT columns to fill in)", ""),
 ("sites / daily_insitu / lab_species / satellite_daily / physics_daily / plant_ops / p90_lookup  - one template sheet per table, with example rows", ""),
 ("", ""),
 ("Priority tags", "head"),
 ("STRONG       - measured to carry signal. Build the model on these.", ""),
 ("WEAK         - measured small but correctly signed. Include, do not depend on.", ""),
 ("CONTEXT      - measured at or below zero for onset. Useful only for maps/patch tracking.", ""),
 ("MOVEMENT     - needed only for the drift/trajectory product, not for onset risk.", ""),
 ("GROUND TRUTH - labels, or the plant's own record: needed to train and to validate.", ""),
 ("REQUIRED     - metadata and quality columns. Not optional.", ""),
 ("", ""),
 ("The one-line version", "head"),
 ("Ask the plant for what it ALREADY logs (turbidity, SDI) - no new hardware. Then add a daily species-level sensor. Do not add a bigger model: cadence and label type set the ceiling, not architecture.", ""),
]

# example rows per template sheet
EX = {
 "sites": [["newport", "Newport Beach Pier", "USA", 33.6033, -117.9283, 33.1300, -117.3300, 320.0, 50.0, "Carlsbad SWRO", 189270, "America/Los_Angeles", "2013-01-24", "2026-08-11"],
           ["tampa_bay", "Tampa Bay (FWC network)", "USA", 27.7600, -82.6300, 27.7953, -82.4034, 340.0, 70.0, "Tampa Bay Seawater Desal", 94635, "America/New_York", "2015-01-05", "2026-09-30"]],
 "daily_insitu": [["newport", "2026-03-10", 35.6, "fluorometer", 4.2, 16.8, 33.4, 7.1, 8.05, 2.9, 1, "ok", "post-storm"],
                  ["tampa_bay", "2026-01-14", 12.4, "grab", 9.8, 21.2, 34.1, "", "", 5.4, 3, "ok", "weekly grab only"]],
 "lab_species": [["tampa_bay", "2026-01-14", "09:20:00", "Karenia brevis", 145000.0, "Utermohl", 0.5, "FWC", "ok"],
                 ["newport", "2026-03-10", "08:00:00", "Pseudo-nitzschia", 22000.0, "Utermohl", 0.5, "SCCOOS", "ok"]],
 "satellite_daily": [["tampa_bay", "2026-01-14", "olci", 10.0, 8.1, 22.4, 0.21, "case2", 0.68, 12.4, 20.9, 1, 1840.0, 27.42, -83.10, 74.2, 118.0],
                     ["newport", "2026-03-10", "modis", 10.0, 3.4, 9.8, 0.62, "case1", 0.11, 1.8, 16.4, 1, 320.0, 33.42, -118.10, 26.4, 205.0]],
 "physics_daily": [["tampa_bay", "2026-01-14", -0.012, 0.006, -3.4, 5.1, 0.012, 28.4, 0.31, 4.2],
                    ["newport", "2026-03-10", 0.021, -0.008, 2.1, -4.6, -0.004, 41.2, 1.12, 0.9]],
 "plant_ops": [["tampa_bay", "2026-01-14", 9.8, 5.4, 1, 18.0, 2.1, 88000.0, 4.0, 0, "CIP due to intake turbidity"],
               ["newport", "2026-03-10", 4.2, 2.9, 0, 11.0, 1.8, 182000.0, 0.0, 0, "normal"]],
 "p90_lookup": [["newport", 3, 1.9, 16.06, "2013-01-24..2024-08-11 (train only)", 62],
                ["santamonica", 3, 2.4, 49.29, "2005-06-16..2024-08-11 (train only)", 84]],
}


def sheet(wb, name, header, rows, widths, first=False, prio_col=None):
    ws = wb.active if first else wb.create_sheet()
    ws.title = name[:31]
    ws.append(header)
    for c in range(1, len(header) + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = HDR; cell.font = HDR_F
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 26
    for r in rows:
        ws.append(list(r))
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=len(header)):
        for cell in row:
            cell.font = CELL_F
            cell.alignment = WRAP
    if prio_col:
        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=prio_col, max_col=prio_col):
            for cell in row:
                f = PRIO_FILL.get(str(cell.value).strip())
                if f:
                    cell.fill = f
    ws.freeze_panes = "A2"
    if ws.max_row > 1:
        ws.auto_filter.ref = f"A1:{get_column_letter(len(header))}{ws.max_row}"
    return ws


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    TPL.mkdir(parents=True, exist_ok=True)
    wb = Workbook()

    ws = wb.active; ws.title = "README"
    r = 1
    for txt, kind in READ_ME:
        c = ws.cell(row=r, column=1, value=txt)
        if kind == "title":
            c.font = TITLE_F
        elif kind == "head":
            c.font = Font(bold=True, size=10.5, color="1F3B52")
        else:
            c.font = CELL_F
        c.alignment = WRAP
        r += 1
    ws.column_dimensions["A"].width = 150

    sheet(wb, "Rules", ["#", "Rule", "Why it exists (measured)"], RULES, [6, 62, 105], first=False)
    sheet(wb, "Feature_Dictionary",
          ["table", "column", "type", "unit", "source", "cadence", "priority", "why / what it bought"],
          D, [18, 26, 20, 12, 18, 18, 14, 96], first=False, prio_col=7)
    sheet(wb, "derived_features",
          ["family", "feature", "formula", "needs", "value", "note"],
          DERIVED, [12, 34, 44, 40, 12, 92], first=False, prio_col=5)

    for tname, cols, widths in (
        ("sites", [d[1] for d in D if d[0] == "sites"], [14, 26, 12, 11, 12, 11, 12, 20, 18, 24, 16, 18, 12, 12]),
        ("daily_insitu", [d[1] for d in D if d[0] == "daily_insitu"], [14, 12, 12, 13, 11, 10, 10, 10, 8, 8, 10, 11, 26]),
        ("lab_species", [d[1] for d in D if d[0] == "lab_species"], [14, 12, 11, 24, 15, 13, 9, 18, 10]),
        ("satellite_daily", [d[1] for d in D if d[0] == "satellite_daily"],
         [14, 12, 10, 12, 15, 15, 13, 11, 10, 12, 12, 12, 13, 13, 11, 11, 14, 13]),
        ("physics_daily", [d[1] for d in D if d[0] == "physics_daily"], [14, 12, 11, 11, 11, 11, 12, 10, 10, 10, 12]),
        ("plant_ops", [d[1] for d in D if d[0] == "plant_ops"], [14, 12, 14, 9, 10, 12, 14, 14, 13, 10, 15, 26]),
        ("p90_lookup", [d[1] for d in D if d[0] == "p90_lookup"], [14, 8, 11, 11, 40, 8]),
    ):
        sheet(wb, tname, cols, EX.get(tname, []), widths, first=False)

    xlsx = OUT / "BloomShield_Feature_Schema.xlsx"
    wb.save(xlsx)

    # CSV templates: header only + the example rows
    for tname, cols in (("sites", [d[1] for d in D if d[0] == "sites"]),
                        ("daily_insitu", [d[1] for d in D if d[0] == "daily_insitu"]),
                        ("lab_species", [d[1] for d in D if d[0] == "lab_species"]),
                        ("satellite_daily", [d[1] for d in D if d[0] == "satellite_daily"]),
                        ("physics_daily", [d[1] for d in D if d[0] == "physics_daily"]),
                        ("plant_ops", [d[1] for d in D if d[0] == "plant_ops"]),
                        ("p90_lookup", [d[1] for d in D if d[0] == "p90_lookup"])):
        with open(TPL / f"{tname}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(cols); w.writerows(EX.get(tname, []))

    # MySQL DDL
    sql = ["-- BloomShield feature schema (MySQL 8) - generated by data/scripts/build_feature_schema.py",
           "-- Design: one row per (site_id, obs_date). Store RAW; derive features in code.",
           "-- Priority tags are documented in docs/data/BloomShield_Feature_Schema.xlsx (Feature_Dictionary).",
           "SET NAMES utf8mb4;", ""]
    # group columns per table so no CREATE TABLE ends in a trailing comma
    tables: dict[str, list[tuple[str, str]]] = {}
    for tbl, col, typ, unit, src, cad, prio, note in D:
        tables.setdefault(tbl, []).append((col, typ))
    for tbl, cols in tables.items():
        sql.append(f"CREATE TABLE IF NOT EXISTS {tbl} (")
        lines = []
        for col, typ in cols:
            t = typ.replace(" PK", "").replace(" FK", "")
            line = f"  {col} {t}"
            if "PK" in typ:
                line += " PRIMARY KEY"
            lines.append(line)
        sql.append(",\n".join(lines))
        sql.append(");\n")
    sql.append("""-- Composite keys and indexes that matter for a time-series feature store:
ALTER TABLE daily_insitu    ADD PRIMARY KEY (site_id, obs_date), ADD KEY ix_insitu_date (obs_date);
ALTER TABLE satellite_daily ADD PRIMARY KEY (site_id, obs_date), ADD KEY ix_sat_date (obs_date);
ALTER TABLE physics_daily   ADD PRIMARY KEY (site_id, obs_date), ADD KEY ix_phys_date (obs_date);
ALTER TABLE plant_ops       ADD PRIMARY KEY (site_id, obs_date), ADD KEY ix_ops_date (obs_date);
ALTER TABLE lab_species     ADD PRIMARY KEY (site_id, sample_date, sample_time, species, depth_m);
ALTER TABLE p90_lookup      ADD PRIMARY KEY (site_id, month);

-- Cadence is a first-class fact, not an afterthought: a 14-day series cannot produce a 7-day warning.
CREATE OR REPLACE VIEW v_cadence AS
SELECT site_id,
       COUNT(*)                                                   AS n_days,
       DATEDIFF(MAX(obs_date), MIN(obs_date)) / NULLIF(COUNT(*), 0) AS mean_gap_days,
       SUM(CASE WHEN chl_ugL IS NOT NULL THEN 1 ELSE 0 END)        AS chl_days
FROM daily_insitu GROUP BY site_id;

-- The label, per site and month, computed from TRAIN data only. NEVER pool across sites:
-- Newport p90 16.1 vs Santa Monica 49.3 moved the holdout from 78 to 96 positives.
CREATE OR REPLACE VIEW v_bloom_day AS
SELECT i.site_id, i.obs_date, i.chl_ugL, p.p90_chl,
       (i.chl_ugL > p.p90_chl) AS is_bloom
FROM daily_insitu i
JOIN p90_lookup p ON p.site_id = i.site_id AND p.month = MONTH(i.obs_date);
""")
    (OUT / "schema.sql").write_text("\n".join(sql), encoding="utf-8")

    print(f"wrote {xlsx}")
    print(f"wrote {OUT/'schema.sql'}")
    print(f"wrote {len(list(TPL.glob('*.csv')))} CSV templates in {TPL}")
    print(f"dictionary rows: {len(D)} | derived features: {len(DERIVED)} | rules: {len(RULES)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
