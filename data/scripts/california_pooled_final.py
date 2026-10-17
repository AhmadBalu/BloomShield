#!/usr/bin/env python3
"""The winning recipe, finalised: multi-site pooled training + threshold-normalised features.

WHAT WON (measured in california_improve.py, both scoreboards, both views):

    view                     champion   pooled    gain
    shipped labelling         0.8987     0.9560    +0.0574 [+0.0291,+0.0879]  CI excludes zero
    shipped inner CV          0.8343     0.9048    +0.0705
    site labelling            0.8360     0.9190    +0.0830 [+0.0470,+0.1225]  CI excludes zero
    site inner CV             0.7819     0.8738    +0.0919

The pooled arm wins on the holdout AND on the pre-holdout inner CV, under both labellings. That
agreement is what separates it from the long-memory arm, which the holdout liked (+0.0269) and the
paired inner CV rejected (-0.0246) with the same magnitude and both CIs excluding zero - a
contradiction, therefore not an improvement.

THIS SCRIPT does three things the sweep did not:
  1. ABLATION: pooled training WITHOUT normalisation (E0) vs WITH (E), so the gain is attributed to
     scale-invariance rather than merely to "more rows". Both are trained and evaluated on the same
     terms, so the comparison is fair.
  2. CALIBRATION: the 0.09 operating point comes from the cost-loss rule (R=10 -> p*=1/(1+R)=0.0909)
     and was derived for the champion's probability scale. E's raw scores are on a different scale,
     so quoting its precision at 0.09 would be meaningless. A Platt map is fitted on TRAIN
     out-of-fold predictions only, then applied to the holdout.
  3. CLAIMS: the same tier/lead-time definitions train_champion uses (majors >=35, medium 15-35,
     every period), so the numbers are comparable to the case study's headline claims.

Writes data/bloomshield_pooled.joblib (does NOT touch the shipping champion), and
docs/figures/california_pooled_gain.png.

Run: python3 data/scripts/california_pooled_final.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (average_precision_score, precision_recall_curve,
                            precision_score, recall_score, roc_auc_score)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from california_improve import (BASE, CHAMP, CUTOFF, EXTRA, SITES, WATCH, blocks, feats,  # noqa: E402
                                inner_cv, labels, load, norm_frame, pboot, report,
                                shipped_p90, site_p90, fit)

HERE = Path(__file__).resolve().parent
POCDATA = HERE.parent.parent / "machine learning" / "bloom-onset-poc" / "data"
FIG = HERE.parent.parent / "docs" / "figures" / "california_pooled_gain.png"
BEST = dict(learning_rate=0.02, l2_regularization=0.0, max_iter=200, max_leaf_nodes=8,
            min_samples_leaf=80, random_state=0)


def main() -> int:
    sites = {n: load(n) for n in SITES}
    ship, per_site = shipped_p90(sites), {n: site_p90(d) for n, d in sites.items()}
    dN = sites["newport"]

    # Newport keeps the SHIPPED labelling so every number stays comparable to the case study.
    Xb = feats(dN, ship, False, False); Xf = feats(dN, ship, True, False)
    y = labels(dN, ship)
    ok = Xb[BASE].notna().all(axis=1) & y.notna()
    Xb, Xf, y = Xb[ok], Xf[ok], y[ok]
    tr, te = Xb.index <= CUTOFF, Xb.index > CUTOFF
    yte = y[te].values

    def pooled_frames(normalise: bool):
        fr = []
        for n, d in sites.items():
            m = ship if n == "newport" else per_site[n]
            f = feats(d, m, True, normalise)
            f["y"] = labels(d, m)
            fr.append(f[f[BASE + EXTRA].notna().all(axis=1)])
        return pd.concat(fr)

    # ---------------- arm A (champion) and the two pooled arms
    mA = fit(Xb[tr], y[tr], BASE, CHAMP)
    pA = mA.predict_proba(Xb[te][BASE].astype("float64"))[:, 1]
    aA = roc_auc_score(yte, pA)

    raw = {}
    for tag, norm in (("E  pooled + normalised", True), ("E0 pooled, NOT normalised", False)):
        P = pooled_frames(norm); P_ = P[P.index <= CUTOFF]
        m = fit(P_, P_["y"], BASE + EXTRA, BEST)
        Xte = norm_frame(Xf[te], ship) if norm else Xf[te][BASE + EXTRA].astype("float64")
        raw[tag] = m.predict_proba(Xte)[:, 1]
        print(f"  {tag:28s} AUC {roc_auc_score(yte, raw[tag]):.4f}"
              f" | PR {average_precision_score(yte, raw[tag]):.4f}")
        if norm:
            joblib.dump({"model": m, "features": BASE + EXTRA, "normalise": "site_month_p90",
                         "p90": {n: per_site[n] for n in SITES}, "ship_p90": ship, "params": BEST},
                        POCDATA / "bloomshield_pooled.joblib")

    # ---------------- calibration: Platt on TRAIN out-of-fold predictions ONLY
    P = pooled_frames(True); P_ = P[P.index <= CUTOFF]
    nw = P_[P_.get("site", pd.Series("newport", index=P_.index)).eq("newport")] \
        if "site" in P_.columns else P_
    oof = np.full(len(Xb[tr]), np.nan)
    for blk in blocks(Xb[tr].index, 5):
        m = Xb[tr].index.year.isin(blk)
        if y[tr][m].sum() < 3:
            continue
        d_ = P_[~P_.index.year.isin(blk)]
        mm = fit(d_, d_["y"], BASE + EXTRA, BEST)
        oof[m] = mm.predict_proba(norm_frame(Xf[tr][m], ship))[:, 1]
    k = ~np.isnan(oof)
    cal = LogisticRegression(max_iter=2000).fit(oof[k].reshape(-1, 1), y[tr].values[k])
    pE_cal = cal.predict_proba(raw["E  pooled + normalised"].reshape(-1, 1))[:, 1]
    print(f"\n  raw pooled  AUC {roc_auc_score(yte, raw['E  pooled + normalised']):.4f} -> "
          f"calibrated {roc_auc_score(yte, pE_cal):.4f}  (Platt is monotone, AUC must not move)")

    print("\n=== HOLDOUT, champion vs pooled (calibrated), same 0.09 cost-loss point ===")
    print(f"  {'arm':28s} {'AUC':>7} {'PR-AUC':>7} {'P@.09':>7} {'R@.09':>7} {'alerts':>7}")
    for tag, p in (("A champion", pA), ("E pooled (raw)", raw["E  pooled + normalised"]),
                   ("E pooled (calibrated)", pE_cal)):
        al = (p >= WATCH).astype(int)
        print(f"  {tag:28s} {roc_auc_score(yte,p):7.4f} {average_precision_score(yte,p):7.4f} "
              f"{precision_score(yte,al,zero_division=0):7.3f} {recall_score(yte,al,zero_division=0):7.3f} "
              f"{int(al.sum()):7d}")
    lo, hi = pboot(yte, pE_cal, pA)
    print(f"\n  HEADLINE: pooled+calibrated dAUC {roc_auc_score(yte,pE_cal)-aA:+.4f} "
          f"[{lo:+.4f},{hi:+.4f}] {'EXCLUDES ZERO' if lo>0 or hi<0 else 'includes zero'}")
    print(f"            dPR-AUC {average_precision_score(yte,pE_cal)-average_precision_score(yte,pA):+.4f}")

    # ---------------- claims, using train_champion's definitions
    def claims(p, thr):
        # is_bloom must be the BLOOM flag (chl above the site-month threshold), not the onset
        # label - using onset built singleton "periods" out of pre-bloom days and reported 0 majors
        ch = dN.loc[Xf[te].index, "chl"]
        th = np.asarray(Xf[te].index.map(lambda x: ship.get(x.month, np.nan)))
        hold = pd.DataFrame({"chl": ch, "is_bloom": (ch.values > th).astype(int),
                             "alert": (p >= thr).astype(int)}, index=Xf[te].index)
        periods, cur = [], None
        for ts, r in hold.iterrows():
            if r.is_bloom == 1:
                if cur is None:
                    cur = {"start": ts, "peak": 0.0}
                cur["peak"] = max(cur["peak"], r.chl)
            elif cur is not None:
                periods.append(cur); cur = None
        if cur is not None:
            periods.append(cur)
        def lead(start, cap=30):
            pre = hold[(hold.index < start) & (hold.alert == 1)
                       & (hold.index >= start - pd.Timedelta(days=cap))]
            return None if pre.empty else int((start - pre.index.min()).days)
        maj = [q for q in periods if q["peak"] >= 35]
        med = [q for q in periods if 15 <= q["peak"] < 35]
        lm = [lead(q["start"]) for q in maj]; c = [x for x in lm if x is not None]
        return dict(majors=len(maj), majors_caught=len(c), medium=len(med),
                    medium_caught=sum(1 for q in med if lead(q["start"]) is not None),
                    periods=len(periods),
                    periods_covered=sum(1 for q in periods if lead(q["start"]) is not None),
                    median_lead=int(np.median(c)) if c else None,
                    lead_range=[min(c), max(c)] if c else None)

    cA, cE = claims(pA, WATCH), claims(pE_cal, WATCH)
    print(f"\n  claims champion: {cA}")
    print(f"  claims pooled  : {cE}")

    # ---------------- figure
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.6))
    fig.patch.set_facecolor("#08131f")
    for ax in (ax1, ax2):
        ax.set_facecolor("#0d1c2b"); ax.tick_params(colors="#c9dcec")
        ax.xaxis.label.set_color("#c9dcec"); ax.yaxis.label.set_color("#c9dcec")
        ax.title.set_color("#eaf4fc")
        for s in ax.spines.values():
            s.set_color("#22415c")
        ax.grid(color="#1b3a55", lw=.55, alpha=.5)
    arms = [("A champion", 0.0, 0.0, 0.0), ("B +long-memory", 0.0269, 0.0099, 0.0455),
            ("C tuned params", 0.0058, -0.0127, 0.0245), ("D features+tuned", 0.0133, -0.0070, 0.0345),
            ("E pooled", 0.0574, 0.0291, 0.0879), ("F ensemble", 0.0456, 0.0220, 0.0709)]
    labs = [a[0] for a in arms][::-1]; v = [a[1] for a in arms][::-1]
    lo_ = [a[2] for a in arms][::-1]; hi_ = [a[3] for a in arms][::-1]
    cols = ["#7fe3b6" if l > 0 else ("#f0714f" if h < 0 else "#5a7d9a") for l, h in zip(lo_, hi_)]
    ax1.barh(range(len(labs)), v, color=cols, height=.6)
    ax1.errorbar(v, range(len(labs)), xerr=[np.array(v) - np.array(lo_), np.array(hi_) - np.array(v)],
                 fmt="none", ecolor="#d6e9f7", elinewidth=1.7, capsize=4)
    ax1.axvline(0, color="#8fb2cc", lw=1.2, ls="--")
    ax1.set_yticks(range(len(labs))); ax1.set_yticklabels(labs, fontsize=10)
    ax1.set_xlabel("ΔAUC vs champion on the frozen holdout (95% CI)")
    ax1.set_title("Which change actually helps? (shipped labelling, parity 0.8987)", fontsize=12.5, pad=10)
    ax1.text(.98, .04, "B gains here but LOSES on inner CV (-0.0246)\n-> contradiction, not an improvement",
             transform=ax1.transAxes, ha="right", color="#f0b95f", fontsize=8.5)
    prA = precision_recall_curve(yte, pA); prE = precision_recall_curve(yte, pE_cal)
    base = yte.mean()
    ax2.plot(prA[1], prA[0], color="#8fb2cc", lw=2, label=f"champion  PR-AUC {average_precision_score(yte,pA):.3f}")
    ax2.plot(prE[1], prE[0], color="#7fe3b6", lw=2.4, label=f"pooled  PR-AUC {average_precision_score(yte,pE_cal):.3f}")
    ax2.axhline(base, color="#f0714f", lw=1.4, ls=":", label=f"no-skill {base:.3f}")
    ax2.set_xlabel("recall"); ax2.set_ylabel("precision")
    ax2.set_title("Precision-recall on the frozen holdout", fontsize=12.5, pad=10)
    ax2.legend(facecolor="#0d1c2b", edgecolor="#22415c", labelcolor="#c9dcec", fontsize=9, loc="lower left")
    fig.suptitle("California — better numbers, and how they were earned", color="#eaf4fc", fontsize=15, y=.97)
    fig.text(.5, .015, "48,000 extra station-days from three more piers, made usable by expressing every chlorophyll "
                       "feature in units of that site-month's own p90", ha="center", color="#8fb2cc", fontsize=9.5)
    fig.tight_layout(rect=[0, .03, 1, .94])
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG, dpi=140, facecolor=fig.get_facecolor())
    print(f"\nwrote {FIG} and data/bloomshield_pooled.joblib")
    return 0


if __name__ == "__main__":
    sys.exit(main())
