#!/usr/bin/env python3
"""TASK A — ConvLSTM: predict the NEXT ocean-colour map.

A spatiotemporal network takes the last 5 days of a multi-channel satellite field (chlorophyll,
phytoplankton functional types, validity mask, season) over a 19x19 grid and predicts tomorrow's
chlorophyll map, pixel by pixel. That is the "predict the next map" idea.

WHAT MAKES IT AN HONEST TEST
----------------------------
A next-map model is trivially impressive and trivially wrong: tomorrow's ocean looks like today's, so
PERSISTENCE ("tomorrow = today") is a strong baseline and a model that does not beat it has learned
nothing. Everything is therefore reported as SKILL:

    skill = 1 - MSE(model) / MSE(baseline)

Positive = beats that baseline. A second baseline, PIXEL CLIMATOLOGY (the long-run mean of each pixel),
catches the opposite failure - a model that only reproduces the seasonal average.

Chlorophyll is log-normal, so everything is log10 and every error is in log units (0.301 = a factor of 2).

Run:  /root/bs_dl/bin/python "machine learning/deep learning/conv_lstm_next_map.py"
Out:  conv_lstm_results.json + conv_lstm_next_map.png
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import TRAIN_END, load  # noqa: E402

torch.set_num_threads(4)
HERE = Path(__file__).resolve().parent
SEQ = 5                       # days of context
SUB = 2                       # train on every 2nd day: consecutive days are near-duplicates
CHS = [0, 2, 3, 4, 5, 9, 10, 11]   # CHL, DINO, DIATO, HAPTO, GREEN, mask, doy_sin, doy_cos
HID, LAYERS = 16, 2
EPOCHS, BS, LR = 30, 32, 1.5e-3
SEEDS = (0, 1)


class ConvLSTMCell(nn.Module):
    def __init__(self, in_ch, hid_ch, k=3):
        super().__init__()
        self.conv = nn.Conv2d(in_ch + hid_ch, 4 * hid_ch, k, padding=k // 2)

    def forward(self, x, h, c):
        i, f, o, g = torch.chunk(self.conv(torch.cat([x, h], 1)), 4, 1)
        c = torch.sigmoid(f) * c + torch.sigmoid(i) * torch.tanh(g)
        return torch.sigmoid(o) * torch.tanh(c), c


class ConvLSTM(nn.Module):
    def __init__(self, in_ch, hid=HID, layers=LAYERS):
        super().__init__()
        self.layers = layers
        self.cells = nn.ModuleList([ConvLSTMCell(in_ch if i == 0 else hid, hid) for i in range(layers)])
        self.head = nn.Conv2d(hid, 1, 1)

    def forward(self, x):                       # (B, T, C, H, W)
        B, T, _, H, W = x.shape
        h = [torch.zeros(B, HID, H, W) for _ in range(self.layers)]
        c = [torch.zeros(B, HID, H, W) for _ in range(self.layers)]
        for t in range(T):
            inp = x[:, t]
            for l, cell in enumerate(self.cells):
                h[l], c[l] = cell(inp, h[l], c[l])
                inp = h[l]
        return self.head(h[-1]).squeeze(1)


def masked_mse(pred, tgt, m):
    w = m.float()
    return ((pred - tgt) ** 2 * w).sum() / w.sum().clamp(min=1)


def build(Xc, y, valid, days):
    S = np.stack([Xc[i - SEQ:i] for i in days]).astype("float32")
    Yraw = np.stack([y[i] for i in days])
    Praw = np.stack([y[i - 1] for i in days])
    V = np.stack([valid[i] for i in days])
    # NaN at invalid pixels: (pred - NaN)^2 * 0 is STILL NaN, which silently poisoned every metric in
    # the first run. Targets are zero-filled and the masks do the excluding.
    Mp = np.isfinite(Praw) & V            # pixels where persistence is actually available
    return (S, np.nan_to_num(Yraw, nan=0.0).astype("float32"), V,
            np.nan_to_num(Praw, nan=0.0).astype("float32"), Mp)


def fit(model_fn, tr, va, seed):
    torch.manual_seed(seed); np.random.seed(seed)
    m = model_fn()
    opt = torch.optim.Adam(m.parameters(), lr=LR, weight_decay=1e-4)
    STr, YTr, VTr = (torch.tensor(a) for a in tr[:3])
    SVa, YVa, VVa = (torch.tensor(a) for a in va[:3])
    best, state, pat, n = 1e9, None, 0, len(STr)
    for ep in range(EPOCHS):
        t0 = time.time()
        m.train()
        perm = torch.randperm(n)
        for i in range(0, n, BS):
            b = perm[i:i + BS]
            opt.zero_grad()
            masked_mse(m(STr[b]), YTr[b], VTr[b]).backward()
            opt.step()
        m.eval()
        with torch.no_grad():
            v = masked_mse(m(SVa), YVa, VVa).item()
        if v < best:
            best, state, pat = v, {k: t.clone() for k, t in m.state_dict().items()}, 0
        else:
            pat += 1
        print(f"      ep{ep+1:02d} val_mse {v:.5f} best {best:.5f} ({time.time()-t0:.0f}s)")
        if pat >= 5:
            break
    if state:
        m.load_state_dict(state)
    m.eval()
    return m


def predict(m, S):
    out = []
    with torch.no_grad():
        for i in range(0, len(S), 64):
            out.append(m(torch.tensor(S[i:i + 64])).numpy())
    return np.concatenate(out)


def main() -> int:
    t0 = time.time()
    d = load()
    X, y, valid, t = d["X"], d["y"], d["valid"], d["t"]
    clim, p90 = d["clim"], d["p90"]
    H, W = y.shape[1], y.shape[2]
    Xc = np.ascontiguousarray(X[:, CHS])          # (T, 8, H, W) - keeps RAM sane
    print(f"  ConvLSTM input channels {Xc.shape[1]} (of {X.shape[1]})")

    days = np.arange(SEQ, len(t))
    nvalid = valid[days].sum(axis=(1, 2))
    tr_d = days[(t[days] <= TRAIN_END) & (nvalid >= 0.2 * H * W)][::SUB]
    te_d = days[(t[days] > TRAIN_END) & (nvalid >= 10)]
    nva = max(1, int(len(tr_d) * 0.15))
    trn_d, val_d = tr_d[:-nva], tr_d[-nva:]
    print(f"  days: train {len(trn_d)} | val {len(val_d)} | test {len(te_d)}")
    print(f"  train {t[trn_d[0]].astype('datetime64[D]')} -> {t[trn_d[-1]].astype('datetime64[D]')}")
    print(f"  test  {t[te_d[0]].astype('datetime64[D]')} -> {t[te_d[-1]].astype('datetime64[D]')}")

    trn = build(Xc, y, valid, trn_d)
    val = build(Xc, y, valid, val_d)
    tst = build(Xc, y, valid, te_d)
    print(f"  RAM: train sequences {trn[0].nbytes/1e6:.0f} MB, test {tst[0].nbytes/1e6:.0f} MB")

    preds = []
    for s in SEEDS:
        print(f"    seed {s}")
        m = fit(lambda: ConvLSTM(Xc.shape[1]), trn, val, s)
        preds.append(predict(m, tst[0]))
    pred = np.mean(preds, axis=0)

    Yte, Vte, Pte, Mpt = tst[1], tst[2], tst[3], tst[4]
    M = Vte & Mpt                          # the one mask every arm is scored on
    Cte = np.broadcast_to(clim[None], Yte.shape)
    print(f"  evaluation pixels {int(M.sum()):,} (valid target AND valid yesterday)")

    def stats(p):
        e = (p - Yte)[M]
        return dict(rmse=round(float(np.sqrt(np.mean(e ** 2))), 4),
                    mae=round(float(np.mean(np.abs(e))), 4),
                    corr=round(float(np.corrcoef(p[M], Yte[M])[0, 1]), 4))

    mse = lambda p: float(np.mean((p[M] - Yte[M]) ** 2))
    b_p, b_c, o = stats(Pte), stats(Cte), stats(pred)
    sk_p, sk_c = 1 - mse(pred) / mse(Pte), 1 - mse(pred) / mse(Cte)

    print("\n  === next-day chlorophyll map, fully held out ===")
    print(f"    persistence   RMSE {b_p['rmse']:.4f}  MAE {b_p['mae']:.4f}  corr {b_p['corr']:.4f}")
    print(f"    climatology   RMSE {b_c['rmse']:.4f}  MAE {b_c['mae']:.4f}  corr {b_c['corr']:.4f}")
    print(f"    ConvLSTM      RMSE {o['rmse']:.4f}  MAE {o['mae']:.4f}  corr {o['corr']:.4f}")
    print(f"    SKILL vs persistence {sk_p:+.4f}   vs climatology {sk_c:+.4f}")

    pb, ab = pred > p90[None], Yte > p90[None]
    iou = float((pb & ab & M).sum() / max(((pb | ab) & M).sum(), 1))
    hi = np.percentile(Yte[M], 90)
    mhi = M & (Yte >= hi)
    r_o = float(np.sqrt(np.mean((pred[mhi] - Yte[mhi]) ** 2))) if mhi.any() else float("nan")
    r_p = float(np.sqrt(np.mean((Pte[mhi] - Yte[mhi]) ** 2))) if mhi.any() else float("nan")
    print(f"    bloom-patch IoU (pred>p90 vs actual>p90): {iou:.3f}")
    print(f"    top-decile pixels: ConvLSTM RMSE {r_o:.4f} vs persistence {r_p:.4f}")

    res = dict(task="conv_lstm_next_map", seq=SEQ, channels=len(CHS), hidden=HID, layers=LAYERS,
               seeds=list(SEEDS), n_train=len(trn_d), n_test=len(te_d),
               test_start=str(t[te_d[0]].astype("datetime64[D]")),
               test_end=str(t[te_d[-1]].astype("datetime64[D]")),
               persistence=b_p, climatology=b_c, conv_lstm=o,
               skill_vs_persistence=round(sk_p, 4), skill_vs_climatology=round(sk_c, 4),
               bloom_patch_iou=round(iou, 4),
               top_decile_rmse={"conv_lstm": round(r_o, 4), "persistence": round(r_p, 4)},
               seconds=round(time.time() - t0))
    (HERE / "conv_lstm_results.json").write_text(json.dumps(res, indent=2), encoding="utf-8")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cand = [i for i in range(len(te_d)) if M[i].mean() > 0.7]
    pick = cand[len(cand) // 2] if cand else 0
    fig, axs = plt.subplots(1, 4, figsize=(15.5, 4.6))
    fig.patch.set_facecolor("#08131f")
    for ax, (im, ttl, cm) in zip(axs, [
            (Yte[pick], "OBSERVED next day (target)", "inferno"),
            (Pte[pick], "PERSISTENCE (= today)", "inferno"),
            (pred[pick], "ConvLSTM prediction", "inferno"),
            (np.abs(pred[pick] - Yte[pick]), "|error|", "magma")]):
        ax.set_facecolor("#0d1c2b")
        h = ax.imshow(im, cmap=cm)
        ax.set_title(ttl, color="#eaf4fc", fontsize=10.5, pad=8)
        ax.set_xticks([]); ax.set_yticks([])
        plt.colorbar(h, ax=ax, fraction=.046, pad=.03)
    fig.suptitle(f"ConvLSTM next-map — log10 chlorophyll, test day "
                 f"{t[te_d[pick]].astype('datetime64[D]')} | skill vs persistence {sk_p:+.3f}",
                 color="#eaf4fc", fontsize=12.5, y=.99)
    fig.tight_layout(rect=(0, 0, 1, .93))
    fig.savefig(HERE / "conv_lstm_next_map.png", dpi=140, facecolor=fig.get_facecolor())
    print(f"\n  wrote conv_lstm_results.json + conv_lstm_next_map.png | total {time.time()-t0:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
