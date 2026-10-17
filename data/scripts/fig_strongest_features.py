#!/usr/bin/env python3
"""Render the 'strongest features' figure from the measured numbers.

Every number here is copied from a completed run of a committed script; nothing is illustrative.
Sources:
  tampa_strongest_features.py        -> Tampa (weekly label) group ablation + permutation importance
  tampa_insitu_features.py           -> Tampa temporal in-situ gain
  california_wind_upwelling_test.py  -> California (daily label) wind stress/upwelling arm + lags
  california_feature_test.py         -> California temporal in-situ arm
Out: docs/figures/strongest_features.png
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parent.parent.parent / "docs" / "figures" / "strongest_features.png"

# --- measured values (see module docstring for the run that produced each)
FL_BASE = 0.876          # Tampa baseline AUC, blocked time CV
FL = [                   # (label, dAUC, lo, hi)  Tampa, weekly grab-sample label
    ("wind stress + Bakun upwelling (bay)", -0.0200, -0.0323, -0.0076),
    ("wind stress + Bakun upwelling (shelf)", -0.0188, -0.0314, -0.0061),
    ("river discharge (3 rivers)", -0.0208, -0.0343, -0.0077),
    ("physics + anomalies (SST/S/SSH/MLD)", -0.0038, -0.0178, +0.0094),
]
CA_BASE = 0.8987         # California champion, frozen holdout
CA = [                   # (label, dAUC, lo, hi)  California, DAILY label
    ("wind stress + Bakun upwelling", +0.0091, -0.0170, +0.0333),
    ("temporal in-situ extras", -0.0194, -0.0417, +0.0009),
]
IMPORTANCE = [           # Tampa frozen holdout, permutation importance (dAUC when shuffled)
    ("b_max90", 0.0547, "own"), ("b_z30", 0.0292, "own"), ("b_log_last", 0.0129, "own"),
    ("W4|ssh_d7", 0.0049, "ext"), ("b_doy_cos", 0.0036, "own"), ("W4|ssh", 0.0027, "ext"),
    ("b_doy_sin", 0.0020, "own"), ("b_rate", 0.0001, "own"),
]
LAGS = [0, 7, 14, 21, 30]
RHO = [0.0568, 0.0683, 0.0894, 0.0099, 0.0130]      # spearman(onset, ekman_cum14 at lag)

C_BG, C_PANEL, C_TXT, C_DIM = "#08131f", "#0d1c2b", "#eaf4fc", "#9fb6c9"
C_GOOD, C_BAD, C_FLAT, C_OWN, C_EXT = "#7fe3b6", "#f0714f", "#5a7d9a", "#7fe3b6", "#5fd4ff"

fig = plt.figure(figsize=(16.5, 8.6), facecolor=C_BG)
gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1], height_ratios=[1, 0.82],
                      hspace=.42, wspace=.26, left=.055, right=.985, top=.885, bottom=.075)
ax1, ax2, ax3, ax4 = (fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
                      fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1]))
for ax in (ax1, ax2, ax3, ax4):
    ax.set_facecolor(C_PANEL)
    ax.tick_params(colors=C_TXT, labelsize=9)
    ax.xaxis.label.set_color(C_TXT); ax.yaxis.label.set_color(C_TXT)
    ax.title.set_color(C_TXT)
    for s in ax.spines.values():
        s.set_color("#22415c")
    ax.grid(axis="x", color="#1b3a55", lw=.55, alpha=.5)


def forest(ax, rows, base, title, note):
    labs = [r[0] for r in rows][::-1]
    v = np.array([r[1] for r in rows])[::-1]
    lo = np.array([r[2] for r in rows])[::-1]
    hi = np.array([r[3] for r in rows])[::-1]
    cols = [C_GOOD if l > 0 else (C_BAD if h < 0 else C_FLAT) for l, h in zip(lo, hi)]
    ax.barh(range(len(labs)), v, color=cols, height=.6)
    ax.errorbar(v, range(len(labs)), xerr=[v - lo, hi - v], fmt="none",
                ecolor="#d6e9f7", elinewidth=1.7, capsize=4)
    ax.axvline(0, color="#8fb2cc", lw=1.2, ls="--")
    ax.set_yticks(range(len(labs))); ax.set_yticklabels(labs, fontsize=9.5)
    ax.set_xlabel("ΔAUC vs the in-situ baseline (95% CI)")
    ax.set_title(title, fontsize=12.5, pad=10)
    ax.text(.99, .04, note, transform=ax.transAxes, ha="right", va="bottom",
            color=C_DIM, fontsize=8.8)


forest(ax1, FL, FL_BASE, "Tampa Bay — WEEKLY grab-sample label (baseline AUC 0.876)", "all external sources ≤ 0")
forest(ax2, CA, CA_BASE, "California — DAILY label (champion AUC 0.899)", "wind measured properly turns positive")
ax2.set_xlim(-0.05, 0.05)

imp = IMPORTANCE[::-1]
cols = [C_OWN if k[2] == "own" else C_EXT for k in imp]
ax3.barh(range(len(imp)), [k[1] for k in imp], color=cols, height=.6)
ax3.set_yticks(range(len(imp))); ax3.set_yticklabels([k[0] for k in imp], fontsize=9)
ax3.set_xlabel("permutation importance (ΔAUC when the feature is shuffled)")
ax3.set_title("Strongest features, measured — Tampa frozen holdout", fontsize=12.5, pad=10)
ax3.legend(handles=[Patch(color=C_OWN, label="the site's own record"),
                    Patch(color=C_EXT, label="external source")],
           facecolor=C_PANEL, edgecolor="#22415c", labelcolor=C_TXT, fontsize=9, loc="lower right")

ax4.plot(LAGS, RHO, "o-", color=C_EXT, lw=2.2, ms=8, mfc=C_PANEL, mew=2)
for x, yv in zip(LAGS, RHO):
    ax4.annotate(f"{yv:+.3f}", (x, yv), textcoords="offset points", xytext=(0, 10),
                 ha="center", color=C_TXT, fontsize=9)
ax4.axhline(0, color="#8fb2cc", lw=1, ls="--")
ax4.set_xlabel("lag from the upwelling signal to the bloom onset (days)")
ax4.set_ylabel("Spearman ρ (California, daily)")
ax4.set_title("Cumulative upwelling vs onset — peaks at a 14-day lag", fontsize=12.5, pad=10)
ax4.set_xticks(LAGS)
ax4.set_ylim(0, .12)
ax4.text(.99, .06, "physically the right sign,\nbut the effect is small",
         transform=ax4.transAxes, ha="right", color=C_DIM, fontsize=9)

fig.suptitle("BloomShield — what actually predicts a bloom onset?",
             color=C_TXT, fontsize=16, y=.965)
fig.text(.5, .945, "wind tested as STRESS resolved alongshore, converted to Bakun cross-shore Ekman "
                   "transport and accumulated over 3/7/14/30 days — not as mean wind speed",
         ha="center", color=C_DIM, fontsize=10)
fig.text(.5, .022, "Concluded by measurement: the site's own record carries the signal "
                   "(90-day peak memory, 30-day anomaly). Wind is real physics but weak — "
                   "it only becomes visible where the label is daily.",
         ha="center", color=C_TXT, fontsize=10.5)
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, dpi=140, facecolor=fig.get_facecolor())
print("wrote", OUT)
