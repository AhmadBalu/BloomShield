# Deep learning on HABs — spatial imagery models

This folder is for **spatial** deep learning on satellite imagery: mapping blooms and predicting the
next map. It is deliberately separate from the tabular work in `machine learning/bloom-onset-poc/`,
because those are different problems and mixing them produced a result that answered the wrong
question.

## What was asked, and what is here

- **CNN / U-Net for bloom mapping from imagery** → `unet_bloom_mapping.py`
- **ConvLSTM for predicting the next map** → `conv_lstm_next_map.py`
- shared data prep → `common.py`

## The data

CMEMS L3 ocean colour, 4 km, **Gulf of Oman** (24.81–25.56 N, 56.81–57.56 E — off Fujairah, at the
mouth of the Strait of Hormuz). **19 × 19 pixels, 10,503 daily fields, 1998-01-01 → 2026-10-03.**
28 years on our own region, carrying chlorophyll, its uncertainty, and seven phytoplankton functional
types (DINO, DIATO, HAPTO, GREEN, PICO, NANO, MICRO).

Two facts about it drive every design choice:
- **Only 45–48% of chlorophyll pixels are valid.** A satellite field is mostly holes. That is the
  problem, not a nuisance.
- **Bloom pixels are ~9% of valid pixels** (chlorophyll above that pixel's own train-period p90).

Split is strictly temporal: **train ≤ 2022-12-31, test 2023-01-01 onward.** Nothing is shuffled,
because neighbouring days are near-duplicates and would leak.

---

## Task A — ConvLSTM: predict the next map

5 days of context → tomorrow's chlorophyll field, pixel by pixel. Two baselines, because a next-map
model is trivially impressive: **persistence** ("tomorrow = today") and **pixel climatology**.

Fully held out, 1,141 test days, 268,132 evaluation pixels:

| arm | RMSE | MAE | correlation |
|---|---|---|---|
| persistence | 0.1781 | 0.1174 | 0.8980 |
| climatology | 0.4285 | 0.3695 | 0.0398 |
| **ConvLSTM** | **0.1670** | **0.1147** | **0.9100** |

- **SKILL vs persistence: +0.1209** (12.1% MSE reduction)
- skill vs climatology: +0.8481
- bloom-patch IoU (predicted p90 mask vs actual): **0.415**
- **top-decile pixels: ConvLSTM RMSE 0.3545 vs persistence 0.3396 — it loses there**

**Honest reading:** this is a real, positive result — the first deep-learning result in this project
that earns its place. But the skill lives in the *bulk* of the field, not in the extreme bloom pixels,
which are exactly the ones a warning system cares about. Both facts are stated together or the result
is oversold.

## Task B — U-Net: bloom mapping from imagery

One day's multi-channel field → per-pixel bloom probability. The honesty problem: there are **no
independent pixel labels**, so the label is *defined* as chlorophyll above the pixel's train p90 —
which makes the trivial baseline nearly perfect. Hence three conditions:

| condition | U-Net | baseline |
|---|---|---|
| (a) complete input | Dice 0.9425, IoU 0.8912, AUC 0.9987 | **threshold: Dice 1.0000** (by construction) |
| (b) **50% of pixels masked** (simulated cloud holes) | **Dice 0.8714, IoU 0.7722, AUC 0.9964** | threshold: Dice 0.6675, IoU 0.5010, AUC 0.7505 |
| (c) yesterday → today (forecast framing) | Dice 0.5579, AUC 0.9556 | persistence: Dice 0.5477, AUC 0.8185 |

**Honest reading:** the U-Net *cannot* beat the threshold when the input is complete — it scores
0.9425 against a perfect 1.0000, which is exactly what should happen when the labels are the
threshold. Its genuine value shows up where it matters: **with half the pixels missing, Dice 0.8714
versus 0.6675** for the threshold. Given that only 45–48% of pixels are ever valid, the masked
condition *is* reality, and that is a large, clean win for mapping through cloud gaps. In the
forecast framing it also beats persistence on AUC (0.956 vs 0.819).

---

## What this does and does not establish

**Establishes:** spatial deep learning works on this data. A U-Net maps blooms through 50% missing
pixels far better than a threshold can, and a ConvLSTM beats persistence on next-day chlorophyll
across a fully held-out 3.75-year period.

**Does not establish:**
- Any *independent* validation of the bloom labels — they are threshold-derived from the same
  imagery. The ceiling of any mapping metric is the threshold itself.
- Anything at production scale. **19 × 19 pixels is a demonstration, not a mapping product.** A real
  bloom map needs a much larger box (a 1–2° region at 300 m, ~300–700 px per side).
- Gulf-specific validation against in-situ cell counts. None exists here.
- That this helps the *onset* product. It does not — the onset model is a different question and its
  external inputs measured at or below zero (ledger E55–E60).

## Reproduce

```bash
/root/bs_dl/bin/python "machine learning/deep learning/conv_lstm_next_map.py"
/root/bs_dl/bin/python "machine learning/deep learning/unet_bloom_mapping.py"
```
Environment: Python 3.12 venv at `/root/bs_dl` with torch (CPU), numpy, pandas, scikit-learn, xarray,
h5py, matplotlib. CPU-only, 4 cores; each script runs in roughly 4–7 minutes.

Outputs: `conv_lstm_results.json` + `conv_lstm_next_map.png`, `unet_results.json` +
`unet_bloom_mapping.png`.

## Next, if this is to become real
1. **A proper-sized box** — 1–2° at 300 m (OLCI), so a U-Net has something to segment.
2. **Independent labels** — even sparse in-situ cell counts give the only honest test of a mapping
   model.
3. **Drifters** to validate the ConvLSTM's spatial motion, which is currently unvalidated.
