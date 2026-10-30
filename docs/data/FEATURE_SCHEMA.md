# BloomShield — feature schema (what to collect, and what it measured)

**Artifacts (all regenerable from `data/scripts/build_feature_schema.py`):**
- `docs/data/BloomShield_Feature_Schema.xlsx` — 11 sheets: README, Rules, **Feature_Dictionary (81 columns)**, derived_features (18), and one template sheet per table with example rows
- `docs/data/schema.sql` — MySQL 8 DDL (7 tables, composite keys, 2 views)
- `docs/data/templates/*.csv` — 7 CSV templates, headers + example rows

The workbook's `Feature_Dictionary` is the authoritative list. This file is the short version.

---

## The seven design rules

1. **One row per (site_id, obs_date) — always a daily grid.** A 14-day series cannot produce a 7-day
   warning. Let slow sources leave NULLs plus a `qc_flag`; never let a source's cadence reshape the
   table.
2. **Store raw observations; derive features in code with a versioned recipe.** Hand-maintained
   derived columns drift from the recipe silently — this project already lost a model to exactly
   that, which is why `train_champion.py` exists.
3. **Tag every column with what it measurably bought.** STRONG / WEAK / CONTEXT / MOVEMENT /
   GROUND TRUTH / REQUIRED.
4. **Never pool the bloom threshold across sites.** Keep `p90_lookup` per site *and* per month.
5. **Store the coastline bearing per site.** Wind only becomes a correctly-signed feature after
   decomposition into alongshore stress.
6. **Record cadence and box radius next to every statistic.**
7. **All thresholds and normalisers come from TRAIN data only.**

---

## Priority tags — what actually earned its place

**STRONG — build the model on these**
- The site's own daily record: `chl_ugL`, `turb_NTU`, `temp_C`, `sdi15`
  *(measured: the site's own record carries nearly all the signal; permutation importance
  `b_max90` +0.0547, `b_z30` +0.0292, `b_log_last` +0.0129)*
- Derived memory statistics: peak memory 7/30/90/180/365, multi-scale z-scores, `days_since_bloom`,
  `decline30`, `accel`, `bloom_margin`
- `p90_lookup.p90_chl` — the label's threshold, per site per month

**WEAK — include, do not depend on**
- Alongshore wind stress → Bakun Ekman transport → cumulative 3/7/14/30 d
  *(measured +0.0091 AUC at daily resolution; ρ +0.089 at a 14-day lag — correctly signed, weak,
  invisible at weekly cadence)*
- `sal_PSU`, `do_mgL`, `ph`, `river_q_m3s` *(tested; −0.021 for river discharge)*

**CONTEXT — measured at or below zero for onset; use only for maps and patch tracking**
- `chl_box_mean_ugL` (+0.001), `chl_box_max_ugL`, `kd490`, `spm_gm3`, `sst_sat_C`
- `wind_speed_ms` — **−0.019. Raw wind speed is an error, not a feature**

**MOVEMENT — needed only for the drift product, never for onset risk**
- `cur_u_ms`, `cur_v_ms`, `tide_m`, `patch_*` (mask area, centroid, distance and bearing to intake)

**GROUND TRUTH — labels and the plant's own record**
- `lab_species.species` + `cells_per_L` — species counts are the label type where feature engineering
  paid (Tampa +0.040 AUC)
- `intake_turb_NTU`, `sdi15`, `cip_event`, `coag_dose_mgL`, `production_m3`
  *(if the plant's intake records expose these — to be confirmed in the SCADA audit; where they do, the data ask needs no new hardware)*

---

## Tables

| table | rows are… | key |
|---|---|---|
| `sites` | one per site | `site_id` |
| `daily_insitu` | one per site per day — **the spine** | `site_id, obs_date` |
| `lab_species` | one per sample per species | `site_id, sample_date, sample_time, species, depth_m` |
| `satellite_daily` | one per site per day | `site_id, obs_date` |
| `physics_daily` | one per site per day | `site_id, obs_date` |
| `plant_ops` | one per site per day | `site_id, obs_date` |
| `p90_lookup` | one per site per month | `site_id, month` |

Two views ship with the DDL: `v_cadence` (mean sampling gap and chlorophyll coverage per site — the
binding constraint, made visible) and `v_bloom_day` (the label, joined to the site's own threshold).

---

## The one-line version

**Ask the plant for what it already logs — turbidity, SDI, CIP — because that needs no new hardware.
Then add a daily species-level sensor. Do not add a bigger model: cadence and label type set the
ceiling, not architecture.**
