#!/usr/bin/env python3
"""Shared data prep for the spatial deep-learning work.

Source: CMEMS L3 ocean colour, 4 km, Gulf / Sea of Oman box, 10,503 daily fields (1998-01-01 to
2026-10-03), 19 x 19 pixels, carrying CHL, CHL_uncertainty and seven phytoplankton functional types
(DINO, DIATO, HAPTO, GREEN, PICO, NANO, MICRO). 28 years on OUR basin - the Gulf - which is why this
is the right imagery to learn on rather than a demo somewhere else.

HONEST PREMISES, stated once here so every result inherits them:
  * Only 48% of CHL pixels are valid. That is not a bug to hide, it is the problem to solve: a
    satellite field is mostly holes, and any "mapping" model must cope with that.
  * All fields are log-transformed (chlorophyll is log-normal) and NaN-filled from the PIXEL's own
    train-period climatology, with a validity-mask channel so the network can tell filled from real.
  * The split is strictly TEMPORAL: train <= 2022-12-31, test 2023-01-01 -> 2026-10-03. No random
    shuffling anywhere, because neighbouring days are near-duplicates and would leak.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import xarray as xr

R = Path(__file__).resolve().parent.parent.parent
NC = R / "data" / "raw" / "gulf_oman" / "oc_4km_multi.nc"
TRAIN_END = np.datetime64("2022-12-31")
FIELDS = ["CHL", "CHL_uncertainty", "DINO", "DIATO", "HAPTO", "GREEN", "PICO", "NANO", "MICRO"]
EPS = 1e-4


def load() -> dict:
    ds = xr.open_dataset(NC)
    t = np.asarray(ds["time"].values, dtype="datetime64[ns]")
    lat = ds["latitude"].values
    lon = ds["longitude"].values

    raw = {}
    for v in FIELDS:
        a = ds[v].values.astype("float64")          # (T, H, W)
        with np.errstate(all="ignore"):
            a = np.where(a > 0, a, np.nan)          # log needs strictly positive
            raw[v] = np.log10(a)

    valid = np.isfinite(raw["CHL"])                 # (T,H,W) the mask that matters
    tr = t <= TRAIN_END
    te = ~tr

    # per-pixel train climatology, used to fill holes AND as a null baseline
    with np.errstate(all="ignore"):
        clim = np.nanmean(raw["CHL"][tr], axis=0)
    clim = np.where(np.isfinite(clim), clim, np.nanmean(clim))
    global_mean = np.nanmean(raw["CHL"][tr])

    # channel stack for the networks: 9 log fields (holes filled) + mask + 2 seasonal
    T, H, W = raw["CHL"].shape
    chans = []
    for v in FIELDS:
        f = raw[v].copy()
        with np.errstate(all="ignore"):
            pix_mean = np.nanmean(f[tr], axis=0)
        pix_mean = np.where(np.isfinite(pix_mean), pix_mean, global_mean)
        fill = np.where(np.isfinite(f), f, pix_mean[None, :, :])
        chans.append(fill)
    chans.append(valid.astype("float64"))
    doy = (t.astype("datetime64[D]") - t.astype("datetime64[Y]")).astype("float64")
    chans.append(np.broadcast_to(np.sin(2 * np.pi * doy / 365.25)[:, None, None], (T, H, W)))
    chans.append(np.broadcast_to(np.cos(2 * np.pi * doy / 365.25)[:, None, None], (T, H, W)))
    X = np.stack(chans, axis=1).astype("float32")   # (T, C, H, W)

    # bloom target: per-pixel train p90 of log CHL
    with np.errstate(all="ignore"):
        p90 = np.nanpercentile(raw["CHL"][tr], 90, axis=0)
    p90 = np.where(np.isfinite(p90), p90, np.nan)
    bloom = (raw["CHL"] > p90[None, :, :]) & valid

    print(f"  {NC.name}")
    print(f"  grid {H}x{W} | days {T} | {t.min().astype('datetime64[D]')} -> {t.max().astype('datetime64[D]')}")
    print(f"  box lat {lat.min():.2f}..{lat.max():.2f}  lon {lon.min():.2f}..{lon.max():.2f}")
    print(f"  channels {X.shape[1]} | train {int(tr.sum())} days | test {int(te.sum())} days")
    print(f"  CHL valid: train {valid[tr].mean():.1%} | test {valid[te].mean():.1%}")
    print(f"  bloom pixels (of valid): train {bloom[tr].sum()/max(valid[tr].sum(),1):.1%} "
          f"| test {bloom[te].sum()/max(valid[te].sum(),1):.1%}")
    ds.close()
    return dict(X=X, y=raw["CHL"].astype("float32"), valid=valid, bloom=bloom,
                clim=clim.astype("float32"), t=t, tr=tr, te=te, p90=p90,
                shapec=(X.shape[1], H, W))
