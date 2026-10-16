#!/usr/bin/env python3
"""Tampa Bay case study #2 — first honest skill test.

Question: with a REAL species-level label (Karenia brevis cell counts, not a
chlorophyll percentile), does the BloomShield onset framing have skill on Tampa
Bay — and does the satellite contribution help or hurt?

Protocol mirrors the California PoC so the two are comparable:
  * strict time holdout — everything up to 2023-01-01 trains, everything after tests;
  * every threshold (operating point, count cutoffs) chosen on TRAIN only;
  * a persistence baseline is computed on the SAME holdout rows, because the null
    hypothesis is the number that matters (a model that cannot beat persistence is
    not a model);
  * noon lavation of the label: a bloom day is >= 1e5 K. brevis cells/L;
  * satellite features are lagged by >= 1 day (no same-day satellite in a forecast).

Run:  python3 data/scripts/tampa_case_study_model.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score, roc_auc_score

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "raw" / "florida_tampa_hab"
CUTOFF = pd.Timestamp("2023-01-01")
BLOOM = 1e5


def sat_daily(path: str, var: str, how: str = "mean") -> pd.Series:
    ds = xr.open_dataset(RAW / path)
    da = ds[var]
    v = da.values.reshape(da.shape[0], -1).astype("float64")
    with np.errstate(all="ignore"):
        prof = np.nanmean(v, axis=1) if how == "mean" else np.nanmax(v, axis=1)
    s = pd.Series(prof, index=pd.to_datetime(ds.time.values), name=f"{var}_{how}")
    return s[~s.index.duplicated(keep="first")]


def build() -> pd.DataFrame:
    lab = pd.read_csv(RAW / "tampa_daily_label.csv", parse_dates=["date"]).set_index("date")
    idx = pd.date_range(lab.index.min(), lab.index.max(), freq="D")
    df = pd.DataFrame(index=idx)

    # --- in-situ history (what a plant would actually have: its own intake record)
    obs = lab["max_count"].reindex(idx)
    last_obs = obs.ffill()
    df["log_last_count"] = np.log1p(last_obs.shift(1))
    df["days_since_sample"] = pd.Series(
        [np.nan if pd.isna(v) else 0 for v in obs], index=idx)
    df["days_since_sample"] = df["days_since_sample"].replace(0, np.nan).ffill().fillna(0)
    df["count_slope3"] = np.log1p(last_obs).diff().rolling(3).mean()

    # --- satellite (lagged: never same-day)
    for var, fn in (("CHL", "tb_oc_4km_multi.nc"), ("DINO", "tb_oc_4km_multi.nc"),
                    ("DIATO", "tb_oc_4km_multi.nc")):
        try:
            s = sat_daily(fn, var, "mean")
            for lag in (1, 2, 3, 7, 14):
                df[f"sat_{var}_lag{lag}"] = s.shift(lag).reindex(idx)
            df[f"sat_{var}_mean7"] = s.shift(1).rolling(7, min_periods=3).mean().reindex(idx)
            df[f"sat_{var}_mean30"] = s.shift(1).rolling(30, min_periods=8).mean().reindex(idx)
        except Exception as e:
            print(f"  satellite {var} skipped: {e}")
    try:
        sst = sat_daily("tb_phy_glorys.nc", "thetao", "mean")
        for lag in (1, 3, 7):
            df[f"sst_lag{lag}"] = sst.shift(lag).reindex(idx)
        df["sst_mean7"] = sst.shift(1).rolling(7, min_periods=3).mean().reindex(idx)
        df["sst_drop7"] = (sst.shift(1) - sst.shift(8)).reindex(idx)
    except Exception as e:
        print(f"  SST skipped: {e}")
    doy = idx.dayofyear
    df["doy_sin"] = np.sin(2 * np.pi * doy / 365.25)
    df["doy_cos"] = np.cos(2 * np.pi * doy / 365.25)

    df["y"] = lab["bloom"].reindex(idx)
    df["sampled"] = lab["max_count"].reindex(idx).notna().astype(int)
    return df


def main() -> int:
    df = build()
    feats = [c for c in df.columns if c not in ("y", "sampled")]
    use = df[(df["sampled"] == 1) & df["y"].notna()].copy()
    print(f"sampled days: {len(use)} | bloom days: {int(use['y'].sum())} ({use['y'].mean():.1%})")

    tr, te = use[use.index < CUTOFF], use[use.index >= CUTOFF]
    print(f"train: {len(tr)} days, {int(tr['y'].sum())} blooms | holdout: {len(te)} days, {int(te['y'].sum())} blooms")

    # ---- NULL HYPOTHESIS: persistence on the SAME holdout rows
    # score = the last observed count; threshold picked on TRAIN to match its bloom rate
    tr_score = tr["log_last_count"].fillna(0)
    te_score = te["log_last_count"].fillna(0)
    print(f"\npersistence  AUC {roc_auc_score(te['y'], te_score):.3f}"
          f" | PR-AUC {average_precision_score(te['y'], te_score):.3f}")

    def run(model_feats, label):
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                           max_iter=400, max_leaf_nodes=31,
                                           min_samples_leaf=40, random_state=0)
        Xtr = tr[model_feats].astype("float64"); Xte = te[model_feats].astype("float64")
        m.fit(Xtr, tr["y"])
        ptr = m.predict_proba(Xtr)[:, 1]; pte = m.predict_proba(Xte)[:, 1]
        # operating point chosen on TRAIN ONLY: the quantile matching the train bloom rate
        thr = float(np.quantile(ptr, 1 - tr["y"].mean()))
        alert = (pte >= thr).astype(int)
        print(f"\n{label}  ({len(model_feats)} features)")
        print(f"   AUC    {roc_auc_score(te['y'], pte):.3f}")
        print(f"   PR-AUC {average_precision_score(te['y'], pte):.3f}  (base rate {te['y'].mean():.1%})")
        print(f"   @train-matched threshold {thr:.3f}: precision {precision_score(te['y'], alert, zero_division=0):.1%}"
              f" | recall {recall_score(te['y'], alert, zero_division=0):.1%}")
        return pte

    insitu = [c for c in feats if not c.startswith(("sat_", "sst_"))]
    run(insitu, "in-situ history only")
    run([c for c in feats if not c.startswith("sat_DINO") and not c.startswith("sat_DIATO")],
        "in-situ + satellite CHL + SST")
    run(feats, "in-situ + full satellite set")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
