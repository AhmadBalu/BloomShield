"""One two-panel evaluation figure (cost sweep, reliability) at full text width."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression

import train_champion as tc

plt.rcParams.update({
    "font.size": 7.5, "axes.labelsize": 7.5, "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8, "legend.fontsize": 6.2, "axes.linewidth": 0.6,
    "lines.linewidth": 1.0,
    "figure.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "font.family": "serif", "font.serif": ["DejaVu Serif"],
})

VAL = pd.Timestamp("2023-08-11")
sites = tc.load_sites()
mp90 = tc.pooled_p90(sites)
d = sites["newport"]
y, _ = tc.labels(d, mp90)
X = tc.build_features(d, mp90)
ok = X.notna().all(axis=1)
X, y = X[ok], y[ok]
Xte, yte = X[X.index > tc.CUTOFF], y[X.index > tc.CUTOFF]
yy = yte.values
npos = int(yy.sum())

def gbm():
    return HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=400,
                                          max_leaf_nodes=31, min_samples_leaf=40, random_state=0)

clf = gbm().fit(X[X.index <= tc.CUTOFF], y[X.index <= tc.CUTOFF])
p = clf.predict_proba(Xte)[:, 1]

# Decision layer operates on calibrated probabilities (isotonic map fitted on the
# withheld validation year, never on the holdout).
Xfit, yfit = X[X.index <= VAL], y[X.index <= VAL]
Xval, yval = X[(X.index > VAL) & (X.index <= tc.CUTOFF)], y[(X.index > VAL) & (X.index <= tc.CUTOFF)]
iso = IsotonicRegression(out_of_bounds="clip", y_min=0.0, y_max=1.0).fit(
    gbm().fit(Xfit, yfit).predict_proba(Xval)[:, 1], yval.values)
p_cal = iso.predict(p)

def cost(alert, r, m):
    hit = int(((alert == 1) & (yy == 1)).sum())
    miss = int(((alert == 0) & (yy == 1)).sum())
    return r * int(alert.sum()) + (1 - m) * hit + miss

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.95, 1.72))
fig.subplots_adjust(wspace=0.34, bottom=0.26)

rs = np.round(np.arange(0.01, 0.51, 0.01), 2)
for m, style, col in ((1.0, "-", "black"), (0.5, "--", "0.35")):
    ax1.plot(rs, [cost((p_cal >= r / m).astype(int), r, m) for r in rs], style, color=col,
             label=f"calibrated rule, m={m:g}")
always = np.array([cost(np.ones(len(yy), dtype=int), r, 1.0) for r in rs], float)
always[always > 118] = np.nan
ax1.plot(rs, always, "-.", color="0.55", label="always act, m=1")
ax1.axhline(npos, color="0.55", lw=0.9, ls=(0, (1, 1.6)), label="never act")
ax1.axvline(0.09, color="0.85", lw=0.6, zorder=0)
ax1.set_xlabel("alarm-to-miss cost ratio  $r$")
ax1.set_ylabel("holdout cost (miss = 1)")
ax1.set_xlim(0, 0.5); ax1.set_ylim(0, 120)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=2, frameon=False,
           handlelength=1.8, columnspacing=1.0, borderaxespad=0)

Xfit, yfit = X[X.index <= VAL], y[X.index <= VAL]
Xval, yval = X[(X.index > VAL) & (X.index <= tc.CUTOFF)], y[(X.index > VAL) & (X.index <= tc.CUTOFF)]
iso = IsotonicRegression(out_of_bounds="clip", y_min=0.0, y_max=1.0).fit(
    gbm().fit(Xfit, yfit).predict_proba(Xval)[:, 1], yval.values)
p_cal = iso.predict(p)

def bins(pp, k=8):
    q = np.quantile(pp, np.linspace(0, 1, k + 1)); q[0], q[-1] = -0.01, 1.01
    idx = np.clip(np.digitize(pp, q[1:-1]), 0, k - 1)
    xs, ys = [], []
    for b in range(k):
        s = idx == b
        if s.sum() >= 10:
            xs.append(pp[s].mean()); ys.append(yy[s].mean())
    return np.array(xs), np.array(ys)

ax2.plot([0, 1], [0, 1], color="0.6", lw=0.7, ls="--", label="perfect")
for pp, lab, mk, col, fill in ((p, "raw score", "o", "black", "white"),
                               (p_cal, "isotonic", "s", "0.35", "0.35")):
    xs, ys = bins(pp)
    ax2.plot(xs, ys, marker=mk, ms=3.2, lw=0.9, color=col, mfc=fill, label=lab)
ax2.set_xlabel("predicted onset probability")
ax2.set_ylabel("observed onset rate")
_xs_all = np.concatenate([bins(p)[0], bins(p_cal)[0]])
_ys_all = np.concatenate([bins(p)[1], bins(p_cal)[1]])
_xmax = max(0.55, float(np.nanmax(_xs_all)) * 1.06)
_ymax = max(0.55, float(np.nanmax(_ys_all)) * 1.10)
ax2.set_xlim(0, _xmax); ax2.set_ylim(0, _ymax)
ax2.set_aspect("equal", adjustable="box")
ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=3, frameon=False,
           handlelength=1.8, columnspacing=1.0, borderaxespad=0)

out = "/root/bloomshield Latest/docs/SeniorProject/TermPaper/figures/fig_eval.pdf"
fig.savefig(out)
print("wrote", out)
