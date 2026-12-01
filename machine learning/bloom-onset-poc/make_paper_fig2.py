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
    "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.2, "axes.linewidth": 0.5, "lines.linewidth": 0.8,
    "figure.dpi": 300, "savefig.bbox": None, "savefig.pad_inches": 0,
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

def cost(alert, r, m):
    hit = int(((alert == 1) & (yy == 1)).sum())
    miss = int(((alert == 0) & (yy == 1)).sum())
    return r * int(alert.sum()) + (1 - m) * hit + miss

fig = plt.figure(figsize=(3.71, 1.22))
ax1 = fig.add_axes([0.118, 0.480, 0.352, 0.480])
ax2 = fig.add_axes([0.615, 0.480, 0.310, 0.480])

rs = np.round(np.arange(0.01, 0.51, 0.01), 2)
for m, style, col in ((1.0, "-", "black"), (0.5, "--", "0.35")):
    ax1.plot(rs, [cost((p >= r / m).astype(int), r, m) for r in rs], style, color=col,
             label=f"forecast, m={m:g}")
always = np.array([cost(np.ones(len(yy), dtype=int), r, 1.0) for r in rs], float)
always[always > 118] = np.nan
ax1.plot(rs, always, "-.", color="0.55", label="always act, m=1")
ax1.axhline(npos, color="0.55", lw=0.9, ls=(0, (1, 1.6)), label="never act")
ax1.axvline(0.09, color="0.85", lw=0.6, zorder=0)
ax1.set_xlabel("alarm-to-miss ratio  $r$")
ax1.set_ylabel("holdout cost")
ax1.set_xlim(0, 0.5); ax1.set_ylim(0, 120)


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
    ax2.plot(xs, ys, marker=mk, ms=2.6, lw=0.9, color=col, mfc=fill, label=lab)
ax2.set_xlabel("predicted probability")
ax2.set_ylabel("observed rate")
_xs_all = np.concatenate([bins(p)[0], bins(p_cal)[0]])
_ys_all = np.concatenate([bins(p)[1], bins(p_cal)[1]])
_xmax = max(0.55, float(np.nanmax(_xs_all)) * 1.06)
_ymax = max(0.55, float(np.nanmax(_ys_all)) * 1.10)
ax2.set_xlim(0, _xmax); ax2.set_ylim(0, _ymax)
ax2.set_aspect("equal", adjustable="box")
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
fig.legend(h1 + h2, l1 + l2, loc="lower center", bbox_to_anchor=(0.5, 0.004), ncol=4,
           frameon=False, handlelength=1.1, columnspacing=0.6, borderaxespad=0,
           fontsize=5.8, labelspacing=0.25)

fig.canvas.draw()
r = fig.canvas.get_renderer()
W, H = fig.get_size_inches() * fig.dpi
for name, art in [("ax1.ylab", ax1.yaxis.label), ("ax1.xlab", ax1.xaxis.label),
                  ("ax2.ylab", ax2.yaxis.label), ("ax2.xlab", ax2.xaxis.label)]:
    bb = art.get_window_extent(r)
    print(f"{name}: x {bb.x0/W:.3f}..{bb.x1/W:.3f}  y {bb.y0/H:.3f}..{bb.y1/H:.3f}")
for i, leg in enumerate(fig.legends):
    bb = leg.get_window_extent(r)
    print(f"legend{i}: x {bb.x0/W:.3f}..{bb.x1/W:.3f}  y {bb.y0/H:.3f}..{bb.y1/H:.3f}")

out = "/root/bloomshield Latest/docs/SeniorProject/TermPaper/figures/fig_eval.pdf"
fig.savefig(out)
print("wrote", out)
