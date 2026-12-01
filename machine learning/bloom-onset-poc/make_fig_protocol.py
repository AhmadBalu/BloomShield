"""Original protocol-timeline figure: what data each evaluation step may see."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 7, "font.family": "serif", "font.serif": ["DejaVu Serif"],
    "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
})

t0, t1 = 2013.0, 2026.6
split, val = 2024.61, 2023.61

fig, ax = plt.subplots(figsize=(3.45, 1.35))
ax.set_xlim(t0 - 0.05, t1 + 0.05)
ax.set_ylim(0, 2.0)
ax.axis("off")

# training-side bar
ax.add_patch(plt.Rectangle((t0, 1.30), split - t0, 0.34, fc="0.82", ec="none"))
ax.add_patch(plt.Rectangle((val, 1.30), split - val, 0.34, fc="0.45", ec="none"))
ax.text(t0 + 0.12, 1.47, "thresholds + labels", fontsize=6.8, va="center")

# holdout bar
ax.add_patch(plt.Rectangle((split, 0.62), t1 - split, 0.34, fc="0.30", ec="none"))
ax.text(split + 0.12, 0.79, "holdout", fontsize=6.8, color="white", va="center")

# split marker
ax.plot([split, split], [0.50, 1.82], color="black", lw=0.8, ls=(0, (2, 1.4)))
ax.text(split + 0.08, 1.86, "split 11 Aug 2024", fontsize=6.4, va="bottom", ha="left")

# small annotations
ax.text(val - 0.10, 1.47, "val. year", fontsize=6.0, va="center", ha="right", color="0.15")
ax.text(split + 0.12, 0.47, "572 days, 77 positives, 11 episodes", fontsize=6.0, va="center", color="0.25")

# rolling origins
for yr in range(2018, 2023):
    ax.plot([yr + 0.61, yr + 0.61], [0.22, 0.32], color="0.45", lw=0.6)
ax.text(t0 + 0.12, 0.14, "rolling origins 2018--2022", fontsize=6.0, va="center", color="0.35")

# year ticks
for yr in (2014, 2018, 2022, 2026):
    ax.plot([yr, yr], [0.02, 0.07], color="0.6", lw=0.5)
    ax.text(yr, -0.03, str(yr), fontsize=5.6, ha="center", va="top", color="0.45")

fig.savefig("/root/bloomshield Latest/docs/SeniorProject/TermPaper/figures/fig_protocol.pdf")
print("ok")
