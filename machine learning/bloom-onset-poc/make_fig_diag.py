"""Two-panel original figure: permutation importance and episode lead times."""
import json
import sys

sys.path.insert(0, "/root/bloomshield Latest/machine learning/bloom-onset-poc")

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import permutation_importance

import train_champion as tc

plt.rcParams.update({
    "font.size": 7, "font.family": "serif", "font.serif": ["DejaVu Serif"],
    "axes.linewidth": 0.5, "lines.linewidth": 0.8, "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02, "xtick.labelsize": 6, "ytick.labelsize": 6,
    "axes.labelsize": 7, "legend.fontsize": 6,
})

sites = tc.load_sites()
mp = tc.pooled_p90(sites)
d = sites["newport"]
y, bloom = tc.labels(d, mp)
X = tc.build_features(d, mp)
ok = X.notna().all(axis=1)
X, y, bloom = X[ok], y[ok], bloom[ok]
Xtr, ytr = X[X.index <= tc.CUTOFF], y[X.index <= tc.CUTOFF]
Xte, yte = X[X.index > tc.CUTOFF], y[X.index > tc.CUTOFF]

clf = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0, max_iter=400,
                                     max_leaf_nodes=31, min_samples_leaf=40, random_state=0).fit(Xtr, ytr)
p = clf.predict_proba(Xte)[:, 1]
r = permutation_importance(clf, Xte, yte, scoring="roc_auc", n_repeats=20, random_state=0)
order = np.argsort(r.importances_mean)[::-1][:9]
names = [X.columns[i] for i in order]
vals = r.importances_mean[order]
err = r.importances_std[order]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 1.95),
                               gridspec_kw={"width_ratios": [1.05, 1.0]})
fig.subplots_adjust(wspace=0.45, bottom=0.26)

ax1.barh(range(len(names))[::-1], vals, xerr=err, color="0.35", height=0.62,
         error_kw={"lw": 0.6, "capsize": 1.6})
ax1.set_yticks(range(len(names))[::-1])
ax1.set_yticklabels(names)
ax1.set_xlabel("AUC drop when permuted")
ax1.set_xlim(0, max(vals + err) * 1.18)
ax1.tick_params(axis="y", length=0)
for s in ("top", "right"):
    ax1.spines[s].set_visible(False)

# confusion matrix at the operating point
a = (p >= 0.09).astype(int)
tp = int(((a == 1) & (yte.values == 1)).sum()); fp = int(((a == 1) & (yte.values == 0)).sum())
fn = int(((a == 0) & (yte.values == 1)).sum()); tn = int(((a == 0) & (yte.values == 0)).sum())
cm = np.array([[tp, fn], [fp, tn]])
ax2.imshow(cm, cmap="Greys", vmin=0, vmax=cm.max() * 1.25, aspect="auto")
for (i, j), v in np.ndenumerate(cm):
    ax2.text(j, i, f"{v}", ha="center", va="center", fontsize=8,
             color="white" if v > cm.max() * 0.6 else "black")
ax2.set_xticks([0, 1]); ax2.set_xticklabels(["alert", "no alert"])
ax2.set_yticks([0, 1]); ax2.set_yticklabels(["onset", "no onset"])
ax2.set_xlabel("system")
ax2.set_ylabel("truth")
ax2.tick_params(length=0)
for sp in ax2.spines.values():
    sp.set_visible(False)
ax2.set_title("holdout, 9\\% cut", fontsize=6.8, pad=3)

fig.savefig("/root/bloomshield Latest/docs/SeniorProject/TermPaper/figures/fig_diag.pdf")
json.dump({"importance": dict(zip(names, [round(float(v), 4) for v in vals])),
           "cm": {"tp": tp, "fp": fp, "fn": fn, "tn": tn}},
          open("/root/bloomshield Latest/machine learning/bloom-onset-poc/reports_diag.json", "w"), indent=1)
print("wrote fig_diag.pdf")
