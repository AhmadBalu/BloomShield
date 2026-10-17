#!/usr/bin/env python3
"""California case study — can the numbers be made genuinely better? (v2, corrected)

WHY v2 EXISTS
-------------
v1 failed its own parity check: its "champion" arm scored 0.836 with 96 positives, while the shipped
champion scores 0.8987 with 78. The cause is the LABEL, not the model. The shipped trainer builds
its bloom threshold by pooling the chlorophyll of THREE sites:

    train_slices = [newport[:75%], santamonica[:75%], stearns]      # all of stearns
    mp90 = concat(train_slices).groupby(month).chl.quantile(0.90)

Newport's own chl p90 is 16.1 but Santa Monica's is 49.3, so the mixed threshold lands between them
and labels Newport differently than Newport's own threshold would. v1 used per-site thresholds.
Neither labelling is "wrong" for its purpose, but they are different targets, and mixing them inside
one comparison is how a fake improvement gets manufactured. So this script reports TWO
internally-consistent scoreboards and never mixes them:

  SCOREBOARD "shipped" — the exact shipped labelling, so arm A must reproduce 0.8987 exactly. Any
                         gain here is directly comparable to the number the case study quotes.
  SCOREBOARD "site"    — every site labelled against ITS OWN monthly p90 from its own train period.
                         This is the labelling pooling REQUIRES (Santa Monica cannot be labelled
                         with Newport's threshold) and the only apples-to-apples way to compare a
                         pooled model against a single-site one.

DISCIPLINE: every decision is made on an inner blocked CV inside the train period; the holdout is
touched once per arm; gains carry paired bootstrap CIs; the AUC noise floor is printed up front.

ARMS
  A champion as shipped   B +long-memory features   C hyperparameters tuned on inner CV
  D B+C   E pooled multi-site (threshold-normalised)   F probability-average ensemble of D and E

Run: python3 data/scripts/california_improve.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, precision_score, recall_score, roc_auc_score

HERE = Path(__file__).resolve().parent
DATA = HERE.parent.parent / "machine learning" / "bloom-onset-poc" / "data"
SITES = ("newport", "santamonica", "scripps", "stearns")
CUTOFF = pd.Timestamp("2024-08-11")
HORIZON, PCTL, WATCH = 7, 0.90, 0.09
LAGS = (1, 2, 3, 5, 7, 14, 30, 60)
WINDOWS = (7, 30, 90)
BASE = ([f"chl_lag{k}" for k in LAGS] + [f"chl_mean{w}" for w in WINDOWS]
        + [f"chl_max{w}" for w in WINDOWS] + ["chl_ratio7", "chl_slope7", "chl_slope14",
           "temp", "temp_drop7", "doy_sin", "doy_cos", "bloom_margin"])
EXTRA = ["chl_max180", "chl_max365", "chl_mean365", "days_since_bloom", "chl_decline30",
         "chl_accel", "chl_std30", "chl_std90", "chl_z30", "chl_z90", "chl_range30",
         "chl_anom_seas", "bloom_days90"]
CHAMP = dict(learning_rate=0.05, l2_regularization=1.0, max_iter=400, max_leaf_nodes=31,
             min_samples_leaf=40, random_state=0)


def load(name):
    d = pd.read_csv(DATA / f"{name}_daily.csv", parse_dates=[0], index_col=0)
    d.index = pd.to_datetime(d.index, utc=True).tz_localize(None)
    return d[d["chl"].notna()]


def shipped_p90(sites):
    """Verbatim copy of train_champion.pooled_p90 — the shipped threshold."""
    pool = pd.concat([sites["newport"].iloc[: int(len(sites["newport"]) * .75)],
                      sites["santamonica"].iloc[: int(len(sites["santamonica"]) * .75)],
                      sites["stearns"]])
    return pool.groupby(pool.index.month)["chl"].quantile(PCTL)


def site_p90(d):
    tr = d[d.index <= CUTOFF]
    return tr.groupby(tr.index.month)["chl"].quantile(PCTL)


# ------------------------------------------------------------------ features / labels
def feats(d, mp90, extra, normalise):
    f = pd.DataFrame(index=d.index)
    for k in LAGS:
        f[f"chl_lag{k}"] = d["chl"].shift(k)
    for w in WINDOWS:
        f[f"chl_mean{w}"] = d["chl"].shift(1).rolling(w).mean()
        f[f"chl_max{w}"] = d["chl"].shift(1).rolling(w).max()
    f["chl_ratio7"] = d["chl"].shift(1) / (d["chl"].shift(1).rolling(30).mean() + 0.1)
    f["chl_slope7"] = d["chl"].shift(1) - d["chl"].shift(8)
    f["chl_slope14"] = d["chl"].shift(1) - d["chl"].shift(15)
    f["temp"] = d["temp"].shift(1)
    f["temp_drop7"] = d["temp"].shift(1) - d["temp"].shift(8)
    f["doy_sin"] = np.sin(2 * np.pi * d.index.dayofyear / 365.25)
    f["doy_cos"] = np.cos(2 * np.pi * d.index.dayofyear / 365.25)
    thr = pd.Series(np.asarray(d.index.map(lambda x: mp90.get(x.month, np.nan))), index=d.index)
    f["bloom_margin"] = d["chl"] - thr
    if extra:
        c = d["chl"]
        f["chl_max180"] = c.shift(1).rolling(180, min_periods=30).max()
        f["chl_max365"] = c.shift(1).rolling(365, min_periods=60).max()
        f["chl_mean365"] = c.shift(1).rolling(365, min_periods=60).mean()
        isb = pd.Series((c.values > np.asarray(thr)).astype(int), index=d.index)
        idx = np.arange(len(isb))
        last = pd.Series(np.where(isb.values == 1, idx, np.nan), index=d.index).ffill()
        f["days_since_bloom"] = (idx - last).shift(1)
        f["bloom_days90"] = isb.shift(1).rolling(90).sum()
        f["chl_decline30"] = c.shift(1).rolling(30).max() - c.shift(1)
        f["chl_accel"] = (c.shift(1) - c.shift(8)) - (c.shift(8) - c.shift(15))
        f["chl_std30"] = c.shift(1).rolling(30).std()
        f["chl_std90"] = c.shift(1).rolling(90).std()
        f["chl_z30"] = ((c - c.shift(1).rolling(30).mean())
                        / (c.shift(1).rolling(30).std() + 1e-6)).shift(1)
        f["chl_z90"] = ((c - c.shift(1).rolling(90).mean())
                        / (c.shift(1).rolling(90).std() + 1e-6)).shift(1)
        f["chl_range30"] = c.shift(1).rolling(30).max() - c.shift(1).rolling(30).min()
        # TRAIN-ONLY seasonal mean: a month mean over the whole series would let
        # holdout values inform a holdout feature (lookahead leak)
        tr_ = d[d.index <= CUTOFF]
        seas = tr_.groupby(tr_.index.month)["chl"].mean().reindex(d.index.month)
        f["chl_anom_seas"] = (c - pd.Series(seas.values, index=d.index)).shift(1)
    if normalise:
        m = thr.values
        for col in [c for c in f.columns if c.startswith("chl_") and c != "chl_ratio7"]:
            f[col] = f[col] / m
        f["bloom_margin"] = f["bloom_margin"] / m
        f["temp"] = d["temp"].shift(1) / 20.0
        f["temp_drop7"] = (d["temp"].shift(1) - d["temp"].shift(8)) / 5.0
    return f


def labels(d, mp90):
    thr = np.asarray(d.index.map(lambda x: mp90.get(x.month, np.nan)))
    isb = pd.Series((d["chl"].values > thr).astype(int), index=d.index)
    return ((isb.rolling(HORIZON).max().shift(-HORIZON) >= 1) & (isb == 0)).astype(int)


# ------------------------------------------------------------------ machinery
def fit(Xtr, ytr, cols, params):
    return HistGradientBoostingClassifier(**params).fit(Xtr[cols].astype("float64"), ytr)


def blocks(index, k=5):
    return np.array_split(sorted(index.year.unique()), k)


def inner_cv(X, y, cols, params, k=5):
    p = np.full(len(X), np.nan)
    for blk in blocks(X.index, k):
        m = X.index.year.isin(blk)
        if y[m].sum() < 3 or y[~m].sum() < 10:
            continue
        p[m] = fit(X[~m], y[~m], cols, params).predict_proba(X[m][cols].astype("float64"))[:, 1]
    ok = ~np.isnan(p)
    return p[ok], np.asarray(y)[ok]


def pboot(y, pa, pb, n=4000, seed=0):
    rng = np.random.default_rng(seed); d = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(y)):
            continue
        d.append(roc_auc_score(y[i], pa[i]) - roc_auc_score(y[i], pb[i]))
    return np.percentile(d, [2.5, 97.5]) if d else (np.nan, np.nan)


def report(tag, p, y, pA, yA, aA):
    a = roc_auc_score(y, p); ap = average_precision_score(y, p)
    al = (p >= WATCH).astype(int)
    lo, hi = pboot(y, np.asarray(p), np.asarray(pA))
    print(f"  {tag:26s} AUC {a:.4f} | PR {ap:.4f} | P@.09 {precision_score(y, al, zero_division=0):.3f}"
          f" | R@.09 {recall_score(y, al, zero_division=0):.3f} | dAUC {a-aA:+.4f}"
          f" [{lo:+.4f},{hi:+.4f}] {'EXCL 0' if lo > 0 or hi < 0 else 'incl 0'}")
    return a


def search_params(X, y, n=16, seed=0):
    rng = np.random.default_rng(seed); best, bp = None, -1
    for _ in range(n):
        pr = dict(learning_rate=float(rng.choice([.02, .03, .05, .08, .12])),
                  l2_regularization=float(rng.choice([0., .3, 1., 3., 10.])),
                  max_iter=int(rng.choice([200, 300, 400, 700])),
                  max_leaf_nodes=int(rng.choice([8, 15, 31, 63])),
                  min_samples_leaf=int(rng.choice([15, 25, 40, 80])), random_state=0)
        p, yy = inner_cv(X, y, BASE, pr)
        a = roc_auc_score(yy, p)
        if a > bp:
            bp, best = a, pr
    return best, bp



def norm_frame(fr: pd.DataFrame, m90: pd.Series) -> pd.DataFrame:
    """Put a raw-feature frame into the pooled model's units: every chl feature divided by that
    row's month p90, temp rescaled. Without this the pooled arm is fed a completely different
    scale and scores near chance (measured: 0.4485 inner CV) - a scale bug, not a result."""
    cols = BASE + EXTRA
    out = fr[cols].astype("float64").copy()
    mm = m90.reindex(fr.index.month).values
    for c in cols:
        if c.startswith("chl_") and c != "chl_ratio7":
            out[c] = out[c] / mm
    out["bloom_margin"] = fr["bloom_margin"].astype("float64").values / mm
    out["temp"] = fr["temp"].astype("float64").values / 20.0
    out["temp_drop7"] = fr["temp_drop7"].astype("float64").values / 5.0
    return out


def run_scoreboard(tag, dN, mp90_np, P, best, ip):
    Xb = feats(dN, mp90_np, False, False); Xf = feats(dN, mp90_np, True, False)
    y = labels(dN, mp90_np)
    ok = Xb[BASE].notna().all(axis=1) & y.notna()
    Xb, Xf, y = Xb[ok], Xf[ok], y[ok]
    tr, te = Xb.index <= CUTOFF, Xb.index > CUTOFF
    print(f"\n{'='*104}\nSCOREBOARD '{tag}' | train {int(tr.sum())} pos {int(y[tr].sum())} "
          f"| holdout {int(te.sum())} pos {int(y[te].sum())} ({y[te].mean():.1%}) "
          f"| pooled train {int((P.index<=CUTOFF).sum())} pos {int(P.loc[P.index<=CUTOFF,'y'].sum())}")
    yte = y[te].values
    print(f"  AUC noise floor: SE ~{0.5/np.sqrt(min(int(yte.sum()), len(yte)-int(yte.sum()))):.3f}")

    print("  -- inner blocked CV (TRAIN ONLY) --")
    P_ = P[P.index <= CUTOFF]
    for nm, cols, pr in (("A champion", BASE, CHAMP), ("B +long-memory", BASE + EXTRA, CHAMP)):
        Xsrc = Xb if cols is BASE else Xf          # +long-memory lives only in the extended frame
        p, yy = inner_cv(Xsrc[tr], y[tr], cols, pr)
        print(f"     {nm:24s} {roc_auc_score(yy,p):.4f}")
    p, yy = inner_cv(Xb[tr], y[tr], BASE, best)
    print(f"     {'C tuned params':24s} {roc_auc_score(yy,p):.4f}   {best}")
    p, yy = inner_cv(Xf[tr], y[tr], BASE + EXTRA, best)
    print(f"     {'D features+tuned':24s} {roc_auc_score(yy,p):.4f}")
    Xtr = Xb[tr]; yy = y[tr].values
    pp = np.full(len(Xtr), np.nan)
    for blk in blocks(Xtr.index, 5):
        m = Xtr.index.year.isin(blk)
        if yy[m].sum() < 3:
            continue
        det = fit(P_[~P_.index.year.isin(blk)], P_.loc[~P_.index.year.isin(blk), "y"], BASE + EXTRA, best)
        pp[m] = det.predict_proba(norm_frame(Xf[tr][m], mp90_np))[:, 1]
    k = ~np.isnan(pp)
    print(f"     {'E pooled multi-site':24s} {roc_auc_score(yy[k],pp[k]):.4f}")

    full = Xf[BASE + EXTRA].notna().all(axis=1) & tr
    pb, yb = inner_cv(Xb[full], y[full], BASE, CHAMP)
    pf, yf = inner_cv(Xf[full], y[full], BASE + EXTRA, CHAMP)
    lo_i, hi_i = pboot(yb, np.asarray(pf), np.asarray(pb))
    print(f"     {'PAIRED A vs B (same rows)':24s} A {roc_auc_score(yb,pb):.4f} -> B "
          f"{roc_auc_score(yf,pf):.4f} | dAUC {roc_auc_score(yf,pf)-roc_auc_score(yb,pb):+.4f}"
          f" [{lo_i:+.4f},{hi_i:+.4f}] {'EXCL 0' if lo_i>0 or hi_i<0 else 'incl 0'}")

    print("  -- holdout --")
    mA = fit(Xb[tr], y[tr], BASE, CHAMP)
    pA = mA.predict_proba(Xb[te][BASE].astype("float64"))[:, 1]
    aA = report("A champion", pA, yte, pA, yte, roc_auc_score(yte, pA))
    mB = fit(Xf[tr], y[tr], BASE + EXTRA, CHAMP)
    report("B +long-memory", mB.predict_proba(Xf[te][BASE + EXTRA].astype("float64"))[:, 1], yte, pA, yte, aA)
    mC = fit(Xb[tr], y[tr], BASE, best)
    report("C tuned params", mC.predict_proba(Xb[te][BASE].astype("float64"))[:, 1], yte, pA, yte, aA)
    mD = fit(Xf[tr], y[tr], BASE + EXTRA, best)
    pD = mD.predict_proba(Xf[te][BASE + EXTRA].astype("float64"))[:, 1]
    report("D features+tuned", pD, yte, pA, yte, aA)
    mE = fit(P_, P_["y"], BASE + EXTRA, best)
    pE = mE.predict_proba(norm_frame(Xf[te], mp90_np))[:, 1]
    report("E pooled multi-site", pE, yte, pA, yte, aA)
    report("F ensemble (D+E)/2", (pD + pE) / 2.0, yte, pA, yte, aA)
    return roc_auc_score(yte, pA)


def main() -> int:
    sites = {n: load(n) for n in SITES}
    ship, per_site = shipped_p90(sites), {n: site_p90(d) for n, d in sites.items()}

    def pooled_with(newport_p90):
        frames = []
        for n, d in sites.items():
            m = newport_p90 if n == "newport" else per_site[n]
            f = feats(d, m, True, True)
            f["y"] = labels(d, m)
            frames.append(f[f[BASE + EXTRA].notna().all(axis=1)])
        return pd.concat(frames)

    dN = sites["newport"]
    Xs = feats(dN, ship, False, False); ys = labels(dN, ship)
    ok = Xs[BASE].notna().all(axis=1) & ys.notna()
    print("=== parity pre-check ===")
    print(f"  shipped labelling: newport holdout positives = {int(ys[ok][Xs[ok].index > CUTOFF].sum())}"
          f"  (train_champion reports 78)")

    best, bp = search_params(Xs[ok][Xs[ok].index <= CUTOFF], ys[ok][Xs[ok].index <= CUTOFF], n=16)
    print(f"  hyperparameters tuned on inner CV (shipped labelling): {best}  (inner AUC {bp:.4f})")

    a1 = run_scoreboard("shipped", dN, ship, pooled_with(ship), best, bp)
    a2 = run_scoreboard("site", dN, per_site["newport"], pooled_with(per_site["newport"]), best, bp)
    print(f"\n{'='*104}\nPARITY: shipped-labelling arm A = {a1:.4f} (train_champion reports 0.8987) "
          f"-> {'PASS' if abs(a1-0.8987) < 0.003 else 'FAIL'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
