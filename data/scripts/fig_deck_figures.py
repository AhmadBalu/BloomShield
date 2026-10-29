#!/usr/bin/env python3
"""Presentation-scale figures for the senior-project deck, in the PRODUCT's own palette.

WHY NOT THE EXISTING PNGs: docs/figures/*.png are research figures (2310-3000 px wide) whose axis
labels are ~9 pt on a 16.5 in canvas - about 4 pt once placed at slide width. These figures carry the
same measured numbers, re-plotted at the size they will actually be read.

PALETTE: taken from the deployed product's stylesheet, webapp/src/app/globals.css - it is a LIGHT
warm theme (bg #faf9f5, panels #ffffff, terracotta accent #c96442, warm rules #e7e4da), not the dark
palette this deck was first built with. Type matches the product too: P052 (the URW Palatino clone,
i.e. the product's "Palatino Linotype" fallback) for headings, IBM Plex Sans for labels, IBM Plex
Mono for numbers.

EVERY NUMBER IS COPIED FROM A COMMITTED MEASUREMENT, never re-derived:
  IMPORTANCE -> data/scripts/fig_strongest_features.py (Tampa frozen holdout, permutation importance
                as dAUC when the feature is shuffled)
  AUTOCORR   -> docs/research/EVIDENCE_LEDGER.md E66 (Newport pier in-situ 0.830; Tampa satellite
                box-mean 0.311; 21.2% mean valid-pixel fraction)
  NULL       -> machine learning/case_studies/CASE_STUDY_SAUDI_GULF.md (ocean-masked chl-only
                holdout, 217 days: model 0.545 against 0.614 persistence)
  GANTT      -> the project Gantt document (tasks, three module swimlanes) with the phase durations
                from Feasibility Study section 9 (13-14 week build window + report tail)
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = Path("/root/bloomshield Latest/docs/SeniorProject/figures")
OUT.mkdir(parents=True, exist_ok=True)

# ---- product tokens (webapp/src/app/globals.css) ----
BG = "#faf9f5"
PANEL = "#ffffff"
SOFT = "#f5f3ee"
LINE = "#e7e4da"
INK = "#1f1e1d"
SOFT_INK = "#3d3b38"
MUTED = "#6f6d66"
ACCENT = "#c96442"
ACCENT_SOFT = "#f3e3dc"
BLUE = "#3f6d9e"
GREEN = "#4a7a5c"
AMBER = "#b07d2b"
RED = "#a8443a"

SERIF = fm.FontProperties(fname="/usr/share/fonts/opentype/urw-base35/P052-Roman.otf")
SERIF_B = fm.FontProperties(fname="/usr/share/fonts/opentype/urw-base35/P052-Bold.otf")

plt.rcParams.update({
    "font.family": "IBM Plex Sans",
    "figure.facecolor": BG,
    "axes.facecolor": PANEL,
    "savefig.facecolor": BG,
    "text.color": INK,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": INK,
    "axes.edgecolor": LINE,
})


def title(ax_or_fig, text, size=15, loc="left", y=None, x=None):
    kw = {"fontproperties": SERIF_B, "fontsize": size, "color": INK}
    if hasattr(ax_or_fig, "set_title"):
        ax_or_fig.set_title(text, loc=loc, pad=10, **kw)
    else:
        ax_or_fig.text(x, y, text, **kw)


# ================================================================ figure 1: importance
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
fig.subplots_adjust(left=0.335, right=0.975, top=0.84, bottom=0.14)
labels = [r[0] for r in IMPORTANCE][::-1]
vals = [r[1] for r in IMPORTANCE][::-1]
kind = [r[2] for r in IMPORTANCE][::-1]
bars = ax.barh(range(len(vals)), vals, height=0.6,
               color=[ACCENT if k == "own" else "#c9c4b6" for k in kind])
for b, v in zip(bars, vals):
    ax.text(v + 0.0012, b.get_y() + b.get_height()/2, f"{v:+.4f}", va="center", ha="left",
            fontsize=12, color=SOFT_INK, family="IBM Plex Mono")
ax.set_yticks(range(len(labels)))
ax.set_yticklabels(labels, fontsize=13, color=INK)
ax.set_xlim(0, 0.0665)
ax.set_xticks([0, 0.02, 0.04, 0.06])
ax.tick_params(axis="x", labelsize=11.5, colors=MUTED)
ax.set_xlabel("permutation importance — fall in AUC when the feature is shuffled",
              fontsize=11.5, color=MUTED, labelpad=8)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(LINE)
ax.grid(axis="x", color=LINE, lw=0.7)
ax.set_axisbelow(True)
ax.legend(handles=[Line2D([], [], marker="s", ls="", ms=9, color=ACCENT, label="the plant's own record"),
                   Line2D([], [], marker="s", ls="", ms=9, color="#c9c4b6", label="external physical signal")],
          loc="lower right", frameon=False, fontsize=11.5, labelcolor=SOFT_INK, handletextpad=0.5)
title(ax, "What actually predicts the onset", size=15)
fig.savefig(OUT / "deck_feature_importance.png")
plt.close(fig)
print("wrote", OUT / "deck_feature_importance.png")

# ================================================================ figure 2: forecastability + the null
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.0), dpi=200,
                               gridspec_kw={"width_ratios": [1, 1.15]})
fig.subplots_adjust(left=0.115, right=0.975, top=0.80, bottom=0.20, wspace=0.42)

# a - lag-1 autocorrelation
names = ["in-situ\npier series", "daily satellite\nbox mean"]
vals = [0.830, 0.311]
cols = [GREEN, "#c9c4b6"]
b1 = ax1.bar([0, 1], vals, color=cols, width=0.55)
for b, v in zip(b1, vals):
    ax1.text(b.get_x()+b.get_width()/2, v+0.03, f"{v:.3f}", ha="center", fontsize=17,
             color=INK, family="IBM Plex Mono", fontweight="bold")
ax1.set_xticks([0, 1]); ax1.set_xticklabels(names, fontsize=11.5, color=INK)
ax1.set_ylim(0, 1.0); ax1.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax1.tick_params(axis="y", labelsize=11, colors=MUTED)
ax1.set_ylabel("lag-1 autocorrelation", fontsize=11.5, color=MUTED, labelpad=6)
for sp in ("top", "right"): ax1.spines[sp].set_visible(False)
ax1.spines["left"].set_color(LINE); ax1.spines["bottom"].set_color(LINE)
ax1.grid(axis="y", color=LINE, lw=0.7); ax1.set_axisbelow(True)
title(ax1, "a   does the series remember?", size=13.5)

# b - the null
labels2 = ["the model", "persistence\nbaseline"]
vals2 = [0.545, 0.614]
b2 = ax2.bar([0, 1], vals2, color=[ACCENT, "#c9c4b6"], width=0.55)
for b, v in zip(b2, vals2):
    ax2.text(b.get_x()+b.get_width()/2, v+0.012, f"{v:.3f}", ha="center", fontsize=17,
             color=INK, family="IBM Plex Mono", fontweight="bold")
ax2.axhline(0.5, color=MUTED, ls=":", lw=1.1)
ax2.text(1.48, 0.515, "chance", fontsize=11, color=MUTED, va="bottom", ha="right")
ax2.annotate("below the persistence baseline", xy=(0.5, 0.588), xytext=(0.46, 0.663),
             fontsize=11, color=RED, ha="center",
             arrowprops=dict(arrowstyle="->", color=RED, lw=1.1,
                             shrinkA=1, shrinkB=2))
ax2.set_xticks([0, 1]); ax2.set_xticklabels(labels2, fontsize=11.5, color=INK)
ax2.set_ylim(0.4, 0.70); ax2.set_yticks([0.4, 0.5, 0.6, 0.7])
ax2.tick_params(axis="y", labelsize=11, colors=MUTED)
ax2.set_ylabel("AUC", fontsize=11.5, color=MUTED, labelpad=6)
for sp in ("top", "right"): ax2.spines[sp].set_visible(False)
ax2.spines["left"].set_color(LINE); ax2.spines["bottom"].set_color(LINE)
ax2.grid(axis="y", color=LINE, lw=0.7); ax2.set_axisbelow(True)
title(ax2, "b   satellite-only, 217 Gulf days", size=13.5)
title(fig, "The in-situ record is load-bearing — and we publish the case where we lose",
      size=15, x=0.012, y=0.955)
fig.savefig(OUT / "deck_null_comparison.png")
plt.close(fig)
print("wrote", OUT / "deck_null_comparison.png")

# ================================================================ figure 3: gantt
LANES = [
    ("Project-wide", [
        ("Planning and feasibility study", 0, 2, False),
        ("Requirements and specs", 2, 4, False),
        ("Architecture and interfaces", 4, 5, False)]),
    ("M1  \u00b7  Data and bloom-risk model  \u00b7  Balubaid", [
        ("Requirements and ingestion", 4, 7, False),
        ("Fusion model and decision rule", 7, 11, True),
        ("Validation and back-testing", 11, 13, False)]),
    ("M2  \u00b7  Buoy and sensing hardware  \u00b7  Fouad", [
        ("Design and rig set-up", 4, 8, True),
        ("Firmware and sensor control", 8, 11, True),
        ("Bench trials and power budget", 11, 13, True)]),
    ("M3  \u00b7  Dashboard and business  \u00b7  Alkhalili", [
        ("Requirements and dashboard", 4, 9, False),
        ("Alerts and operator trigger", 9, 11, False),
        ("Cost model and market sizing", 11, 12, False)]),
    ("Integration and testing  \u00b7  all members", [
        ("Module integration and testing", 11, 13, False),
        ("Acceptance testing and fixes", 13, 14, False),
        ("Final report and rehearsal", 14, 16, False)]),
]
rows = []
for lane, tasks in LANES:
    rows.append(("lane", lane, 0, 0, False))
    for t in tasks:
        rows.append(("task", t[0], t[1], t[2], t[3]))
n = len(rows)
fig, ax = plt.subplots(figsize=(8.8, 3.9), dpi=200)
fig.subplots_adjust(left=0.40, right=0.995, top=0.975, bottom=0.135)
# lane banding, so the three module swimlanes read as groups
band_y, li = [], 0
for i, (kind, text, a, b, crit) in enumerate(rows):
    y = n - 1 - i
    if kind == "lane":
        band_y.append([y, y])
    elif band_y:
        band_y[-1][1] = y
for top_y, bot_y in band_y:
    li += 1
    ax.axhspan(bot_y - 0.40, top_y + 0.44, color=SOFT if li % 2 else "#fdfcfa", zorder=0)
for i, (kind, text, a, b, crit) in enumerate(rows):
    y = n - 1 - i
    if kind == "lane":
        ax.annotate(text, xy=(0, y), xycoords=("axes fraction", "data"), xytext=(-0.02, 0),
                    textcoords="offset points", ha="right", va="center",
                    fontproperties=SERIF_B, fontsize=11.5, color=INK, annotation_clip=False)
    else:
        ax.barh(y, b - a, left=a, height=0.44, color=ACCENT if crit else BLUE, edgecolor="none", zorder=3)
        ax.annotate(text, xy=(0, y), xycoords=("axes fraction", "data"), xytext=(-0.05, 0),
                    textcoords="offset points", ha="right", va="center", fontsize=11.5,
                    color=MUTED, annotation_clip=False)
ax.set_yticks([])
ax.set_xlim(0, 16.4); ax.set_ylim(-0.75, n - 0.25)
ax.set_xticks([0, 4, 8, 12, 16])
ax.set_xticklabels([str(w) for w in (0, 4, 8, 12, 16)], fontsize=11, color=MUTED)
ax.set_xlabel("weeks from the start of the build window", fontsize=10.5, color=MUTED, labelpad=6)
for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(LINE)
ax.grid(axis="x", color=LINE, lw=0.7); ax.set_axisbelow(True)

ax.legend(handles=[Line2D([], [], marker="s", ls="", ms=8, color=ACCENT, label="critical path"),
                   Line2D([], [], marker="s", ls="", ms=8, color=BLUE, label="planned work")],
          loc="upper right", frameon=False, fontsize=10, labelcolor=SOFT_INK,
          handletextpad=0.45, ncol=2)
fig.savefig(OUT / "deck_gantt.png")
plt.close(fig)
print("wrote", OUT / "deck_gantt.png")


# ================================================================ figure 4: programme overview
# Five lanes, one bar each - the SHAPE of the plan, for the slide. The full task-level chart
# (deck_gantt.png) is the full-screen reference.
PROGRAMME = [
    ("Project-wide\nplanning and design", 0, 5, None),
    ("M1  \u00b7  Data and bloom-risk model", 4, 13, (7, 11)),
    ("M2  \u00b7  Buoy and sensing hardware", 4, 13, (4, 13)),
    ("M3  \u00b7  Dashboard and business case", 4, 12, None),
    ("Integration and testing", 11, 16, None),
]
fig, ax = plt.subplots(figsize=(8.6, 3.5), dpi=200)
fig.subplots_adjust(left=0.385, right=0.985, top=0.86, bottom=0.20)
for i, (name, a, b, crit) in enumerate(PROGRAMME):
    y = len(PROGRAMME) - 1 - i
    ax.barh(y, b - a, left=a, height=0.46, color=BLUE, edgecolor="none", zorder=3)
    if crit:
        ax.barh(y, crit[1] - crit[0], left=crit[0], height=0.46, color=ACCENT, edgecolor="none",
                zorder=4)
    ax.annotate(name, xy=(0, y), xycoords=("axes fraction", "data"), xytext=(-0.03, 0),
                textcoords="offset points", ha="right", va="center", fontsize=11.5,
                color=INK, annotation_clip=False)
ax.set_yticks([])
ax.set_xlim(0, 16.4); ax.set_ylim(-0.7, len(PROGRAMME) - 0.3)
ax.set_xticks([0, 4, 8, 12, 16])
ax.set_xticklabels([str(w) for w in (0, 4, 8, 12, 16)], fontsize=12, color=MUTED)
ax.set_xlabel("weeks from the start of the build window", fontsize=11, color=MUTED, labelpad=6)
for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(LINE)
ax.grid(axis="x", color=LINE, lw=0.8); ax.set_axisbelow(True)
ax.legend(handles=[Line2D([], [], marker="s", ls="", ms=9, color=ACCENT, label="critical path"),
                   Line2D([], [], marker="s", ls="", ms=9, color=BLUE, label="planned work")],
          loc="lower right", frameon=False, fontsize=11, labelcolor=SOFT_INK,
          handletextpad=0.5, ncol=2, bbox_to_anchor=(1.0, 1.0))
fig.savefig(OUT / "deck_gantt_overview.png")
plt.close(fig)
print("wrote", OUT / "deck_gantt_overview.png")
