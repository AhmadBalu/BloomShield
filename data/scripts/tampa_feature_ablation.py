#!/usr/bin/env python3
"""Feature ablation at Tampa Bay: which added data sources actually help, on a REAL bloom label?

Why this test bed: Tampa Bay is the only site in the project with (a) a real species label —
FWC/FWRI *Karenia brevis* cell counts — and (b) a full stack of candidate features already on disk:
satellite ocean colour with phytoplankton functional types, CMEMS biogeochemistry (nutrients),
GLORYS physics (SST, salinity, currents, SSH, mixed-layer depth), a higher-resolution current file,
10 m wind, and the in-situ record itself.

Protocol (two views, because 29 holdout positives cannot resolve small feature gains):
  1. BLOCKED TIME CV — 5 contiguous blocks, train on 4 / test on 1, pooled out-of-fold
     predictions. More positives => enough power to COMPARE feature sets.
  2. FROZEN HOLDOUT — train <= 2022-12-31, test 2023+. The clean test, reported for confirmation.

Every group is added ON TOP of the in-situ baseline, and every result is reported against the
persistence null computed on the same rows. A feature group earns its place only if its ΔAUC
bootstrap CI excludes zero.

Run: python3 data/scripts/tampa_feature_ablation.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "raw" / "florida_tampa_hab"
GS = HERE.parent / "raw" / "global_sites"
CUTOFF = pd.Timestamp("2023-01-01")
BLOOM = 1e5
N_BLOCKS = 5


def box_stats(nc: Path, var: str, prefix: str) -> pd.DataFrame:
    """Daily spatial mean/max/std of one variable over the box, plus the spatial gradient."""
    ds = xr.open_dataset(nc)
    da = ds[var]
    v = da.values.reshape(da.shape[0], -1).astype("float64")
    with np.errstate(all="ignore"):
        df = pd.DataFrame({
            "date": pd.to_datetime(ds["time"].values),
            f"{prefix}_mean": np.nanmean(v, axis=1),
            f"{prefix}_max": np.nanmax(v, axis=1),
            f"{prefix}_std": np.nanstd(v, axis=1),
        })
    df[f"{prefix}_front"] = df[f"{prefix}_max"] - df[f"{prefix}_mean"]
    return df.set_index("date")


def sat_frame() -> pd.DataFrame:
    """Ocean colour + BGC + physics, one row per day."""
    frames = []
    for var, pre in (("CHL", "chl"), ("DINO", "dino"), ("DIATO", "diato"), ("HAPTO", "hapto")):
        try:
            frames.append(box_stats(LAB / "tb_oc_4km_multi.nc", var, pre))
        except Exception as e:
            print("  skip", var, e)
    for var, pre in (("chl", "bgc_chl"), ("no3", "no3"), ("po4", "po4"), ("si", "si"), ("o2", "o2")):
        try:
            frames.append(box_stats(LAB / "tb_bgc_025.nc", var, pre))
        except Exception as e:
            print("  skip", var, e)
    for var, pre in (("thetao", "sst"), ("so", "sal"), ("uo", "u"), ("vo", "v"),
                     ("zos", "ssh"), ("mlotst", "mld")):
        try:
            frames.append(box_stats(LAB / "tb_phy_glorys.nc", var, pre))
        except Exception as e:
            print("  skip", var, e)
    out = pd.concat(frames, axis=1)
    # derived: dinoflagellate SHARE of total chlorophyll (a group-specific signal, not a level)
    if {"dino_mean", "chl_mean"} <= set(out.columns):
        out["dino_share"] = out["dino_mean"] / out["chl_mean"].replace(0, np.nan)
    # derived: anomalies vs each variable's own 30-day trailing baseline
    for c in list(out.columns):
        if c.endswith("_mean"):
            base = out[c].rolling(30, min_periods=10).mean()
            out[f"{c}_anom"] = out[c] - base
    return out


def wind_frame() -> pd.DataFrame:
    ds = xr.open_dataset(GS / "tampa_wind.nc")
    t = pd.to_datetime(ds["time"].values)
    u, v = ds["eastward_wind"].values, ds["northward_wind"].values
    df = pd.DataFrame({"date": t,
                       "wu": u.reshape(len(t), -1).mean(axis=1),
                       "wv": v.reshape(len(t), -1).mean(axis=1)})
    df["w_speed"] = np.hypot(df["wu"], df["wv"])
    df["date"] = pd.to_datetime(df["date"]).dt.normalize()
    return df.groupby("date").agg(w_speed=("w_speed", "mean"), wu=("wu", "mean"),
                                  wv=("wv", "mean")).reset_index().set_index("date")


def build() -> pd.DataFrame:
    lab = pd.read_csv(LAB / "tampa_daily_label.csv", parse_dates=["date"]).set_index("date")
    idx = pd.date_range(lab.index.min(), lab.index.max(), freq="D")
    df = pd.DataFrame(index=idx)
    obs = lab["max_count"].reindex(idx)
    last = obs.ffill()
    # --- baseline: the in-situ record (what the plant owns)
    df["b_log_last"] = np.log1p(last.shift(1))
    df["b_days_since"] = pd.Series([np.nan if pd.isna(v) else 0 for v in obs],
                                   index=idx).replace(0, np.nan).ffill().fillna(0)
    df["b_slope3"] = np.log1p(last).diff().rolling(3).mean().shift(1)
    df["b_roll_z"] = ((np.log1p(last) - np.log1p(last).rolling(30, min_periods=5).mean())
                      / np.log1p(last).rolling(30, min_periods=5).std()).shift(1)
    df["b_rate"] = np.log1p(last).diff().shift(1)
    doy = idx.dayofyear
    df["b_doy_sin"] = np.sin(2 * np.pi * doy / 365.25)
    df["b_doy_cos"] = np.cos(2 * np.pi * doy / 365.25)

    # --- candidate groups (each lagged >= 1 day: none of it is known at the instant)
    sat = sat_frame()
    sat_groups = {
        "G1 satellite raw": [c for c in sat.columns if c.startswith(("chl_", "dino_mean", "diato_mean", "hapto_mean"))
                             and not c.endswith("_anom")],
        "G2 satellite derived": [c for c in sat.columns if c.endswith(("_anom", "_front", "_std"))
                                 or c == "dino_share"],
        "G3 physics": [c for c in sat.columns if c.startswith(("sst_", "sal_", "u_", "v_", "ssh_", "mld_"))
                       and not c.endswith("_anom")],
        "G4 nutrients (BGC)": [c for c in sat.columns if c.startswith(("no3_", "po4_", "si_", "o2_", "bgc_chl_"))
                               and not c.endswith("_anom")],
    }
    for grp, cols in sat_groups.items():
        for c in cols:
            if c in sat.columns:
                df[f"{grp}|{c}"] = sat[c].shift(1).reindex(idx)
    try:
        w = wind_frame()
        df["G5 met|w_speed"] = w["w_speed"].shift(1).reindex(idx)
        df["G5 met|wu"] = w["wu"].shift(1).reindex(idx)
        df["G5 met|wv"] = w["wv"].shift(1).reindex(idx)
    except Exception as e:
        print("  wind skipped:", e)

    # --- derived in-situ (free, no new source)
    cum = (last.ffill() >= 1e4).astype(float)
    df["G6 derived in-situ|days_since_bloom"] = (cum.rolling(365, min_periods=1).apply(
        lambda x: len(x) - 1 - np.max(np.nonzero(x)[0]) if x.any() else 365, raw=True)).shift(1)
    df["G6 derived in-situ|count_ma7"] = np.log1p(last).rolling(7, min_periods=2).mean().shift(1)
    df["G6 derived in-situ|count_ma30"] = np.log1p(last).rolling(30, min_periods=5).mean().shift(1)

    df["y"] = lab["bloom"].reindex(idx)
    df["sampled"] = lab["max_count"].reindex(idx).notna().astype(int)
    return df


def fit_eval(tr: pd.DataFrame, te: pd.DataFrame, feats: list[str]) -> tuple[np.ndarray, float]:
    feats = [c for c in feats if tr[c].notna().any()]
    m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=300,
                                       max_leaf_nodes=31, min_samples_leaf=30, random_state=0)
    m.fit(tr[feats].astype("float64"), tr["y"])
    p = m.predict_proba(te[feats].astype("float64"))[:, 1]
    return p, roc_auc_score(te["y"], p)


def boot_delta(y, p_new, p_base, n=3000, seed=0):
    rng = np.random.default_rng(seed)
    d = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(y[i])):
            continue
        d.append(roc_auc_score(y[i], p_new[i]) - roc_auc_score(y[i], p_base[i]))
    return (np.percentile(d, [2.5, 97.5]) if d else (np.nan, np.nan))


def main() -> int:
    df = build()
    use = df[(df["sampled"] == 1) & df["y"].notna()].copy()
    groups = {}
    for c in use.columns:
        if "|" in c:
            groups.setdefault(c.split("|")[0], []).append(c)   # keep the full column name
    BASE = [c for c in use.columns if c.startswith("b_")]
    print(f"sampled days {len(use):,} | blooms {int(use['y'].sum())} ({use['y'].mean():.1%})")
    print(f"baseline features: {len(BASE)} | candidate groups: {list(groups)}\n")

    # ---- view 1: blocked time CV (power to compare)
    yrs = sorted(use.index.year.unique())
    blocks = np.array_split(yrs, N_BLOCKS)
    print("=== VIEW 1: blocked time CV (pooled out-of-fold) ===")
    def cv(feats):
        po = np.full(len(use), np.nan); yy = np.full(len(use), np.nan)
        for blk in blocks:
            m = use.index.year.isin(blk)
            tr, te = use[~m], use[m]
            if te["y"].sum() < 3 or tr["y"].sum() < 10:
                continue
            p, _ = fit_eval(tr, te, feats)
            po[m] = p; yy[m] = te["y"].values
        k = ~np.isnan(po)
        return po[k], yy[k]
    p_base, y = cv(BASE)
    auc_base = roc_auc_score(y, p_base)
    print(f"  baseline (in-situ only)      AUC {auc_base:.3f}")
    results = []
    for grp, cols in groups.items():
        p_new, _ = cv(BASE + cols)
        a = roc_auc_score(y, p_new)
        lo, hi = boot_delta(y, p_new, p_base)
        sig = "YES" if lo > 0 else "no"
        print(f"  + {grp:22s} AUC {a:.3f} | dAUC {a-auc_base:+.3f} | CI [{lo:+.3f},{hi:+.3f}] | excludes zero: {sig}")
        results.append((grp, a - auc_base, lo, hi))
    p_all, _ = cv(BASE + [c for v in groups.values() for c in v])
    a_all = roc_auc_score(y, p_all); lo, hi = boot_delta(y, p_all, p_base)
    print(f"  + ALL GROUPS            AUC {a_all:.3f} | dAUC {a_all-auc_base:+.3f} | CI [{lo:+.3f},{hi:+.3f}]")

    # ---- view 2: frozen holdout (the clean test)
    tr, te = use[use.index < CUTOFF], use[use.index >= CUTOFF]
    print(f"\n=== VIEW 2: frozen holdout (train <=2022, test 2023+; {len(te)} days, {int(te['y'].sum())} blooms) ===")
    _, auc_b = fit_eval(tr, te, BASE)
    print(f"  baseline (in-situ only)      AUC {auc_b:.3f}   (persistence "
          f"{roc_auc_score(te['y'], te['b_log_last'].fillna(0)):.3f})")
    for grp, cols in groups.items():
        _, a = fit_eval(tr, te, BASE + cols)
        print(f"  + {grp:22s} AUC {a:.3f} | dAUC {a-auc_b:+.3f}")
    _, a_all = fit_eval(tr, te, BASE + [c for v in groups.values() for c in v])
    print(f"  + ALL GROUPS            AUC {a_all:.3f} | dAUC {a_all-auc_b:+.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
