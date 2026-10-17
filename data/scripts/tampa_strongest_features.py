#!/usr/bin/env python3
"""Find the STRONGEST features — with wind done properly this time.

WHY THIS FILE EXISTS
--------------------
An earlier test concluded "wind adds nothing". That conclusion was drawn from *monthly mean wind
speed over the bay* — which is the wrong variable, the wrong box and the wrong timescale for the
problem. The physical driver of bloom transport is the **wind STRESS resolved alongshore**, because
that sets cross-shore Ekman transport (upwelling/downwelling), and blooms respond to **cumulative**
forcing over days, not to an instantaneous monthly mean.

The literature is explicit:
  * NOAA NCCOS (Florida Intensification Forecast): "Southerly winds blowing along the Florida coast
    leads to downwelling. Offshore surface waters are moved onshore."  -> alongshore DIRECTION.
  * Bakun (1973) upwelling index: cross-shore Ekman transport = alongshore wind stress / (rho * f).
  * Jacox et al. (2018): CUTI / BEUT improved versions of the same idea.
  * Karenia modelling studies use wind stress, upwelling, and cumulative upwelling.

So this script rebuilds wind from hourly shelf data into the physically meaningful quantities, adds
the other literature-motivated drivers (river discharge, stratification, anomalies), and then
measures every group against the in-situ baseline on a REAL species label (FWC K. brevis, Tampa Bay)
with the same two-view protocol as before.

Finally it ranks the features by permutation importance on the frozen holdout, so the "strongest
features" claim is measured rather than asserted.

Run: python3 data/scripts/tampa_strongest_features.py
Out: docs/figures/strongest_features.png
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import xarray as xr
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
LAB = HERE.parent / "raw" / "florida_tampa_hab"
GS = HERE.parent / "raw" / "global_sites"
FIG = HERE.parent.parent / "docs" / "figures" / "strongest_features.png"
CUTOFF = pd.Timestamp("2023-01-01")
BLOOM = 1e5
N_BLOCKS = 5

# --- constants for the wind-stress / Ekman calculation
RHO_AIR, CD = 1.22, 1.3e-3          # air density, drag coefficient
RHO_W = 1025.0                       # sea water density
LAT = 27.7                           # Tampa Bay
OMEGA = 7.2921e-5
F_COR = 2 * OMEGA * np.sin(np.radians(LAT))     # Coriolis parameter

# --- coastal orientation from two real points on the West Florida Shelf coast
SARASOTA, CEDAR_KEY = (27.34, -82.54), (29.14, -83.03)


def axes():
    """(alongshore unit vector pointing north-ish, onshore unit vector pointing landward)."""
    e = (CEDAR_KEY[1] - SARASOTA[1]) * np.cos(np.radians(LAT))
    n = CEDAR_KEY[0] - SARASOTA[0]
    m = np.hypot(e, n)
    sh = np.array([e / m, n / m])                 # alongshore, toward the north
    on = np.array([sh[1], -sh[0]])                # rotate -90deg -> points toward land (east-ish)
    if on[0] < 0:                                 # ensure it points east (landward)
        on = -on
    return sh, on


def wind_features(nc: Path, tag: str) -> pd.DataFrame:
    """Hourly 10 m wind -> daily wind STRESS, alongshore component, Bakun transport, and
    cumulative upwelling over 3/7/14/30 days."""
    ds = xr.open_dataset(nc)
    t = pd.to_datetime(ds["time"].values)
    u = ds["eastward_wind"].values.reshape(len(t), -1).mean(axis=1)
    v = ds["northward_wind"].values.reshape(len(t), -1).mean(axis=1)
    sh, on = axes()
    spd = np.hypot(u, v)
    tau = RHO_AIR * CD * spd * np.array([u, v])          # N/m^2, vector
    tau_along_north = tau[0] * sh[0] + tau[1] * sh[1]
    tau_along_south = -tau_along_north                   # equatorward convention (Bakun)
    tau_onshore = tau[0] * on[0] + tau[1] * on[1]
    df = pd.DataFrame({
        "t": t,
        f"{tag}_tau_mag": np.hypot(tau[0], tau[1]),
        f"{tag}_tau_along_south": tau_along_south,       # upwelling-favourable when positive
        f"{tag}_tau_onshore": tau_onshore,
        f"{tag}_wind_speed": spd,
        # Bakun-style cross-shore Ekman transport, m^2/s: positive = OFFSHORE = upwelling
        f"{tag}_ekman_offshore": tau_along_south / (RHO_W * F_COR),
    })
    df["date"] = pd.to_datetime(df["t"]).dt.normalize()
    d = df.drop(columns=["t"]).groupby("date").mean().reset_index().set_index("date")
    for w in (3, 7, 14, 30):
        d[f"{tag}_ekman_cum{w}"] = d[f"{tag}_ekman_offshore"].rolling(w, min_periods=1).sum()
    d[f"{tag}_ekman_cum14_anom"] = (d[f"{tag}_ekman_cum14"]
                                    - d[f"{tag}_ekman_cum14"].rolling(90, min_periods=20).mean())
    return d


def discharge_features() -> pd.DataFrame:
    """River discharge into Tampa Bay — the nutrient/runoff driver (USGS NWIS, daily)."""
    out = None
    for site in ("02303000", "02301500", "02300500"):     # Hillsborough, Alafia, Little Manatee
        u = ("https://waterservices.usgs.gov/nwis/dv/?format=json&sites=" + site +
             "&startDT=2015-01-01&endDT=2022-12-31&parameterCd=00060")
        try:
            j = json.loads(urllib.request.urlopen(
                urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=120).read())
            vals = j["value"]["timeSeries"][0]["values"][0]["value"]
            s = pd.Series({pd.Timestamp(v["dateTime"][:10]): float(v["value"])
                           for v in vals if v["value"] not in ("", "-999999")})
            s = s[s >= 0]
            out = s if out is None else out.add(s, fill_value=0)
        except Exception as e:
            print("   discharge", site, "failed:", str(e)[:60])
    if out is None:
        return pd.DataFrame()
    df = pd.DataFrame({"q": np.log1p(out)})
    for w in (7, 14, 30, 90):
        df[f"q_cum{w}"] = np.log1p(out).rolling(w, min_periods=1).sum()
    for k in (1, 3, 7, 14):
        df[f"q_lag{k}"] = np.log1p(out).shift(k)
    df["q_ratio30"] = (df["q"].rolling(30, min_periods=5).mean()
                       / (df["q"].rolling(365, min_periods=60).mean() + 1e-6))
    return df


def phys_features() -> pd.DataFrame:
    """SST/salinity/SSH/mixed-layer depth + their anomalies (stratification is a HAB driver)."""
    ds = xr.open_dataset(LAB / "tb_phy_glorys.nc")
    t = pd.to_datetime(ds["time"].values)
    cols = {}
    for var, pre in (("thetao", "sst"), ("so", "sal"), ("zos", "ssh"), ("mlotst", "mld")):
        v = ds[var].values.reshape(len(t), -1).astype("float64")
        with np.errstate(all="ignore"):
            cols[pre] = np.nanmean(v, axis=1)
    df = pd.DataFrame(cols, index=t)
    for c in list(df.columns):
        df[f"{c}_anom"] = df[c] - df[c].rolling(365, min_periods=90).mean()
        df[f"{c}_d7"] = df[c] - df[c].shift(7)
    # stratification proxy: shallow mixed layer + warm surface = stratified
    df["strat_proxy"] = df["sst"] / df["mld"].replace(0, np.nan)
    return df


def build() -> pd.DataFrame:
    lab = pd.read_csv(LAB / "tampa_daily_label.csv", parse_dates=["date"]).set_index("date")
    idx = pd.date_range(lab.index.min(), lab.index.max(), freq="D")
    obs = lab["max_count"].reindex(idx)
    lc = np.log1p(obs.ffill())
    df = pd.DataFrame(index=idx)
    # baseline: the plant's own record
    df["b_log_last"] = lc.shift(1)
    df["b_days_since"] = pd.Series([np.nan if pd.isna(v) else 0 for v in obs],
                                   index=idx).replace(0, np.nan).ffill().fillna(0)
    df["b_slope3"] = lc.diff().rolling(3).mean().shift(1)
    df["b_z30"] = ((lc - lc.rolling(30, min_periods=5).mean())
                   / lc.rolling(30, min_periods=5).std()).shift(1)
    df["b_max90"] = lc.rolling(90, min_periods=5).max().shift(1)
    df["b_rate"] = lc.diff().shift(1)
    doy = idx.dayofyear
    df["b_doy_sin"] = np.sin(2 * np.pi * doy / 365.25)
    df["b_doy_cos"] = np.cos(2 * np.pi * doy / 365.25)

    groups = {}
    # W1: wind done properly, BAY box
    try:
        wb = wind_features(GS / "tampa_wind.nc", "bay")
        groups["W1 wind stress/upwelling (bay)"] = [c for c in wb.columns]
        for c in wb.columns:
            df[f"W1|{c}"] = wb[c].shift(1).reindex(idx)
    except Exception as e:
        print("  bay wind failed:", e)
    # W2: wind done properly, SHELF box (where upwelling actually happens)
    try:
        ws = wind_features(GS / "tampa_wind_shelf.nc", "shl")
        groups["W2 wind stress/upwelling (shelf)"] = [c for c in ws.columns]
        for c in ws.columns:
            df[f"W2|{c}"] = ws[c].shift(1).reindex(idx)
    except Exception as e:
        print("  shelf wind failed:", e)
    # W3: river discharge
    q = discharge_features()
    if len(q):
        groups["W3 river discharge"] = list(q.columns)
        for c in q.columns:
            df[f"W3|{c}"] = q[c].shift(1).reindex(idx)
    # W4: physics + anomalies
    ph = phys_features()
    groups["W4 physics/anomalies"] = list(ph.columns)
    for c in ph.columns:
        df[f"W4|{c}"] = ph[c].shift(1).reindex(idx)

    df["y"] = lab["bloom"].reindex(idx)
    df["sampled"] = lab["max_count"].reindex(idx).notna().astype(int)
    return df, groups


def fit_eval(tr, te, feats):
    feats = [c for c in feats if tr[c].notna().any()]
    m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=300,
                                       max_leaf_nodes=31, min_samples_leaf=30,
                                       random_state=0).fit(tr[feats].astype("float64"), tr["y"])
    return m, m.predict_proba(te[feats].astype("float64"))[:, 1]


def boot(y, p_new, p_base, n=3000, seed=0):
    rng = np.random.default_rng(seed); d = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(y[i])):
            continue
        d.append(roc_auc_score(y[i], p_new[i]) - roc_auc_score(y[i], p_base[i]))
    return np.percentile(d, [2.5, 97.5]) if d else (np.nan, np.nan)


def main() -> int:
    sh, on = axes()
    print(f"coastal axes at {LAT}N: alongshore(north-ward)=({sh[0]:+.3f},{sh[1]:+.3f}) "
          f"onshore(landward)=({on[0]:+.3f},{on[1]:+.3f}) | f={F_COR:.3e} s^-1")
    df, groups = build()
    use = df[(df["sampled"] == 1) & df["y"].notna()].copy()
    BASE = [c for c in use.columns if c.startswith("b_")]
    gcols = {g: [c for c in use.columns if c.startswith(g.split()[0] + "|")] for g in groups}
    print(f"sampled days {len(use):,} | blooms {int(use['y'].sum())} ({use['y'].mean():.1%})")
    for g, cols in gcols.items():
        print(f"   {g:36s} {len(cols)} features")

    yrs = sorted(use.index.year.unique()); blocks = np.array_split(yrs, N_BLOCKS)
    def cv(feats):
        po = np.full(len(use), np.nan)
        for blk in blocks:
            m = use.index.year.isin(blk)
            if use[m]["y"].sum() < 3 or use[~m]["y"].sum() < 10:
                continue
            po[m] = fit_eval(use[~m], use[m], feats)[1]
        k = ~np.isnan(po)
        return po[k], use["y"].values[k]
    p_base, y = cv(BASE); a_base = roc_auc_score(y, p_base)
    print(f"\n=== blocked time CV (baseline AUC {a_base:.3f}) ===")
    results = []
    for g, cols in gcols.items():
        p, _ = cv(BASE + cols)
        a = roc_auc_score(y, p); lo, hi = boot(y, p, p_base)
        results.append((g, a - a_base, lo, hi, len(cols)))
        print(f"  + {g:36s} dAUC {a-a_base:+.4f} | CI [{lo:+.4f},{hi:+.4f}] "
              f"| {'YES' if lo > 0 else 'no'}")

    # ---- permutation importance on the frozen holdout, all features together
    tr, te = use[use.index < CUTOFF], use[use.index >= CUTOFF]
    allf = BASE + [c for cols in gcols.values() for c in cols]
    m, p_te = fit_eval(tr, te, allf)
    feats_used = [c for c in allf if tr[c].notna().any()]
    r = permutation_importance(m, te[feats_used].astype("float64"), te["y"],
                               scoring="roc_auc", n_repeats=30, random_state=0)
    imp = pd.Series(r.importances_mean, index=feats_used).sort_values(ascending=False)
    print(f"\n=== top 15 features by permutation importance (frozen holdout, n={len(te)}) ===")
    for k, v in imp.head(15).items():
        print(f"  {v:+.4f}  {k}")

    # ---- figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.2), gridspec_kw={"width_ratios": [1, 1.15]})
    fig.patch.set_facecolor("#08131f")
    for ax in (ax1, ax2):
        ax.set_facecolor("#0d1c2b")
        ax.tick_params(colors="#c9dcec"); ax.xaxis.label.set_color("#c9dcec")
        ax.yaxis.label.set_color("#c9dcec"); ax.title.set_color("#eaf4fc")
        for s in ax.spines.values(): s.set_color("#22415c")

    names = [r[0] for r in results][::-1]
    vals = np.array([r[1] for r in results])[::-1]
    los = np.array([r[2] for r in results])[::-1]
    his = np.array([r[3] for r in results])[::-1]
    colors = ["#7fe3b6" if l > 0 else ("#fbbf24" if h < 0 else "#5a7d9a") for l, h in zip(los, his)]
    ax1.barh(range(len(names)), vals, color=colors, height=.62)
    ax1.errorbar(vals, range(len(names)), xerr=[vals - los, his - vals], fmt="none",
                 ecolor="#cfe6f5", elinewidth=1.6, capsize=4)
    ax1.axvline(0, color="#8fb2cc", lw=1.2, ls="--")
    ax1.set_yticks(range(len(names))); ax1.set_yticklabels([n[:34] for n in names], fontsize=10)
    ax1.set_xlabel("ΔAUC vs the in-situ baseline (blocked time CV)")
    ax1.set_title("Which added data source helps? (95% CI)", fontsize=13, pad=12)
    ax1.grid(axis="x", color="#1b3a55", lw=.6, alpha=.6)

    top = imp.head(14)[::-1]
    cols = ["#7fe3b6" if k.startswith("b_") else "#5fd4ff" for k in top.index]
    ax2.barh(range(len(top)), top.values, color=cols, height=.62)
    ax2.set_yticks(range(len(top))); ax2.set_yticklabels([k[:38] for k in top.index], fontsize=9)
    ax2.set_xlabel("permutation importance (ΔAUC when shuffled, frozen holdout)")
    ax2.set_title("Strongest features, measured", fontsize=13, pad=12)
    ax2.grid(axis="x", color="#1b3a55", lw=.6, alpha=.6)

    from matplotlib.patches import Patch
    ax2.legend(handles=[Patch(color="#7fe3b6", label="the site's own record"),
                        Patch(color="#5fd4ff", label="external source")],
               facecolor="#0d1c2b", edgecolor="#22415c", labelcolor="#c9dcec", fontsize=9, loc="lower right")
    fig.suptitle("BloomShield — strongest features for bloom onset at Tampa Bay (real K. brevis label)",
                 color="#eaf4fc", fontsize=14.5, y=.975)
    fig.text(.5, .012, "wind = alongshore wind STRESS + Bakun cross-shore Ekman transport on the SHELF, "
                       "cumulative over 3/7/14/30 d — not monthly mean speed",
             ha="center", color="#8fb2cc", fontsize=9.5)
    fig.tight_layout(rect=[0, .03, 1, .955])
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG, dpi=145, facecolor=fig.get_facecolor())
    print(f"\nwrote {FIG}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
