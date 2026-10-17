#!/usr/bin/env python3
"""Render the canonical HAB pipeline diagram, annotated with THIS PROJECT'S OWN measurements.

Every number on the figure is a measured result already recorded in the evidence ledger; nothing is
illustrative. Out: docs/figures/best_hab_pipeline.png
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent.parent / "docs" / "figures" / "best_hab_pipeline.png"
BG, PANEL, TXT, DIM = "#08131f", "#0d1c2b", "#eaf4fc", "#9fb6c9"
GREEN, BLUE, AMBER, RED = "#7fe3b6", "#5fd4ff", "#f0b95f", "#f0714f"

fig = plt.figure(figsize=(17.5, 10.6), facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100)
ax.axis("off"); ax.set_facecolor(BG)


def box(x, y, w, h, title, lines, edge, fill=PANEL, ts=11.5, ls=9.2, lw=1.9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.2",
                                fc=fill, ec=edge, lw=lw, zorder=2))
    ax.text(x + 1.4, y + h - 2.2, title, color=edge, fontsize=ts, fontweight="bold",
            va="top", ha="left", zorder=3)
    for i, ln in enumerate(lines):
        ax.text(x + 1.4, y + h - 4.9 - i * 2.35, ln, color=TXT if not ln.startswith("!") else DIM,
                fontsize=ls, va="top", ha="left", zorder=3)


def arrow(x1, y1, x2, y2, color=BLUE, lw=2.0, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, color=color,
                                 lw=lw, mutation_scale=17, zorder=4,
                                 connectionstyle=f"arc3,rad={rad}"))


ax.text(50, 97.2, "THE BEST HAB PIPELINE — as this project measured it, not as the literature lists it",
        color=TXT, fontsize=16.5, ha="center", fontweight="bold")
ax.text(50, 94.0, "Two products, never fused: fusion of these layers into one model measured at +0.001 / "
                  "−0.018 / −0.049 / −0.009 AUC — everything at or below zero",
        color=DIM, fontsize=10.2, ha="center")

# ---------------- STAGE A
ax.text(3, 89.3, "STAGE A — ONSET RISK  (the validated product)", color=GREEN, fontsize=13.5,
        fontweight="bold")
ax.add_patch(FancyBboxPatch((2.2, 24.0), 47.5, 63.5, boxstyle="round,pad=0.6,rounding_size=1.4",
                            fc="#0a1a28", ec=GREEN, lw=2.4, zorder=1))
box(3.6, 79.0, 44.7, 8.0, "1 · LABEL  —  what you are predicting",
    ["Species-level cell counts if you can get them (the label type where engineering paid: Tampa +0.040).",
     "Otherwise a SITE-RELATIVE seasonal percentile of the plant's own chlorophyll/turbidity.",
     "!Never a threshold pooled across sites: Newport p90 16.1 vs Santa Monica 49.3 mislabels ~20 days."],
    GREEN, ts=10.8)
box(3.6, 60.5, 44.7, 16.4, "2 · FEATURES  —  in measured order of value",
    ["(a) The site's own record, as MEMORY statistics — multi-scale rolling z-scores, peak memory",
     "      14-365 d, days-since-last-bloom, decline-from-peak, acceleration. STRONGEST family:",
     "      California permutation importance b_max90 +0.055, b_z30 +0.029, b_log_last +0.013.",
     "(b) MULTI-SITE POOLED TRAINING, every chlorophyll feature in units of that site-month's own",
     "      p90. Biggest measured gain: +0.057 AUC, +0.10 PR-AUC (0.8987 -> 0.9560).",
     "(c) CONTINUOUS in-situ cadence, daily or better (intake fluorometer / turbidity). Binding",
     "      constraint: a 7-day warning cannot come from a 14-day series (REPHY median gap 14 d).",
     "(d) Alongshore WIND STRESS -> Bakun cross-shore Ekman transport -> cumulative 3/7/14/30 d,",
     "      shelf box. Weak but correctly signed: +0.009 AUC, rho +0.089 at a 14-day lag. Daily only.",
     "(e) NOTHING ELSE. Satellite raw +0.001, derived -0.012, physics -0.018, nutrients -0.049,",
     "      meteorology -0.009 — every external source measured at or below zero on one site.",
     "!Wind as MONTHLY MEAN SPEED is not a feature; it is an error that reads as -0.019."],
    GREEN, ts=10.8)
box(3.6, 49.5, 44.7, 9.6, "3 · MODEL  —  gradient-boosted trees on tabular features",
    ["HistGradientBoosting, not deep learning. 176 bloom days is not a DL dataset, and this project",
     "has already produced the memorisation failure it predicts (in-sample 1.00 vs holdout 0.56).",
     "Deep learning becomes worth doing at Stage C, when labels exist at scale — not before."],
    GREEN, ts=10.8)
box(3.6, 35.0, 44.7, 13.0, "4 · VALIDATION  —  two views must agree, or it is not an improvement",
    ["Frozen time holdout  +  blocked time CV inside the train period  +  paired bootstrap CI.",
     "A gain that appears on the holdout and reverses on the inner CV is a contradiction: measured",
     "example, long-memory family +0.0269 holdout vs -0.0246 paired inner CV, both CIs excluding zero.",
     "!Multi-site pooling earned its place by winning BOTH views AND both labellings (+0.0830)."],
    GREEN, ts=10.8)
box(3.6, 24.8, 44.7, 8.6, "5 · DECISION  —  cost-loss, not F1",
    ["Platt calibration fitted on TRAIN out-of-fold predictions only (monotone; AUC must not move).",
     "Threshold from the cost ratio: p* = 1/(1+R). At R=10 -> 0.09 -> champion P .738 / R .615,",
     "pooled P .728 / R .756: same precision, +14 points of recall. That is the number a plant buys."],
    GREEN, ts=10.8)
box(3.6, 17.0, 44.7, 6.0, "OUTPUT  ->  probability + LEAD TIME  ->  the plant's response ladder",
    ["Median lead 10 days on majors (range 2-30). Survival/time-to-event is the natural upgrade:",
     "a hazard gives the probability and the lead time together, with uncertainty."],
    GREEN, ts=11.2, ls=9.4)
arrow(26, 24.0, 26, 17.8, GREEN)
arrow(26, 17.0, 26, 12.4, GREEN)

# ---------------- STAGE B
ax.text(53, 89.3, "STAGE B — MOVEMENT  (separate product, for a VISIBLE bloom)", color=BLUE,
        fontsize=13.5, fontweight="bold")
ax.add_patch(FancyBboxPatch((52.2, 24.0), 45.6, 63.5, boxstyle="round,pad=0.6,rounding_size=1.4",
                            fc="#0a1a28", ec=BLUE, lw=2.4, zorder=1))
box(53.6, 79.0, 42.8, 8.0, "1 · INITIAL CONDITION  —  the one legitimate use of satellite",
    ["A patch MASK from optical imagery: where the bloom is now. Detection is not the job —",
     "same-day satellite-only detection measured 0.651 AUC, 0.584 at 7 days, 21% valid pixels."],
    BLUE, ts=10.8)
box(53.6, 68.0, 42.8, 9.2, "2 · FORCING  —  consumed, not built",
    ["CMEMS currents (assimilated, free, credentials already held) + wind (Ekman / windage),",
     "tides, bathymetry. A regional ROMS model is a research programme, not a deliverable — and a",
     "skill-assessed ROMS hindcast for the Arabian Gulf / Sea of Oman already exists to consume."],
    BLUE, ts=10.8)
box(53.6, 56.5, 42.8, 9.6, "3 · ENGINE  —  Lagrangian particle tracking",
    ["OpenDrift or Parcels: release particles in the patch, advect with currents + wind + a",
     "diffusion term, and report a probability cone. This is the operational standard — NOAA Lake",
     "Erie HAB Tracker (5-day, satellite-initialised) and the CMEMS HAB-RISK service both do this."],
    BLUE, ts=10.8)
box(53.6, 44.5, 42.8, 10.0, "4 · HONEST SCOPE  —  state the limits or do not ship it",
    ["A 9 km global grid cannot resolve harbour-scale (~1 km) transport. The cone is REGIONAL,",
     "and only valid for a large surface expression. Any slide showing it arriving at a specific",
     "intake overstates the method.",
     "!Ground truth is drifters / ADCP — the one dataset this project does not have and cannot fake."],
    BLUE, ts=10.8)
box(53.6, 33.0, 42.8, 9.5, "5 · WHY IT IS SEPARATE",
    ["Onset risk does NOT need any of this: it is a time-series problem on the plant's own record,",
     "already at 0.941 v 0.824 persistence at Tampa. Movement needs physics. Keeping the two apart",
     "is what stops the project promising a trajectory while only a probability is proven."],
    BLUE, ts=10.8)
box(53.6, 24.8, 42.8, 6.6, "OUTPUT  ->  drift cone + arrival window, regional scale",
    ["Useful for staging intake protection and pre-positioning, not for a point arrival claim."],
    BLUE, ts=11.2, ls=9.4)
arrow(74, 24.8, 74, 17.8, BLUE)

# ---------------- STAGE C
box(2.2, 6.0, 95.6, 10.4, "STAGE C — WHAT ACTUALLY RAISES THE CEILING  (in this order)",
    ["1. Ask the plant for what it ALREADY LOGS — turbidity, SDI, CIP, dosing. No new hardware; the data ask needs no capital.",
     "2. A fluorometer at the intake -> continuous chlorophyll -> removes the cadence wall that makes wind invisible.",
     "3. An IFCB (Imaging FlowCytobot) or eDNA as a confirmation channel -> species-level labels at high frequency.",
     "      IFCB is the one instrument that fixes cadence AND label type together. NOAA is transitioning it into operations.",
     "4. Only now does deep learning earn its place: CNN species classification on IFCB images, ConvLSTM/segmentation on imagery — all data-hungry.",
     "!The ceiling is set by LABEL CADENCE AND LABEL TYPE, not by model architecture. A bigger model on the same labels buys nothing."],
    AMBER, ts=12.0, ls=9.6, lw=2.2)
arrow(26, 6.0, 26, 5.2, AMBER, style="-|>", lw=1.6)

# ---------------- DO NOT
box(2.2, 0.4, 95.6, 5.0, "DO NOT", [
    "Fuse the layers into one model (measured at or below zero) ·  Buy a bigger model for the same labels  ·  Build a regional hydrodynamic model  ·",
    "Ship satellite-only detection at plant scale (0.651 / 0.584 at 7 d)  ·  Predict movement from weekly grab samples  ·  Quote a holdout gain the inner CV reverses"],
    RED, ts=12.0, ls=9.6, lw=2.2)

OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, dpi=132, facecolor=fig.get_facecolor())
print("wrote", OUT)
