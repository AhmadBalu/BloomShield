#!/usr/bin/env python3
"""Two presentation-scale figures for the senior-project defence deck.

WHY NOT THE EXISTING PNGs: docs/figures/strongest_features.png is a four-panel research figure
(2310x1204) whose axis labels are 9 pt on a 16.5-inch canvas. At slide width that renders at about
4 pt and is unreadable from the back of a room. These two figures carry the same measured numbers,
re-plotted at the size they will actually be seen, in the deck's own design tokens.

EVERY NUMBER IS COPIED FROM A COMMITTED MEASUREMENT, not re-derived:
  IMPORTANCE   -> data/scripts/fig_strongest_features.py (Tampa frozen holdout, permutation
                   importance as dAUC when the feature is shuffled)
  AUTOCORR     -> docs/research/EVIDENCE_LEDGER.md E66 (Newport pier in-situ 0.830; Tampa satellite
                   box-mean 0.311; 21.2% mean valid-pixel fraction)
  NULL         -> machine learning/case_studies/CASE_STUDY_SAUDI_GULF.md (ocean-masked chl-only
                   holdout, 217 days: model 0.545 against a 0.614 persistence baseline)
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = Path("/root/bloomshield Latest/docs/SeniorProject/figures")
OUT.mkdir(parents=True, exist_ok=True)

# ---- deck tokens (frontend/src/app/globals.css) ----
BG = "#06121a"
PANEL = "#0b1b26"
LINE = "#1d3644"
INK = "#e8f2f6"
MUTED = "#8aa4b2"
FAINT = "#5f7b8a"
CYAN = "#43e8d8"
TEAL = "#2fd0a0"
AMBER = "#ffb454"
RED = "#ff5d5d"

plt.rcParams.update({
    "font.family": "IBM Plex Sans",
    "figure.facecolor": BG,
    "axes.facecolor": PANEL,
    "savefig.facecolor": BG,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": INK,
    "axes.edgecolor": LINE,
})

# ---------------------------------------------------------------- figure 1
IMPORTANCE = [
    ("90-day rolling maximum", 0.0547, "own"),
    ("30-day anomaly", 0.0292, "own"),
    ("log of the last observation", 0.0129, "own"),
    ("sea-surface height, 7-day", 0.0049, "ext"),
    ("seasonal cosine", 0.0036, "own"),
    ("sea-surface height", 0.0027, "ext"),
    ("seasonal sine", 0.0020, "own"),
    ("rate of change", 0.0001, "own"),
]

fig, ax = plt.subplots(figsize=(7.6, 3.5), dpi=200)
fig.subplots_adjust(left=0.335, right=0.975, top=0.86, bottom=0.13)
labels = [r[0] for r in IMPORTANCE][::-1]
vals = [r[1] for r in IMPORTANCE][::-1]
kind = [r[2] for r in IMPORTANCE][::-1]
cols = [TEAL if k == "own" else FAINT for k in kind]
bars = ax.barh(range(len(vals)), vals, color=cols, height=0.62)
for i, (b, v) in enumerate(zip(bars, vals)):
    ax.text(v + 0.0012, b.get_y() + b.get_height() / 2, f"{v:+.4f}".replace("+0.0001", "+0.0001"),
            va="center", ha="left", fontsize=12, color=INK, family="IBM Plex Mono")
ax.set_yticks(range(len(labels)))
ax.set_yticklabels(labels, fontsize=13, color=INK)
ax.set_xlim(0, 0.0665)
ax.set_xticks([0, 0.02, 0.04, 0.06])
ax.tick_params(axis="x", labelsize=11.5, colors=MUTED)
ax.set_xlabel("permutation importance,  ΔAUC when the feature is shuffled",
              fontsize=12, color=MUTED, labelpad=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(LINE)
ax.grid(axis="x", color=LINE, lw=0.7, alpha=0.8)
ax.set_axisbelow(True)
ax.legend(handles=[Line2D([], [], marker="s", ls="", ms=9, color=TEAL, label="the plant's own record"),
                    Line2D([], [], marker="s", ls="", ms=9, color=FAINT, label="external physical input")],
          loc="lower right", frameon=False, fontsize=12, labelcolor=INK, handletextpad=0.5,
          borderpad=0.2, bbox_to_anchor=(1.0, -0.02))
fig.savefig(OUT / "deck_feature_importance.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 2
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.0), dpi=200,
                               gridspec_kw={"width_ratios": [1, 1.12], "wspace": 0.42})
fig.subplots_adjust(left=0.075, right=0.975, top=0.80, bottom=0.17)

# (a) forecastability: lag-1 autocorrelation
names = ["in-situ\npier series", "satellite\nbox mean"]
v = [0.830, 0.311]
b = ax1.bar(names, v, color=[TEAL, AMBER], width=0.52)
for r, val in zip(b, v):
    ax1.text(r.get_x() + r.get_width() / 2, val + 0.025, f"{val:.3f}", ha="center", fontsize=17,
             color=INK, family="IBM Plex Mono", fontweight="bold")
ax1.set_ylim(0, 1.0)
ax1.set_yticks([0, 0.5, 1.0])
ax1.tick_params(axis="y", labelsize=11, colors=MUTED)
ax1.tick_params(axis="x", labelsize=12, colors=INK, length=0)
ax1.set_ylabel("lag-1 autocorrelation", fontsize=11.5, color=MUTED, labelpad=6)
for s in ("top", "right"):
    ax1.spines[s].set_visible(False)
ax1.spines["left"].set_color(LINE); ax1.spines["bottom"].set_color(LINE)
ax1.grid(axis="y", color=LINE, lw=0.7, alpha=0.8); ax1.set_axisbelow(True)
ax1.set_title("a  forecastability", fontsize=12.5, color=CYAN, loc="left", pad=10)

# (b) the null: model against the persistence baseline
names2 = ["our model", "persistence\nbaseline"]
v2 = [0.545, 0.614]
b2 = ax2.bar(names2, v2, color=[RED, MUTED], width=0.52)
for r, val in zip(b2, v2):
    ax2.text(r.get_x() + r.get_width() / 2, val + 0.012, f"{val:.3f}", ha="center", fontsize=17,
             color=INK, family="IBM Plex Mono", fontweight="bold")
ax2.axhline(0.5, color=FAINT, lw=1.1, ls=(0, (4, 3)))
ax2.text(1.48, 0.5, "chance", fontsize=11, color=FAINT, va="center", ha="right")
ax2.set_ylim(0, 0.72)
ax2.set_yticks([0, 0.25, 0.5, 0.75])
ax2.tick_params(axis="y", labelsize=11, colors=MUTED)
ax2.tick_params(axis="x", labelsize=12, colors=INK, length=0)
ax2.set_ylabel("AUC", fontsize=11.5, color=MUTED, labelpad=6)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.spines["left"].set_color(LINE); ax2.spines["bottom"].set_color(LINE)
ax2.grid(axis="y", color=LINE, lw=0.7, alpha=0.8); ax2.set_axisbelow(True)
ax2.set_title("b  the null, on satellite-only data", fontsize=12.5, color=CYAN, loc="left", pad=10)
ax2.annotate("below the null", xy=(0, 0.545), xytext=(0.18, 0.40), fontsize=11.5, color=RED,
             arrowprops=dict(arrowstyle="->", color=RED, lw=1.1))

fig.savefig(OUT / "deck_null_comparison.png")
plt.close(fig)

print("wrote", OUT / "deck_feature_importance.png")
print("wrote", OUT / "deck_null_comparison.png")
