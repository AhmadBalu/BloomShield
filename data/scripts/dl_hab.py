#!/usr/bin/env python3
"""Deep learning on HABs — an honest attempt, not a demo.

WHY THIS FILE EXISTS
--------------------
The project has argued three times that deep learning is premature here: 176 bloom days is a small
corpus, and a stacking ensemble already produced one memorisation failure (in-sample 1.00 vs holdout
0.56). That reasoning is sound but it is an ARGUMENT, not a measurement. This file measures it.

THE ONE REASON DL COULD REASONABLY WIN
--------------------------------------
The biggest real gain this project ever measured was not a model — it was POOLING FOUR PIERS
(+0.0574 AUC, both views). A shared temporal representation across sites is exactly what a network is
good at: one convolution can learn "what a bloom build-up looks like" and apply it at four piers. And
unlike gradient boosting on hand-made lag columns, a sequence model can LEARN THE MEMORY instead of
being handed rolling maxima and z-scores.

So the fair question is: does a pooled sequence model beat the pooled TABULAR model?
That model scored 0.9560 on the frozen holdout. That is the bar.

PROTOCOL (identical discipline to the tabular work)
---------------------------------------------------
* Frozen holdout: Newport after 2024-08-11 (572 days, 78 positives, shipped labelling).
* Early stopping and all model selection use TRAIN ONLY: a chronological 85/15 split of the train
  period, plus 3 blocked folds inside the train period for the inner-CV view.
* Both-views rule: a DL arm counts as an improvement only if it wins on the inner CV AND the holdout.
  A holdout win the inner CV reverses is a contradiction, not a result (see the long-memory family, E63).
* Paired bootstrap CIs against the pooled tabular model. AUC noise floor SE ~0.057 on 78 positives.
* No wind / satellite / physics inputs: each measured at or below zero as an added feature (E55-E60),
  so adding them would confound "DL vs tabular" with "more inputs".
* Every arm is scored on EXACTLY the same days, resolved through an explicit (site, date) lookup.

ARMS
  T1 tabular champion    single site, 22 hand-crafted features, HistGB   (parity target 0.8987)
  T2 tabular pooled      4 sites, p90-normalised features, HistGB       (0.9560 - the bar)
  D1 MLP                 the same 22 hand-crafted features, plain net   (isolates DL vs GBM)
  D2 1D CNN              raw 60-day x 6-channel sequence, learns its own memory
  D3 GRU                 the same sequence, recurrent

Run:  /root/bs_dl/bin/python data/scripts/dl_hab.py
Out:  machine learning/deep learning/results.json
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

torch.set_num_threads(4)
R = Path(__file__).resolve().parent.parent.parent
POC = R / "machine learning" / "bloom-onset-poc"
DATA = POC / "data"
DLDIR = R / "machine learning" / "deep learning"
SITES = ("newport", "santamonica", "scripps", "stearns")
CUTOFF = pd.Timestamp("2024-08-11")
HORIZON, PCTL, WIN = 7, 0.90, 60
SEEDS = (0, 1)
EPOCHS, BS, LR, NCH = 40, 128, 2e-3, 6

LAGS = (1, 2, 3, 5, 7, 14, 30, 60)
WINDOWS = (7, 30, 90)
TABF = ([f"chl_lag{k}" for k in LAGS] + [f"chl_mean{w}" for w in WINDOWS]
        + [f"chl_max{w}" for w in WINDOWS] + ["chl_ratio7", "chl_slope7", "chl_slope14",
           "temp", "temp_drop7", "doy_sin", "doy_cos", "bloom_margin"])
CHAMP = dict(learning_rate=0.05, l2_regularization=1.0, max_iter=400, max_leaf_nodes=31,
             min_samples_leaf=40, random_state=0)


# ------------------------------------------------------------------ data
def load(name):
    d = pd.read_csv(DATA / f"{name}_daily.csv", parse_dates=[0], index_col=0)
    d.index = pd.to_datetime(d.index, utc=True).tz_localize(None)
    return d[d["chl"].notna()]


def ship_p90(sites):
    pool = pd.concat([sites["newport"].iloc[: int(len(sites["newport"]) * .75)],
                      sites["santamonica"].iloc[: int(len(sites["santamonica"]) * .75)],
                      sites["stearns"]])
    return pool.groupby(pool.index.month)["chl"].quantile(PCTL)


def site_p90(d):
    tr = d[d.index <= CUTOFF]
    return tr.groupby(tr.index.month)["chl"].quantile(PCTL)


def labels(d, mp90):
    thr = np.asarray(d.index.map(lambda x: mp90.get(x.month, np.nan)))
    isb = pd.Series((d["chl"].values > thr).astype(int), index=d.index)
    return ((isb.rolling(HORIZON).max().shift(-HORIZON) >= 1) & (isb == 0)).astype(int)


def tab_feats(d, mp90, normalise):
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
    if normalise:
        m = thr.values
        for c in [c for c in f.columns if c.startswith("chl_") and c != "chl_ratio7"]:
            f[c] = f[c] / m
        f["bloom_margin"] = f["bloom_margin"] / m
        f["temp"] = d["temp"].shift(1) / 20.0
        f["temp_drop7"] = (d["temp"].shift(1) - d["temp"].shift(8)) / 5.0
    return f


def pooled_tab(sites, ship, per_site):
    rows = []
    for n, d in sites.items():
        m_ = ship if n == "newport" else per_site[n]
        f = tab_feats(d, m_, True)
        f["y"] = labels(d, m_)
        f["site"] = n
        rows.append(f[f[TABF].notna().all(axis=1)])
    return pd.concat(rows)


def seq_channels(d, mp90):
    """Every channel is site-relative: a net pooled across piers with different chlorophyll scales
    (Santa Monica p90 49.3 vs Newport 16.1) cannot otherwise transfer — the same reason the tabular
    pooling needed p90 normalisation."""
    tr = d[d.index <= CUTOFF]
    mu, sd = tr["chl"].mean(), tr["chl"].std() + 1e-6
    tmu, tsd = tr["temp"].mean(), tr["temp"].std() + 1e-6
    thr = pd.Series(np.asarray(d.index.map(lambda x: mp90.get(x.month, np.nan))), index=d.index)
    out = pd.DataFrame(index=d.index)
    out["chl_z"] = (d["chl"] - mu) / sd
    out["temp_z"] = (d["temp"] - tmu) / tsd
    out["margin_z"] = (d["chl"] - thr) / sd
    out["doy_sin"] = np.sin(2 * np.pi * d.index.dayofyear / 365.25)
    out["doy_cos"] = np.cos(2 * np.pi * d.index.dayofyear / 365.25)
    out["missfrac"] = out["chl_z"].isna().rolling(10, min_periods=1).mean()
    return out.ffill().fillna(0.0)


def windows(ch, y):
    """X[i] = the WIN days STRICTLY BEFORE day i, so nothing at t or later can leak into the label."""
    v = ch.values.astype("float32"); n = len(v)
    X = np.zeros((n, WIN, v.shape[1]), dtype="float32")
    for i in range(n):
        s = max(0, i - WIN)
        if i > 0:
            X[i, WIN - min(i, WIN):] = v[s:i]
    keep = np.array([i >= WIN for i in range(n)])
    return X[keep], y.values[keep], ch.index[keep]


# ------------------------------------------------------------------ models
class MLP(nn.Module):
    def __init__(self, nf):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(nf, 64), nn.ReLU(), nn.Dropout(0.2),
                                 nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 1))

    def forward(self, x):
        return self.net(x).squeeze(-1)


class CNN(nn.Module):
    def __init__(self, nch=NCH):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv1d(nch, 32, 5, padding=2), nn.ReLU(),
            nn.Conv1d(32, 32, 5, padding=2, dilation=2), nn.ReLU(),
            nn.AdaptiveMaxPool1d(16),
            nn.Conv1d(32, 32, 3, padding=1), nn.ReLU(),
            nn.AdaptiveAvgPool1d(1), nn.Flatten(),
            nn.Dropout(0.2), nn.Linear(32, 1))

    def forward(self, x):
        return self.net(x.transpose(1, 2)).squeeze(-1)


class GRU(nn.Module):
    def __init__(self, nch=NCH, h=32):
        super().__init__()
        self.rnn = nn.GRU(nch, h, batch_first=True)
        self.head = nn.Sequential(nn.Dropout(0.2), nn.Linear(h, 1))

    def forward(self, x):
        o, _ = self.rnn(x)
        return self.head(o[:, -1]).squeeze(-1)


def train_torch(model_fn, Xtr, ytr, Xva, yva, seed):
    torch.manual_seed(seed); np.random.seed(seed)
    m = model_fn()
    opt = torch.optim.Adam(m.parameters(), lr=LR, weight_decay=1e-4)
    pos = max(int(ytr.sum()), 1)
    lossf = nn.BCEWithLogitsLoss(pos_weight=torch.tensor(float((len(ytr) - pos) / pos)))
    Xt = torch.tensor(Xtr); yt = torch.tensor(ytr, dtype=torch.float32)
    Xv = torch.tensor(Xva); yv = torch.tensor(yva, dtype=torch.float32)
    best, best_state, patience, n = -1.0, None, 0, len(Xt)
    for _ in range(EPOCHS):
        m.train()
        perm = torch.randperm(n)
        for i in range(0, n, BS):
            b = perm[i:i + BS]
            opt.zero_grad()
            lossf(m(Xt[b]), yt[b]).backward()
            opt.step()
        m.eval()
        with torch.no_grad():
            pv = torch.sigmoid(m(Xv)).numpy()
        a = roc_auc_score(yv.numpy(), pv) if 0 < yv.sum() < len(yv) else 0.5
        if a > best:
            best, best_state, patience = a, {k: v.clone() for k, v in m.state_dict().items()}, 0
        else:
            patience += 1
            if patience >= 6:
                break
    if best_state:
        m.load_state_dict(best_state)
    m.eval()
    return m, best


def predict(m, X):
    with torch.no_grad():
        return torch.sigmoid(m(torch.tensor(X))).numpy()


def boot_ci(y, pa, pb, n=4000, seed=0):
    rng = np.random.default_rng(seed); d = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].sum() in (0, len(y)):
            continue
        d.append(roc_auc_score(y[i], pa[i]) - roc_auc_score(y[i], pb[i]))
    return np.percentile(d, [2.5, 97.5]) if d else (np.nan, np.nan)


def main() -> int:
    t0 = time.time()
    sites = {n: load(n) for n in SITES}
    ship, per_site = ship_p90(sites), {n: site_p90(d) for n, d in sites.items()}
    dN = sites["newport"]

    # ---------------- T1 champion + the authoritative holdout day list
    Xa = tab_feats(dN, ship, False); ya = labels(dN, ship)
    ok = Xa[TABF].notna().all(axis=1); Xa, ya = Xa[ok], ya[ok]
    tr, te = Xa.index <= CUTOFF, Xa.index > CUTOFF
    HOLD = Xa[te].index                     # every arm is scored on exactly these days
    yte = ya[te].values
    m1 = HistGradientBoostingClassifier(**CHAMP).fit(Xa[tr][TABF].astype("float64"), ya[tr])
    pT1 = m1.predict_proba(Xa[te][TABF].astype("float64"))[:, 1]
    aT1 = roc_auc_score(yte, pT1)
    print(f"torch {torch.__version__} | threads {torch.get_num_threads()}")
    print(f"  T1 tabular champion    holdout AUC {aT1:.4f}   (parity target 0.8987)")

    # ---------------- T2 pooled tabular (the bar)
    Q = pooled_tab(sites, ship, per_site)
    Qtr = Q[Q.index <= CUTOFF]
    mu, sd = Qtr[TABF].mean(), Qtr[TABF].std() + 1e-9
    Qte = Q[(Q.index > CUTOFF) & (Q["site"] == "newport")].reindex(HOLD)
    assert Qte[TABF].notna().all().all(), "pooled holdout rows must align to every holdout day"
    assert (Qte["y"].values == yte).all(), "pooled labelling must agree with the champion's"
    m2 = HistGradientBoostingClassifier(**CHAMP).fit(Qtr[TABF].astype("float64"), Qtr["y"])
    pT2 = m2.predict_proba(Qte[TABF].astype("float64"))[:, 1]
    aT2 = roc_auc_score(yte, pT2)
    print(f"  T2 tabular pooled       holdout AUC {aT2:.4f}   (THE BAR)")
    print(f"     pooled train {len(Qtr)} rows, {int(Qtr['y'].sum())} onsets, "
          f"{Qtr['site'].nunique()} sites | holdout aligned on {len(HOLD)} days")

    # ---------------- sequence arrays + a (site, date) lookup so nothing can misalign
    SX, SY, SI, SS = [], [], [], []
    for n, d in sites.items():
        m_ = ship if n == "newport" else per_site[n]
        X, yv, idx = windows(seq_channels(d, m_), labels(d, m_))
        SX.append(X); SY.append(yv); SI.append(idx); SS += [n] * len(idx)
    SX = np.concatenate(SX); SY = np.concatenate(SY)
    SI = pd.DatetimeIndex(np.concatenate(SI)); SS = np.array(SS)
    lut = {(s, d): i for i, (s, d) in enumerate(zip(SS, SI))}
    missing = [d for d in HOLD if ("newport", d) not in lut]
    hidx = np.array([i for i, d in enumerate(HOLD) if ("newport", d) in lut])
    spos = np.array([lut[("newport", d)] for d in HOLD if ("newport", d) in lut])
    yte_al, pT2_al = yte[hidx], pT2[hidx]
    Xse, Yse = SX[spos], SY[spos]
    print(f"  sequences {SX.shape} pooled | {int(SY.sum())} onsets | sites {len(set(SS))}")
    print(f"  holdout via lookup: {len(hidx)} of {len(HOLD)} days"
          f"{'' if not missing else f' ({len(missing)} not in sequence set)'}")
    str_ = SI <= CUTOFF
    print(f"  train {int(str_.sum())} | newport holdout sequences {int(((SI>CUTOFF)&(SS=='newport')).sum())}")

    results = {"T1_champion": {"holdout_auc": round(aT1, 4)},
               "T2_pooled_tabular": {"holdout_auc": round(aT2, 4)}}

    # ---------------- inner CV (3 blocked folds inside train), train-only
    def folds(idx, k=3):
        return np.array_split(sorted(idx.year.unique()), k)

    def run_arm(tag, model_fn, kind):
        t = time.time()
        # inner CV
        ps, ys = [], []
        for blk in folds(SI[str_]):
            m_ = str_ & np.isin(SI.year, blk)
            if SY[m_].sum() < 3 or SY[~m_].sum() < 20:
                continue
            if kind == "tab":
                sel = (Q.index <= CUTOFF) & Q.index.year.isin(blk)
                mtr = (Q.index <= CUTOFF) & ~Q.index.year.isin(blk)
                Xt, yt = ((Q.loc[mtr, TABF] - mu) / sd).values.astype("float32"), Q.loc[mtr, "y"].values
                Xv, yv = ((Q.loc[sel, TABF] - mu) / sd).values.astype("float32"), Q.loc[sel, "y"].values
            else:
                Xt, yt, Xv, yv = SX[~m_], SY[~m_], SX[m_], SY[m_]
            acc = np.zeros(len(Xv))
            for s in SEEDS:
                mdl, _ = train_torch(model_fn, Xt, yt, Xv, yv, s)
                acc += predict(mdl, Xv)
            ps.append(acc / len(SEEDS)); ys.append(yv)
        p_icv, y_icv = np.concatenate(ps), np.concatenate(ys)
        a_icv = roc_auc_score(y_icv, p_icv)
        # holdout — each arm must be scored on ITS OWN input representation, both in HOLD order
        if kind == "tab":
            Xfull = ((Qtr[TABF] - mu) / sd).values.astype("float32")
            yfull = Qtr["y"].values.astype("float32")
            Xeval_raw = ((Qte[TABF] - mu) / sd).values.astype("float32")
            Xeval = Xeval_raw[hidx]
        else:
            Xfull = SX[str_]; yfull = SY[str_].astype("float32")
            Xeval = Xse
        n = len(Xfull); c = int(n * .85)
        acc = np.zeros(len(yte_al))
        for s in SEEDS:
            mdl, _ = train_torch(model_fn, Xfull[:c], yfull[:c], Xfull[c:], yfull[c:], s)
            acc += predict(mdl, Xeval)
        p_te = acc / len(SEEDS)
        a_te = roc_auc_score(yte_al, p_te)
        lo, hi = boot_ci(yte_al, p_te, pT2_al)
        verdict = "EXCL 0" if (lo > 0 or hi < 0) else "incl 0"
        print(f"  {tag:30s} innerCV {a_icv:.4f} | holdout {a_te:.4f} | vs pooled {a_te-aT2:+.4f}"
              f" [{lo:+.4f},{hi:+.4f}] {verdict}  ({time.time()-t:.0f}s)")
        results[tag] = {"inner_cv_auc": round(float(a_icv), 4), "holdout_auc": round(float(a_te), 4),
                        "delta_vs_pooled": round(float(a_te - aT2), 4),
                        "ci_vs_pooled": [round(float(lo), 4), round(float(hi), 4)]}

    print("\n=== arms (2 seeds averaged, early stopping on a train-only split) ===")
    run_arm("D1 MLP (champion feats)", lambda: MLP(len(TABF)), "tab")
    run_arm("D2 1D CNN (60d x 6ch)", lambda: CNN(), "seq")
    run_arm("D3 GRU (60d x 6ch)", lambda: GRU(), "seq")

    print(f"\n  BAR: pooled tabular {aT2:.4f} | champion {aT1:.4f} | total {time.time()-t0:.0f}s")
    DLDIR.mkdir(parents=True, exist_ok=True)
    (DLDIR / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"wrote {DLDIR/'results.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
