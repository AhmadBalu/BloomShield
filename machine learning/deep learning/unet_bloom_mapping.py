#!/usr/bin/env python3
"""TASK B — U-Net: bloom mapping from imagery.

A small U-Net takes one day's multi-channel satellite field (chlorophyll, phytoplankton functional
types, validity, season) over a 19x19 grid and outputs a per-pixel bloom probability. That is the
"CNN/U-Net for bloom mapping" idea.

THE HONESTY PROBLEM, AND HOW IT IS HANDLED
------------------------------------------
There are no independent pixel-level bloom labels. The label here is necessarily derived from the
same imagery: bloom = chlorophyll above that pixel's train-period p90. That means the trivial
baseline - "apply the threshold directly" - is nearly perfect BY CONSTRUCTION, and a U-Net that only
reproduces it has added nothing.

So the U-Net is evaluated in three conditions, and only one of them is a fair fight:

  (a) COMPLETE INPUT. U-Net vs threshold-on-the-same-map. Expect the U-Net to LOSE or tie. Reported
      because pretending otherwise would be dishonest.
  (b) 50% OF PIXELS MASKED (simulated cloud/hole field). Now the threshold has less to work with,
      while the U-Net can infer the missing pixels from their spatial neighbours. This is where a
      segmentation network can genuinely earn its place - and it is the condition that matches
      reality, because only 48% of pixels are ever valid.
  (c) YESTERDAY'S MAP -> TODAY'S BLOOM. A real forecast framing: no threshold baseline is available
      on the input (the input is a different day), so the baseline is persistence of the bloom mask.

Metric: per-pixel AUC and Dice/IoU over the valid target pixels of held-out days, 2023-01-01 onward.
An IoU of 1.0 is not achievable or expected: the target itself has holes.

Run:  /root/bs_dl/bin/python "machine learning/deep learning/unet_bloom_mapping.py"
Out:  unet_results.json + unet_bloom_mapping.png
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import TRAIN_END, load  # noqa: E402

torch.set_num_threads(4)
HERE = Path(__file__).resolve().parent
CHS = [0, 2, 3, 4, 5, 9, 10, 11]      # CHL, DINO, DIATO, HAPTO, GREEN, mask, doy_sin, doy_cos
SUB = 2
EPOCHS, BS, LR = 30, 32, 1.5e-3
SEEDS = (0, 1)
GAP = 0.5                              # artificial drop-out for condition (b)


class UNet(nn.Module):
    def __init__(self, in_ch, w=16):
        super().__init__()
        def blk(i, o):
            return nn.Sequential(nn.Conv2d(i, o, 3, padding=1), nn.ReLU(),
                                 nn.Conv2d(o, o, 3, padding=1), nn.ReLU())
        self.e1, self.e2 = blk(in_ch, w), blk(w, 2 * w)
        self.b = blk(2 * w, 4 * w)
        self.d2, self.d1 = blk(4 * w + 2 * w, 2 * w), blk(2 * w + w, w)
        self.head = nn.Conv2d(w, 1, 1)
        self.pool = nn.MaxPool2d(2)

    def forward(self, x):
        s1 = self.e1(x)
        s2 = self.e2(self.pool(s1))
        h = self.b(self.pool(s2))
        u2 = F.interpolate(h, size=s2.shape[-2:], mode="nearest")
        d2 = self.d2(torch.cat([u2, s2], 1))
        u1 = F.interpolate(d2, size=s1.shape[-2:], mode="nearest")
        return self.head(self.d1(torch.cat([u1, s1], 1))).squeeze(1)


def masked_bce(logits, tgt, m, pos_w):
    l = F.binary_cross_entropy_with_logits(logits, tgt.float(), reduction="none")
    m = m.float()
    return (l * m).sum() / m.sum().clamp(min=1) * (1 + 0)

def fit(tr, va, in_ch, seed):
    torch.manual_seed(seed); np.random.seed(seed)
    m = UNet(in_ch)
    opt = torch.optim.Adam(m.parameters(), lr=LR, weight_decay=1e-4)
    Xtr, Ytr, Mtr = (torch.tensor(a) for a in tr)
    Xva, Yva, Mva = (torch.tensor(a) for a in va)
    pos_w = torch.tensor(float((1 - Ytr[Mtr.bool()].mean()) / max(Ytr[Mtr.bool()].mean(), 1e-3)))
    best, state, pat, n = 1e9, None, 0, len(Xtr)
    for ep in range(EPOCHS):
        t0 = time.time()
        m.train()
        perm = torch.randperm(n)
        for i in range(0, n, BS):
            b = perm[i:i + BS]
            opt.zero_grad()
            # pos_weight is applied explicitly so the masked mean stays unbiased
            l = F.binary_cross_entropy_with_logits(m(Xtr[b]), Ytr[b], reduction="none",
                                                   pos_weight=pos_w)
            w = Mtr[b].float()
            loss = (l * w).sum() / w.sum().clamp(min=1)
            loss.backward(); opt.step()
        m.eval()
        with torch.no_grad():
            v = float(F.binary_cross_entropy_with_logits(m(Xva), Yva, reduction="mean"))
        if v < best:
            best, state, pat = v, {k: t.clone() for k, t in m.state_dict().items()}, 0
        else:
            pat += 1
        print(f"      ep{ep+1:02d} val_bce {v:.4f} ({time.time()-t0:.0f}s)")
        if pat >= 5:
            break
    if state:
        m.load_state_dict(state)
    m.eval()
    return m


def prob(m, X):
    out = []
    with torch.no_grad():
        for i in range(0, len(X), 64):
            out.append(torch.sigmoid(m(torch.tensor(X[i:i + 64]))).numpy())
    return np.concatenate(out)


def metrics(p, y, m):
    sel = m
    if sel.sum() == 0 or y[sel].sum() == 0:
        return dict(auc=float("nan"), dice=float("nan"), iou=float("nan"), precision=float("nan"), recall=float("nan"))
    auc = roc_auc_score(y[sel], p[sel])
    b = (p > 0.5) & sel
    inter = (b & (y > 0.5)).sum(); uni = (b | (y > 0.5)).sum()
    tp = (b & (y > 0.5)).sum(); fp = (b & ~(y > 0.5)).sum(); fn = (~b & (y > 0.5)).sum()
    return dict(auc=round(float(auc), 4),
                dice=round(float(2 * inter / max(2 * inter + fp + fn, 1)), 4),
                iou=round(float(inter / max(uni, 1)), 4),
                precision=round(float(tp / max(tp + fp, 1)), 4),
                recall=round(float(tp / max(tp + fn, 1)), 4))


def main() -> int:
    t0 = time.time()
    d = load()
    X, y, valid, bloom, t, p90 = d["X"], d["y"], d["valid"], d["bloom"], d["t"], d["p90"]
    H, W = y.shape[1], y.shape[2]
    Xc = np.ascontiguousarray(X[:, CHS])
    print(f"  U-Net input channels {Xc.shape[1]} | label = CHL > per-pixel train p90")

    days = np.arange(len(t))
    tr_d = days[(t[days] <= TRAIN_END) & (valid[days].sum(axis=(1, 2)) >= 0.2 * H * W)][::SUB]
    te_d = days[(t[days] > TRAIN_END) & (valid[days].sum(axis=(1, 2)) >= 10)]
    nva = max(1, int(len(tr_d) * 0.15))
    trn_d, val_d = tr_d[:-nva], tr_d[-nva:]
    print(f"  days: train {len(trn_d)} | val {len(val_d)} | test {len(te_d)}")

    def pack(ds, gap=0.0, prev=False):
        Xs = np.stack([Xc[i - 1 if prev else i] for i in ds]).astype("float32")
        Ys = np.stack([(bloom[i] & valid[i]).astype("float32") for i in ds])
        Ms = np.stack([valid[i] for i in ds])
        if gap > 0:
            # A real cloud drops ALL bands at a pixel, not just chlorophyll. Masking only CHL would
            # leave DINO/HAPTO/GREEN intact and leak the answer straight back into the network.
            rng = np.random.default_rng(0)
            drop = rng.random((Xs.shape[0], Xs.shape[2], Xs.shape[3])) < gap
            Xs = Xs.copy()
            Xs *= (~drop)[:, None, :, :]
            Xs[:, 5] = (~drop).astype("float32")          # validity channel: 0 where dropped
        # NOTE: Ms stays the TARGET validity, deliberately. Scoring only the pixels the network can
        # still see would hide the entire point - inferring blooms where nothing was observed.
        return Xs, Ys.astype("float32"), Ms

    Xtr, Ytr, Mtr = pack(trn_d)
    Xva, Yva, Mva = pack(val_d)
    Xte, Yte, Mte = pack(te_d)
    Xte_g, Yte_g, Mte_g = pack(te_d, gap=GAP)
    Xte_p, Yte_p, Mte_p = pack(te_d, prev=True)
    Xtr_g, Ytr_g, Mtr_g = pack(trn_d, gap=GAP)
    Xva_g, Yva_g, Mva_g = pack(val_d, gap=GAP)

    # ---------- condition (a): complete input
    print("\n  (a) COMPLETE INPUT — U-Net vs the threshold that defines the label")
    pa = np.mean([prob(fit((Xtr, Ytr, Mtr), (Xva, Yva, Mva), Xc.shape[1], s), Xte) for s in SEEDS], axis=0)
    thr_pred = (Xte[:, 0] > p90[None]) & Mte
    mA = metrics(pa, Yte, Mte); mT = metrics(thr_pred.astype(float), Yte, Mte)
    print(f"      U-Net      AUC {mA['auc']:.4f}  Dice {mA['dice']:.4f}  IoU {mA['iou']:.4f}")
    print(f"      threshold  AUC {mT['auc']:.4f}  Dice {mT['dice']:.4f}  IoU {mT['iou']:.4f}")

    # ---------- condition (b): 50% of pixels masked (the fair fight)
    print(f"\n  (b) {int(GAP*100)}% OF PIXELS MASKED — the condition that matches reality (48% valid)")
    pb_ = np.mean([prob(fit((Xtr_g, Ytr_g, Mtr_g), (Xva_g, Yva_g, Mva_g), Xc.shape[1], s), Xte_g)
                   for s in SEEDS], axis=0)
    thr_g = ((Xte_g[:, 0] > p90[None]) & Mte_g).astype(float)
    mB = metrics(pb_, Yte_g, Mte_g); mTB = metrics(thr_g, Yte_g, Mte_g)
    print(f"      U-Net      AUC {mB['auc']:.4f}  Dice {mB['dice']:.4f}  IoU {mB['iou']:.4f}")
    print(f"      threshold  AUC {mTB['auc']:.4f}  Dice {mTB['dice']:.4f}  IoU {mTB['iou']:.4f}")

    # ---------- condition (c): yesterday -> today (a genuine forecast framing)
    print("\n  (c) YESTERDAY -> TODAY")
    print("      (baseline is persistence: yesterday's bloom mask)")
    pc = np.mean([prob(fit((Xtr, Ytr, Mtr), (Xva, Yva, Mva), Xc.shape[1], s), Xte_p) for s in SEEDS], axis=0)
    prev_days = np.array([i - 1 for i in te_d])
    persist = np.stack([(bloom[i] & valid[i]).astype(float) for i in prev_days])
    prev_valid = np.stack([valid[i] for i in prev_days])
    Mpair = Mte_p & prev_valid
    mC = metrics(pc, Yte_p, Mpair); mP = metrics(persist, Yte_p, Mpair)
    print(f"      U-Net       AUC {mC['auc']:.4f}  Dice {mC['dice']:.4f}  IoU {mC['iou']:.4f}")
    print(f"      persistence AUC {mP['auc']:.4f}  Dice {mP['dice']:.4f}  IoU {mP['iou']:.4f}")

    res = dict(task="unet_bloom_mapping", channels=len(CHS), seeds=list(SEEDS),
               train_days=len(trn_d), test_days=len(te_d),
               test_start=str(t[te_d[0]].astype("datetime64[D]")), test_end=str(t[te_d[-1]].astype("datetime64[D]")),
               label="CHL > per-pixel train p90", gap_fraction=GAP,
               a_complete={"unet": mA, "threshold": mT},
               b_masked={"unet": mB, "threshold": mTB},
               c_forecast={"unet": mC, "persistence": mP},
               seconds=round(time.time() - t0))
    (HERE / "unet_results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cand = [i for i in range(len(te_d)) if Mte_g[i].mean() > 0.45 and Yte_g[i].sum() > 0]
    pick = cand[len(cand) // 2] if cand else 0
    fig, axs = plt.subplots(1, 5, figsize=(18, 4.0))
    fig.patch.set_facecolor("#08131f")
    shown = [(Yte_g[pick], "TRUE bloom mask"), (Mte_g[pick], "observed pixels (after 50% drop)"),
             ((Xte_g[pick, 0] > p90).astype(float), "threshold baseline"),
             (pb_[pick], "U-Net bloom probability"), ((pb_[pick] > 0.5).astype(float), "U-Net mask @0.5")]
    for ax, (im, ttl) in zip(axs, shown):
        ax.set_facecolor("#0d1c2b")
        h = ax.imshow(im, cmap="viridis" if "probability" in ttl else "gray")
        ax.set_title(ttl, color="#eaf4fc", fontsize=10, pad=8)
        ax.set_xticks([]); ax.set_yticks([])
        plt.colorbar(h, ax=ax, fraction=.046, pad=.03)
    fig.suptitle(f"U-Net bloom mapping — Gulf ocean colour, test day {t[te_d[pick]].astype('datetime64[D]')}"
                 f" | masked-input Dice {mB['dice']:.3f} vs threshold {mTB['dice']:.3f}",
                 color="#eaf4fc", fontsize=12, y=.99)
    fig.tight_layout(rect=(0, 0, 1, .9))
    fig.savefig(HERE / "unet_bloom_mapping.png", dpi=140, facecolor=fig.get_facecolor())
    print(f"\n  wrote unet_results.json + unet_bloom_mapping.png | total {time.time()-t0:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
