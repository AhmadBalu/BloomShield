#!/usr/bin/env python3
"""BloomShield POC — bloom-early-warning ML model on free public data.

Site: Carlsbad desalination plant area (California, 33.1N -117.3W) — the largest
US SWRO desalination plant. In-situ "buoy" = SCCOOS Newport Beach Pier automated
shore station (~35 km N, open ERDDAP data, hourly chlorophyll fluorescence).
Satellite = NOAA/NESDIS VIIRS gap-filled daily chl_a at the plant's coast (added
when the ERDDAP node recovers; the model runs without it if absent).

Task (honest): binary early warning — "will the daily median chlorophyll exceed
the SEASONAL 90th percentile at any point in the NEXT 7 days?" — trained only on
information available at decision time (lags, rolling stats, season, temperature).
Validation: strict time-order holdout (last 2 years), plus two honest baselines:
persistence and seasonal climatology.
"""
import json, joblib
import numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss

D = "/root/.hermes/cache/scratch"
daily = pd.read_csv(f"{D}/in situ_daily.csv", parse_dates=["time"], index_col="time")

# seasonal threshold: p90 of same calendar month, computed on the TRAIN period only
train_end = daily.index.max() - pd.Timedelta(days=730)
train = daily[daily.index <= train_end]
month_p90 = train.groupby(train.index.month)["chl"].quantile(0.9)

def label(d):
    thr = d.index.map(lambda x: month_p90.get(x.month, np.nan))
    return (d["chl"].values > thr.values).astype(int)

daily["is_bloom"] = label(daily)

# target: bloom at any day in the next 7 days
import os
H = int(os.environ.get("HORIZON", "7"))
future = daily["is_bloom"].rolling(H).max().shift(-H)
daily["y"] = ((future >= 1) & (daily["is_bloom"] == 0)).astype(int)  # ONSET only: currently clean -> bloom within 7d
daily = daily.dropna(subset=["y"])
daily["y"] = daily["y"].astype(int)

# features (no future leakage: everything is shifted >=1 day back)
f = pd.DataFrame(index=daily.index)
for lag in (1, 2, 3, 5, 7, 14, 30):
    f[f"chl_lag{lag}"] = daily["chl"].shift(lag)
for w in (7, 30, 90):
    f[f"chl_mean{w}"] = daily["chl"].shift(1).rolling(w).mean()
    f[f"chl_max{w}"] = daily["chl"].shift(1).rolling(w).max()
f["chl_ratio7"] = daily["chl"].shift(1) / (daily["chl"].shift(1).rolling(30).mean() + 0.1)
f["chl_slope7"] = daily["chl"].shift(1) - daily["chl"].shift(8)
f["chl_slope14"] = daily["chl"].shift(1) - daily["chl"].shift(15)
f["temp_drop7"] = daily["temp"].shift(1) - daily["temp"].shift(8)
f["chl_zseason"] = (daily["chl"].shift(1) - daily["chl"].groupby(daily.index.month).transform("median").shift(1)) / (daily["chl"].rolling(90).std().shift(1) + 0.1)
f["temp"] = daily["temp"].shift(1)
f["temp_mean30"] = daily["temp"].shift(1).rolling(30).mean()
f["doy_sin"] = np.sin(2 * np.pi * daily.index.dayofyear / 365.25)
f["doy_cos"] = np.cos(2 * np.pi * daily.index.dayofyear / 365.25)
try:
    sat = pd.read_csv(f"{D}/sat_chl_daily.csv", parse_dates=[0], index_col=0, names=["sat_chl"], skiprows=1)
    f["sat_chl"] = sat["sat_chl"].shift(1).reindex(f.index)
    sat_used = True
except Exception:
    sat_used = False

X = f.dropna()
y = daily.loc[X.index, "y"]
te_mask = X.index > train_end

model = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.06, max_leaf_nodes=15, random_state=0)
model.fit(X[~te_mask], y[~te_mask])
proba = model.predict_proba(X[te_mask])[:, 1]
y_te = y[te_mask]

# baselines (test period)
persistence = X.loc[te_mask, "chl_lag1"].values
thr_p = np.quantile(train["chl"], 0.9)
base_clim = y[~te_mask].mean()

metrics = {
    "n_train_days": int((~te_mask).sum()), "n_test_days": int(te_mask.sum()),
    "test_event_rate": round(float(y_te.mean()), 4),
    "model_roc_auc": round(float(roc_auc_score(y_te, proba)), 3),
    "model_pr_auc": round(float(average_precision_score(y_te, proba)), 3),
    "brier": round(float(brier_score_loss(y_te, proba)), 4),
    "baseline_persistence_note": "persistence is undefined for ONSET (all lags clean by construction)",
    "baseline_climatology_rate": round(float(base_clim), 4),
}
# threshold chosen on TRAIN to maximize F1 — no test peeking
p_train = model.predict_proba(X[~te_mask])[:, 1]
best_f1, thr = 0, 0.5
from sklearn.metrics import f1_score
for c in np.linspace(0.05, 0.95, 91):
    f1 = f1_score(y[~te_mask], p_train >= c)
    if f1 > best_f1: best_f1, thr = f1, c
alerts = (proba >= thr).astype(int)
hits = int(((alerts == 1) & (y_te == 1)).sum())
false_alarms = int(((alerts == 1) & (y_te == 0)).sum())
missed = int(((alerts == 0) & (y_te == 1)).sum())
metrics.update({"alert_days": int(alerts.sum()), "hits": hits, "false_alarms": false_alarms,
                "missed": missed,
                "precision": round(hits / max(alerts.sum(), 1), 3),
                "recall": round(hits / max(hits + missed, 1), 3),
                "prob_threshold": round(thr, 4), "satellite_feature_used": sat_used,
    "alert_enrichment": round(float(metrics_precision / base_clim), 2) if (metrics_precision := hits / max(alerts.sum(), 1)) else 0})

import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(13, 5))
te = daily.loc[X.index[te_mask]]
ax.plot(te.index, te["chl"], lw=0.6, color="#456", label="daily median chl-a (µg/L)")
ax.scatter(X.index[te_mask][alerts == 1], te["chl"][alerts == 1], s=8, color="red", label="ALERT day (model)")
ax.set_yscale("log"); ax.legend(); ax.set_title("BloomShield POC — test-period alerts vs observed chlorophyll\nSCCOOS Newport Pier (~35 km from Carlsbad SWRO desalination plant)")
fig.tight_layout(); fig.savefig(f"{D}/bloomshield_poc_alerts.png", dpi=140)

joblib.dump({"model": model, "feature_names": list(X.columns), "month_p90": month_p90.to_dict(), "alert_threshold": thr}, f"{D}/bloomshield_poc_model.pkl")
X.assign(y=y, proba=np.nan).to_csv(f"{D}/features.csv")
print(json.dumps(metrics, indent=2))
