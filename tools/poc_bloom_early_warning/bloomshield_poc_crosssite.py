#!/usr/bin/env python3
"""BloomShield POC — cross-site transfer test.

Train the onset model on Newport Pier (35 km from Carlsbad SWRO), test it on
Scripps Pier (20 km from Carlsbad) — a station the model has never seen.
If AUC/precision survive the transfer, the feature set captures real bloom
physics, not site-specific noise.
"""
import json
import numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score, average_precision_score
from sklearn.metrics import f1_score

D = "/root/.hermes/cache/scratch"
H = 7

def build(daily, month_p90=None):
    if month_p90 is None:  # learn from this site's train period
        tr = daily.iloc[: int(len(daily) * 0.75)]
        month_p90 = tr.groupby(tr.index.month)["chl"].quantile(0.9)
    thr = daily.index.map(lambda x: month_p90.get(x.month, np.nan))
    daily = daily.copy()
    daily["is_bloom"] = (daily["chl"].values > np.asarray(thr)).astype(int)
    fut = daily["is_bloom"].rolling(H).max().shift(-H)
    daily["y"] = ((fut >= 1) & (daily["is_bloom"] == 0)).astype(int)
    f = pd.DataFrame(index=daily.index)
    for lag in (1, 2, 3, 5, 7, 14, 30):
        f[f"chl_lag{lag}"] = daily["chl"].shift(lag)
    for w in (7, 30, 90):
        f[f"chl_mean{w}"] = daily["chl"].shift(1).rolling(w).mean()
        f[f"chl_max{w}"] = daily["chl"].shift(1).rolling(w).max()
    f["chl_ratio7"] = daily["chl"].shift(1) / (daily["chl"].shift(1).rolling(30).mean() + 0.1)
    f["chl_slope7"] = daily["chl"].shift(1) - daily["chl"].shift(8)
    f["chl_slope14"] = daily["chl"].shift(1) - daily["chl"].shift(15)
    f["temp"] = daily["temp"].shift(1)
    f["temp_drop7"] = daily["temp"].shift(1) - daily["temp"].shift(8)
    f["doy_sin"] = np.sin(2 * np.pi * daily.index.dayofyear / 365.25)
    f["doy_cos"] = np.cos(2 * np.pi * daily.index.dayofyear / 365.25)
    X = f.dropna()
    return X, daily.loc[X.index, "y"], month_p90

newport = pd.read_csv(f"{D}/in situ_daily.csv", parse_dates=["time"], index_col="time")
scripps = pd.read_csv(f"{D}/scripps_daily.csv", parse_dates=["time"], index_col="time")

Xtr, ytr, mp90 = build(newport)
Xte, yte, _ = build(scripps, month_p90=mp90)   # SAME seasonal thresholds — full transfer

model = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.06, max_leaf_nodes=15, random_state=0)
model.fit(Xtr, ytr)
proba = model.predict_proba(Xte)[:, 1]
p_tr = model.predict_proba(Xtr)[:, 1]
best_f1, thr = 0, 0.5
for c in np.linspace(0.05, 0.95, 91):
    v = f1_score(ytr, p_tr >= c)
    if v > best_f1: best_f1, thr = v, c
alerts = (proba >= thr).astype(int)
hits = int(((alerts == 1) & (yte.values == 1)).sum())
fa = int(((alerts == 1) & (yte.values == 0)).sum())
miss = int(((alerts == 0) & (yte.values == 1)).sum())
out = {
    "train_site": "Newport Pier (SCCOOS)", "test_site": "Scripps Pier (SCCOOS)",
    "train_days": int(len(ytr)), "test_days": int(len(yte)),
    "test_onset_rate": round(float(yte.mean()), 4),
    "roc_auc_cross_site": round(float(roc_auc_score(yte, proba)), 3),
    "pr_auc_cross_site": round(float(average_precision_score(yte, proba)), 3),
    "alert_days": int(alerts.sum()), "hits": hits, "false_alarms": fa, "missed": miss,
    "precision": round(hits / max(alerts.sum(), 1), 3),
    "recall": round(hits / max(hits + miss, 1), 3),
    "alert_enrichment": round(hits / max(alerts.sum(), 1) / max(float(yte.mean()), 1e-9), 2),
    "threshold_from_train_site": round(thr, 3),
}
print(json.dumps(out, indent=2))
json.dump(out, open(f"{D}/poc_crosssite_metrics.json", "w"), indent=2)
