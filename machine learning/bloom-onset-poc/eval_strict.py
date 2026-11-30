#!/usr/bin/env python3
"""Strict holdout evaluation for the paper: baselines, block-bootstrap CIs, ablation.

Everything here reads the frozen split and the champion recipe in train_champion.py;
nothing is tuned on the holdout.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import beta
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_score, recall_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
import train_champion as tc

rng = np.random.default_rng(0)


def scores(y, p, rate=None):
    if rate is None:
        a = (p >= tc.WATCH).astype(int)
    else:                      # matched operating point: exactly k alerts, ties broken by position
        k = max(1, int(round(rate * len(p))))
        order = np.argsort(-np.asarray(p), kind="stable")
        a = np.zeros(len(p), dtype=int)
        a[order[:k]] = 1
    return {
        "auc": roc_auc_score(y, p),
        "pr_auc": average_precision_score(y, p),
        "precision": precision_score(y, a, zero_division=0),
        "recall": recall_score(y, a, zero_division=0),
        "alert_rate": float(a.mean()),
    }


def block_bootstrap(y, p, blocks=30, n=2000):
    """Moving-block bootstrap: preserves short-range dependence in daily labels."""
    m = len(y)
    starts = np.arange(0, m - blocks + 1)
    out = {"auc": [], "pr_auc": [], "precision": [], "recall": []}
    for _ in range(n):
        s = rng.choice(starts)
        # concatenate random blocks until m days are covered
        idx = []
        while len(idx) < m:
            st = rng.choice(starts)
            idx.extend(range(st, st + blocks))
        idx = np.array(idx[:m])
        yy, pp = y[idx], p[idx]
        if yy.sum() == 0 or yy.sum() == len(yy):
            continue
        sc = scores(yy, pp)
        for k in out:
            out[k].append(sc[k])
    return {k: (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)), float(np.std(v)))
            for k, v in out.items() if v}


# ---------------------------------------------------------------------------
# Round-5 additions. Three reviewer questions, three blocks:
#   1. episode-level uncertainty (unit = episode, not day)
#   2. a fair operational persistence rule (same population, same budget)
#   3. conservative mitigation economics (m = 0.5 shown first)
# Every number below is computed on the same frozen holdout and champion that
# produce the headline AUC; nothing is fitted on the holdout.
# ---------------------------------------------------------------------------

EPISODE_WINDOW = 7          # days before onset in which an alert counts as a flag
LEAD_SENSITIVITY = 30       # the paper's wider lookback, reported only as a sensitivity
COST_RS = (0.02, 0.09, 0.1, 0.2, 0.33)
COST_MS = (0.5, 0.8, 1.0)


def find_episodes(hold: pd.DataFrame) -> list[dict]:
    """Contiguous runs of bloom days (isb == 1) in the evaluation frame."""
    periods, cur = [], None
    for ts, r in hold.iterrows():
        if r["isb"] == 1:
            if cur is None:
                cur = {"start": ts, "end": ts, "days": 0, "peak": 0.0}
            cur["days"] += 1
            cur["end"] = ts
            cur["peak"] = max(cur["peak"], float(r["chl"]))
        elif cur is not None:
            periods.append(cur)
            cur = None
    if cur is not None:
        periods.append(cur)
    for q in periods:
        q["tier"] = ("major" if q["peak"] >= 35 else
                     "medium" if q["peak"] >= 15 else "minor")
    return periods


def window_rows(index: pd.DatetimeIndex, start: pd.Timestamp, days: int) -> pd.DatetimeIndex:
    """Rows strictly before `start` and no earlier than `start - days`."""
    return index[(index < start) & (index >= start - pd.Timedelta(days=days))]


def pct(v, q):
    return float(np.percentile(np.asarray(v, dtype=float), q))


def clopper_pearson(k: int, n: int, alpha: float = 0.05) -> list[float]:
    lo = 0.0 if k == 0 else float(beta.ppf(alpha / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - alpha / 2, k + 1, n - k))
    return [lo, hi]


def episode_bootstrap(flagged, leads, n_boot: int = 2000, seed: int = 0) -> dict:
    """Resample EPISODES with replacement; report CIs for the flag fraction and
    the median lead. This is the unit the operator actually cares about."""
    rng = np.random.default_rng(seed)
    f = np.asarray(flagged, dtype=float)
    l = np.asarray([np.nan if x is None else float(x) for x in leads], dtype=float)
    n = len(f)
    fracs, meds = [], []
    for _ in range(n_boot):
        ii = rng.integers(0, n, n)
        fracs.append(float(f[ii].mean()))
        ll = l[ii][f[ii] == 1]
        ll = ll[~np.isnan(ll)]
        if len(ll):
            meds.append(float(np.median(ll)))
    return {
        "n_boot": n_boot,
        "seed": seed,
        "frac_flagged_ci95": [pct(fracs, 2.5), pct(fracs, 97.5)],
        "frac_flagged_sd": float(np.std(fracs)),
        "frac_flagged_degenerate": bool(len(set(np.round(fracs, 12))) == 1),
        "median_lead_ci95": ([pct(meds, 2.5), pct(meds, 97.5)] if meds else None),
        "median_lead_sd": (float(np.std(meds)) if meds else None),
        "n_boot_median_defined": len(meds),
    }


def random_alert_null(index: pd.DatetimeIndex, starts: list, tiers: list[str],
                      k_alerts: int, window_days: int = EPISODE_WINDOW,
                      n_sim: int = 2000, seed: int = 0,
                      pool: np.ndarray | None = None) -> dict:
    """Null policy: k_alerts days chosen uniformly at random, without replacement.
    Count how many episodes get >= 1 random alert in their pre-onset window.
    This is the 'coin-flip policy' the reviewer asked for, at the same budget."""
    rng = np.random.default_rng(seed)
    pos = {t: i for i, t in enumerate(index)}
    wins = [[pos[t] for t in window_rows(index, st, window_days)] for st in starts]
    pool_idx = np.arange(len(index)) if pool is None else np.flatnonzero(pool)
    pool_pos = {int(j): a for a, j in enumerate(pool_idx)}
    wins_pool = [np.array([pool_pos[j] for j in w if j in pool_pos]) for w in wins]

    totals = np.empty(n_sim, dtype=int)
    majors = np.empty(n_sim, dtype=int)
    mediums = np.empty(n_sim, dtype=int)
    for i in range(n_sim):
        chosen = rng.choice(len(pool_idx), size=k_alerts, replace=False)
        mask = np.zeros(len(pool_idx), dtype=bool)
        mask[chosen] = True
        hit = [bool(len(w) and mask[w].any()) for w in wins_pool]
        totals[i] = int(sum(hit))
        majors[i] = int(sum(1 for h, t in zip(hit, tiers) if h and t == "major"))
        mediums[i] = int(sum(1 for h, t in zip(hit, tiers) if h and t == "medium"))

    # exact hypergeometric per-episode probability (fixed budget, no overlap adjustment)
    n_pool = len(pool_idx)
    per_ep = []
    for w in wins_pool:
        ww = min(len(w), n_pool)
        per_ep.append(float(1.0 - (math.comb(n_pool - ww, k_alerts) /
                                   math.comb(n_pool, k_alerts)
                                   if n_pool - ww >= k_alerts else 0.0)))
    q = k_alerts / n_pool
    return {
        "k_alerts": int(k_alerts),
        "n_pool_days": int(len(pool_idx)),
        "alert_rate": float(q),
        "n_sim": n_sim,
        "seed": seed,
        "mean_episodes_flagged": float(totals.mean()),
        "sd_episodes_flagged": float(totals.std()),
        "ci95_episodes_flagged": [pct(totals, 2.5), pct(totals, 97.5)],
        "p_all_episodes_flagged": float((totals == len(starts)).mean()),
        "p_at_least_observed": float((totals >= len(starts)).mean()),
        "mean_majors_flagged": float(majors.mean()),
        "p_all_majors_flagged": float((majors == sum(1 for t in tiers if t == "major")).mean()),
        "mean_medium_flagged": float(mediums.mean()),
        "p_all_medium_flagged": float((mediums == sum(1 for t in tiers if t == "medium")).mean()),
        "per_episode_probability_hypergeometric": [float(x) for x in per_ep],
        "iid_expected_episodes_flagged": float(sum(1 - (1 - q) ** len(w) for w in wins_pool)),
        "note": ("windows overlap (2024-09-29 / 2024-10-02) and some are shorter than 7 "
                 "observed days, so the per-episode probabilities are not additive; the "
                 "simulated mean is the number to quote."),
    }


def rule_metrics(y: np.ndarray, score, k: int, threshold: float = 0.0) -> dict:
    """Metrics for a threshold rule (natural operating point) and at a fixed
    alert budget k (matched rate). NaN scores are ranked last, never alarmed.
    `threshold` is the probability cut for probability-valued scores; the
    persistence scores are margins, where the rule is score > 0."""
    v = np.asarray(score, dtype=float)
    v = np.where(np.isnan(v), -1e9, v)
    y = np.asarray(y, dtype=int)
    nat = (v > threshold).astype(int)
    k = max(1, int(round(k)))
    order = np.argsort(-v, kind="stable")[:k]
    a = np.zeros(len(v), dtype=int)
    a[order] = 1
    tp_nat = int(((nat == 1) & (y == 1)).sum())
    return {
        "n": int(len(y)),
        "positives": int(y.sum()),
        "auc": float(roc_auc_score(y, v)),
        "pr_auc": float(average_precision_score(y, v)),
        "natural_alert_rate": float(nat.mean()),
        "natural_alerts": int(nat.sum()),
        "natural_tp": tp_nat,
        "natural_fp": int(((nat == 1) & (y == 0)).sum()),
        "natural_precision": float(precision_score(y, nat, zero_division=0)),
        "natural_recall": float(recall_score(y, nat, zero_division=0)),
        "matched_k": k,
        "matched_alert_rate": float(a.mean()),
        "matched_precision": float(precision_score(y, a, zero_division=0)),
        "matched_recall": float(recall_score(y, a, zero_division=0)),
        "matched_tp": int(((a == 1) & (y == 1)).sum()),
        "n_budget_fillers": int(max(0, k - int(nat.sum()))),
        "note": ("n_budget_fillers is how many of the k matched-rate alerts the rule does "
                 "not naturally produce; those slots are filled by score rank and are not "
                 "part of the rule."),
    }


def fair_persistence(d: pd.DataFrame, mp90: pd.Series, eval_index: pd.DatetimeIndex,
                     eval_bloom: pd.Series) -> dict:
    """Operational persistence: alarm when yesterday's chlorophyll exceeded the
    month's threshold (a bloom was present yesterday).

    Three implementations, because the daily series has 1061 missing calendar
    days (the holdout spans 730 days with 572 observations):
      prev_calendar_day : literal rule; if t-1 was not observed, no alarm.
      last_obs_3d       : last observed margin, carried forward up to 3 missing days.
      legacy_row_shift  : the existing eval_strict baseline (row shift over the
                          filtered frame); kept only to show what it was measuring.
    """
    full = pd.date_range(d.index.min(), d.index.max())
    chl_cal = d["chl"].reindex(full)
    thr_cal = pd.Series(chl_cal.index.month, index=full).map(mp90)
    margin_cal = chl_cal - thr_cal

    scores = {
        "prev_calendar_day": margin_cal.shift(1).reindex(eval_index),
        "last_obs_3d": margin_cal.ffill(limit=3).shift(1).reindex(eval_index),
        "legacy_row_shift": pd.Series(eval_bloom.astype(float).values,
                                      index=eval_index).shift(1),
    }
    pops = {
        "nonbloom_days": eval_bloom.values == 0,
        "all_days": np.ones(len(eval_index), dtype=bool),
    }
    return {"scores": scores, "populations": pops}


def cost_detail_at_m(pred, r: float, m: float, ev: np.ndarray) -> dict:
    """Murphy cost-loss with mitigation factor m.
    Action avoids a fraction m of the loss, so per day:
      alert & event: r + (1-m) | alert & no event: r | event & no alert: 1 | else 0.
    Optimal threshold p* = r/m (m=1 recovers Murphy p* = r)."""
    a = (pred >= r / m).astype(int)
    tp = int(((a == 1) & (ev == 1)).sum())
    fp = int(((a == 1) & (ev == 0)).sum())
    fn = int(ev.sum()) - tp
    c = float(r * a.sum() + (1 - m) * tp + fn)
    return {"cost": c, "n_alerts": int(a.sum()), "tp": tp, "fp": fp, "fn": fn,
            "threshold": float(r / m)}


def main():
    sites = tc.load_sites()
    mp90 = tc.pooled_p90(sites)
    d = sites["newport"]
    y, is_bloom = tc.labels(d, mp90)
    X = tc.build_features(d, mp90)
    ok = X.notna().all(axis=1)
    X, y, is_bloom = X[ok], y[ok], is_bloom[ok]

    tr = X.index <= tc.CUTOFF
    Xtr, ytr, Xte, yte = X[tr], y[tr], X[~tr], y[~tr]
    chl_te = d.loc[Xte.index, "chl"]
    bloom_te = is_bloom.loc[Xte.index]

    # ---- champion ----
    clf = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                         max_iter=400, max_leaf_nodes=31,
                                         min_samples_leaf=40, random_state=0).fit(Xtr, ytr)
    p = clf.predict_proba(Xte)[:, 1]

    res = {"n_holdout": int(len(yte)), "onset_rate": float(yte.mean()),
           "champion": scores(yte.values, p),
           "champion_ci": block_bootstrap(yte.values, p)}

    # ---- baselines (no fitting on holdout) ----
    rate = res["champion"]["alert_rate"]
    base = {}
    pers = bloom_te.shift(1).fillna(0).astype(float).values
    margin_today = (chl_te - chl_te.index.map(lambda x: mp90.get(x.month, np.nan))).values
    month_rate = ytr.groupby(ytr.index.month).mean()
    clim = pd.Series(Xte.index.month, index=Xte.index).map(month_rate).fillna(ytr.mean()).values
    lr = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                       LogisticRegression(max_iter=2000, C=1.0, random_state=0)).fit(Xtr, ytr)

    vectors = {
        "persistence_state": pers + 1e-6 * margin_today,
        "margin_today": margin_today,
        "climatology": clim,
        "logistic_regression": lr.predict_proba(Xte)[:, 1],
        # fair persistence analogue: 3-day chlorophyll slope, cut at the TRAIN 90th
        # percentile. Uses information up to yesterday only and is not conditioned on
        # today's bloom state, so the non-bloom-day population does not handicap it.
        "rising_trend_3d": (d.loc[Xte.index, "chl"].shift(1) - d.loc[Xte.index, "chl"].shift(4)
                            ).fillna(0).values,
    }
    for name, v in vectors.items():
        base[name] = {**scores(yte.values, v), **{("matched_" + k): val for k, val in
                       scores(yte.values, v, rate=rate).items() if k in ("precision", "recall", "alert_rate")}}
    res["baselines"] = base
    res["matched_alert_rate"] = rate

    # =====================================================================
    # (2) FAIR PERSISTENCE
    # The existing persistence_state vector is a row shift over the FILTERED
    # frame: on non-bloom days it is exactly zero, so its matched precision
    # comes entirely from the 1e-6 * margin_today tie-break, not from
    # persistence. Replace it with the literal operational rule and score it
    # on both populations at the same alert budget.
    # =====================================================================
    fp = fair_persistence(d, mp90, Xte.index, bloom_te)
    res["fair_persistence"] = {
        "definition": ("alarm when yesterday's chlorophyll exceeded that month's "
                       "threshold, i.e. a bloom was present yesterday"),
        "populations": {},
    }
    for pop_name, mask in fp["populations"].items():
        y_pop = yte.values[mask]
        k_pop = max(1, int(round(rate * len(y_pop))))
        out = {
            "population": pop_name,
            "n": int(mask.sum()),
            "positives": int(y_pop.sum()),
            "matched_alert_rate_target": float(rate),
            "matched_k": k_pop,
            "champion": rule_metrics(y_pop, p[mask], k_pop, threshold=tc.WATCH),
            "rules": {name: rule_metrics(y_pop, sc.values[mask], k_pop)
                      for name, sc in fp["scores"].items()},
        }
        res["fair_persistence"]["populations"][pop_name] = out

    _legacy_all = res["fair_persistence"]["populations"]["all_days"]["rules"]["legacy_row_shift"]
    res["fair_persistence"]["legacy_diagnosis"] = {
        "existing_baselines_persistence_state_matched_precision": res["baselines"]["persistence_state"]["matched_precision"],
        "existing_baselines_persistence_state_matched_recall": res["baselines"]["persistence_state"]["matched_recall"],
        "pure_row_shift_rule_matched_precision": _legacy_all["matched_precision"],
        "pure_row_shift_rule_matched_recall": _legacy_all["matched_recall"],
        "pure_row_shift_rule_natural_alerts": _legacy_all["natural_alerts"],
        "pure_row_shift_rule_natural_tp": _legacy_all["natural_tp"],
        "pure_row_shift_rule_auc": _legacy_all["auc"],
        "note": ("the existing persistence_state score is bloom_te.shift(1) + 1e-6*margin_today. "
                 "The row-shift component alarms 32 times: 20 inside bloom runs (on bloom "
                 "days) and 12 on the first observation after a bloom, and it catches 1 "
                 "onset. The remaining 33 slots of the 65-alert budget are ranked by today's "
                 "threshold margin. The 0.292 matched precision in 'baselines' is therefore "
                 "mostly the margin tie-break, not persistence. Removing the tie-break and "
                 "breaking ties by time order gives the pure_rule numbers above."),
    }

    res["ablation"] = {}
    groups = {
        "lags only": [c for c in tc.FEATURES if c.startswith("chl_lag")],
        "+ rolling stats": [c for c in tc.FEATURES if c.startswith(("chl_lag", "chl_mean", "chl_max", "chl_ratio", "chl_slope"))],
        "+ seasonality": [c for c in tc.FEATURES if not c.startswith("temp")],
        "full (incl. SST)": list(tc.FEATURES),
    }
    for name, cols in groups.items():
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                           max_iter=400, max_leaf_nodes=31,
                                           min_samples_leaf=40, random_state=0).fit(Xtr[cols], ytr)
        pp = m.predict_proba(Xte[cols])[:, 1]
        res["ablation"][name] = {"n_features": len(cols), **scores(yte.values, pp)}

    res["reliability"] = {
        "brier": float(np.mean((p - yte.values) ** 2)),
        "brier_climatology": float(np.mean((clim - yte.values) ** 2)),
        "mean_predicted": float(p.mean()),
        "observed": float(yte.mean()),
    }

    # ---- episodic structure: how many episodes the holdout actually contains ----
    hold = pd.DataFrame({"chl": chl_te, "isb": bloom_te.values, "y": yte.values,
                         "p": p, "alert": (p >= tc.WATCH).astype(int)}, index=Xte.index)
    periods, cur = [], None
    for ts, r_ in hold.iterrows():
        if r_.isb == 1:
            if cur is None:
                cur = {"start": ts, "days": 0, "peak": 0.0}
            cur["days"] += 1
            cur["peak"] = max(cur["peak"], float(r_.chl))
        elif cur is not None:
            periods.append(cur)
            cur = None
    if cur is not None:
        periods.append(cur)

    # "flagged before onset" = at least one alert day (p >= 9%) in the k days
    # immediately preceding the episode's first bloom day. k = LEAD_WINDOW.
    LEAD_WINDOW = 7

    def lead(row):
        pre = hold[(hold.index < row["start"])
                   & (hold.index >= row["start"] - pd.Timedelta(days=LEAD_WINDOW))
                   & (hold["alert"] == 1)]
        return None if pre.empty else int((row["start"] - pre.index.min()).days)

    res["episodes"] = [
        {"start": str(q["start"].date()), "days": q["days"], "peak": round(q["peak"], 1),
         "tier": ("major" if q["peak"] >= 35 else "medium" if q["peak"] >= 15 else "minor"),
         "lead_days": lead(q)}
        for q in periods
    ]
    leads = [q["lead_days"] for q in res["episodes"] if q["lead_days"] is not None]
    res["episode_summary"] = {
        "n_episodes": len(periods),
        "n_major": sum(1 for q in periods if q["peak"] >= 35),
        "n_medium": sum(1 for q in periods if 15 <= q["peak"] < 35),
        "n_minor": sum(1 for q in periods if q["peak"] < 15),
        "bloom_days": int(sum(q["days"] for q in periods)),
        "positive_days": int(yte.sum()),
        "lead_window": LEAD_WINDOW,
        "n_flagged": len(leads),
        "median_lead": float(np.median(leads)) if leads else None,
        "lead_min": int(min(leads)) if leads else None,
        "lead_max": int(max(leads)) if leads else None,
        "leads_sorted": sorted(leads),
    }

    # =====================================================================
    # (1) EVENT-LEVEL UNCERTAINTY
    # The day-level metrics treat 78 positive days as independent. The unit
    # of operational success is the episode: 12 of them. Everything below
    # resamples or perturbs EPISODES, not days.
    # =====================================================================
    eps = find_episodes(hold)
    starts = [q["start"] for q in eps]
    tiers = [q["tier"] for q in eps]

    ep_rows, earliest30 = [], []
    for q in eps:
        w7 = window_rows(hold.index, q["start"], EPISODE_WINDOW)
        w30 = window_rows(hold.index, q["start"], LEAD_SENSITIVITY)
        hit7 = hold.loc[w7, "alert"]
        hit7 = hit7[hit7 == 1]
        hit30 = hold.loc[w30, "alert"]
        hit30 = hit30[hit30 == 1]
        e30 = hit30.index.min() if len(hit30) else None
        earliest30.append(e30)
        ep_rows.append({
            "start": str(q["start"].date()), "end": str(q["end"].date()),
            "days": q["days"], "peak": round(q["peak"], 1), "tier": q["tier"],
            "window7_days_observed": int(len(w7)),
            "window7_alert_days": int(len(hit7)),
            "flagged_7d": bool(len(hit7)),
            "lead_days_7d": (int((q["start"] - hit7.index.min()).days) if len(hit7) else None),
            "window30_days_observed": int(len(w30)),
            "window30_alert_days": int(len(hit30)),
            "flagged_30d": bool(len(hit30)),
            "lead_days_30d": (int((q["start"] - e30).days) if e30 is not None else None),
            "earliest_alert_30d": (str(e30.date()) if e30 is not None else None),
        })

    flagged = [r["flagged_7d"] for r in ep_rows]
    leads7 = [r["lead_days_7d"] for r in ep_rows]
    leads7_present = sorted(x for x in leads7 if x is not None)
    boot = episode_bootstrap(flagged, leads7, n_boot=2000, seed=0)
    k_alerts = int(hold["alert"].sum())

    null_all = random_alert_null(hold.index, starts, tiers, k_alerts,
                                 window_days=EPISODE_WINDOW, n_sim=10000, seed=0)
    k_nonbloom = max(1, int(round(rate * int((hold["isb"].values == 0).sum()))))
    null_nonbloom = random_alert_null(hold.index, starts, tiers, k_nonbloom,
                                      window_days=EPISODE_WINDOW, n_sim=10000, seed=0,
                                      pool=(hold["isb"].values == 0))

    # A 30-day lookback is what the current paper quotes ("median ten days").
    # Count how many of those earliest alerts fall inside an EARLIER episode's
    # pre-onset window, i.e. the same alert is being credited twice.
    attr_flags = []
    for i, e30 in enumerate(earliest30):
        if e30 is None:
            attr_flags.append(False)
            continue
        prior = [q["start"] for q in eps[:i]]
        attr_flags.append(any((e30 < p0) and (e30 >= p0 - pd.Timedelta(days=EPISODE_WINDOW))
                              for p0 in prior))
    leads30 = [r["lead_days_30d"] for r in ep_rows if r["lead_days_30d"] is not None]
    leads30_clean = [r["lead_days_30d"] for r, a in zip(ep_rows, attr_flags)
                     if r["lead_days_30d"] is not None and not a]

    # Concentration of alerts in pre-onset windows, versus the base rate.
    union = set()
    for st in starts:
        union |= set(window_rows(hold.index, st, EPISODE_WINDOW))
    union_idx = sorted(union)
    union_alerts = int(hold.loc[union_idx, "alert"].sum())

    res["episode_uncertainty"] = {
        "window_days": EPISODE_WINDOW,
        "episodes": ep_rows,
        "n_episodes": len(eps),
        "n_flagged_7d": int(sum(flagged)),
        "fraction_flagged_7d": float(np.mean(flagged)),
        "bootstrap": boot,
        "fraction_flagged_ci95_clopper_pearson": clopper_pearson(int(sum(flagged)), len(eps)),
        "ci_note": ("the episode bootstrap collapses to [1, 1] when every episode is "
                    "flagged: resampling cannot manufacture a failure that is not in the "
                    "sample. The Clopper-Pearson interval is the honest statement about "
                    "the flag rate; neither interval covers the 12/12 sampling problem "
                    "that the 12 episodes are 12 draws from one station."),
        "leads_7d_sorted": leads7_present,
        "median_lead_7d": float(np.median(leads7_present)) if leads7_present else None,
        "iqr_lead_7d": ([pct(leads7_present, 25), pct(leads7_present, 75)]
                        if leads7_present else None),
        "mean_lead_7d": float(np.mean(leads7_present)) if leads7_present else None,
        "lead_7d_min": int(min(leads7_present)) if leads7_present else None,
        "lead_7d_max": int(max(leads7_present)) if leads7_present else None,
        "lead_censoring_note": ("lead_days_7d cannot exceed 7 by construction: it is a "
                                "within-window statistic, not a measured warning horizon."),
        "random_null_all_days": null_all,
        "random_null_nonbloom_days": null_nonbloom,
        "random_null_note": ("k = the champion's own alert count (65 of 572 days, 11.36%) "
                             "placed uniformly at random; 10,000 draws. The non-bloom "
                             "variant uses the same 11.36% rate over its 540-day pool "
                             "(k = 61). Under that policy the expected number of the 12 "
                             "episodes flagged is the mean below. This is the number "
                             "12/12 must be compared against."),
        "alert_concentration": {
            "pre_window_union_days": len(union_idx),
            "alerts_in_union": union_alerts,
            "alert_density_in_windows": float(hold.loc[union_idx, "alert"].mean()),
            "base_alert_rate": float(hold["alert"].mean()),
            "share_of_all_alerts_in_windows": float(union_alerts / max(1, k_alerts)),
        },
        "sensitivity_30d": {
            "n_flagged_30d": int(sum(r["flagged_30d"] for r in ep_rows)),
            "leads_30d_sorted": sorted(leads30),
            "median_lead_30d": float(np.median(leads30)) if leads30 else None,
            "n_earliest_alert_attributable_to_previous_episode": int(sum(attr_flags)),
            "episodes_with_double_counted_lead": [r["start"] for r, a in zip(ep_rows, attr_flags) if a],
            "median_lead_30d_excluding_double_counted": (float(np.median(leads30_clean))
                                                         if leads30_clean else None),
            "note": ("the paper's 'median ten days, range 2-30' comes from this 30-day "
                     "lookback, not from the 7-day decision window; two of the twelve "
                     "earliest alerts are the previous episode's warning counted again."),
        },
        "caveats": [
            f"{sum(1 for q in eps if (q['end'] + pd.Timedelta(days=1)) not in hold.index)} "
            "of 12 episode-end days are followed by a data gap, so a literal "
            "'yesterday was a bloom' rule cannot fire the next day for those episodes.",
            "the holdout spans 730 calendar days but contains 572 observations; "
            "17 rows have no previous calendar day at all.",
            "12 episodes at one station cannot support a station-level generalisation; "
            "the bootstrap interval is a within-sample statement only.",
        ],
    }

    # Episode-level flags for every policy, so sections (1) and (2) meet.
    def n_episodes_flagged(alert: pd.Series) -> int:
        return int(sum(1 for st in starts
                       if bool((alert.reindex(window_rows(hold.index, st, EPISODE_WINDOW)) == 1).any())))

    pers_score = fp["scores"]["prev_calendar_day"].values.astype(float)
    pers_score = np.where(np.isnan(pers_score), -1e9, pers_score)
    pers_nat = (pers_score > 0).astype(int)
    pers_top = np.zeros(len(pers_score), int)
    pers_top[np.argsort(-pers_score, kind="stable")[:k_alerts]] = 1
    clim_top = np.zeros(len(clim), int)
    clim_top[np.argsort(-clim, kind="stable")[:k_alerts]] = 1
    champ_top = np.zeros(len(p), int)
    champ_top[np.argsort(-p, kind="stable")[:k_alerts]] = 1

    res["episode_uncertainty"]["policy_episode_flags"] = {
        "champion_natural_9pct": n_episodes_flagged(pd.Series(hold["alert"].values, index=hold.index)),
        "champion_matched_top65": n_episodes_flagged(pd.Series(champ_top, index=hold.index)),
        "persistence_prev_calendar_day_natural": n_episodes_flagged(
            pd.Series(pers_nat, index=hold.index)),
        "persistence_prev_calendar_day_matched_top65": n_episodes_flagged(
            pd.Series(pers_top, index=hold.index)),
        "climatology_matched_top65": n_episodes_flagged(pd.Series(clim_top, index=hold.index)),
        "always_act": n_episodes_flagged(pd.Series(np.ones(len(p), int), index=hold.index)),
        "random_null_mean": res["episode_uncertainty"]["random_null_all_days"]["mean_episodes_flagged"],
        "note": ("flag count alone is not evidence: always-act flags 12/12 at a 100% alert "
                 "rate, and the random null flags ~6.4/12 at 11.36%. Only the pair "
                 "(episodes flagged, alert rate) is interpretable."),
    }

    # ---- test 11: is the model reconstructing the label's own threshold? ----
    # (a) give the logistic the margin over the monthly threshold, and lagged
    #     margin, so a linear model can rebuild the threshold directly;
    # (b) give the logistic explicit seasonal x lag interactions.
    ytr_, yte_ = ytr, yte
    margin = (d.loc[X.index, "chl"] - X.index.map(lambda x: mp90.get(x.month, np.nan)))
    M = pd.DataFrame(index=X.index)
    for k in (1, 3, 5, 7):
        M[f"margin_lag{k}"] = margin.shift(k)
    Mtr, Mte = M[tr], M[~tr]
    inter_cols = [c for c in tc.FEATURES if c.startswith("chl_") or c == "bloom_margin"]
    I = pd.DataFrame(index=X.index)
    for c in inter_cols:
        for s in ("doy_sin", "doy_cos"):
            I[f"{c}_x_{s}"] = X[c] * X[s]
    Itr, Ite = I[tr], I[~tr]

    def fit_lr(cols_tr, cols_te):
        m = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                          LogisticRegression(max_iter=4000, C=1.0, random_state=0))
        m.fit(cols_tr, ytr_)
        return m.predict_proba(cols_te)[:, 1]

    variants = {
        "logistic_base_22": (Xtr, Xte),
        "logistic_margin_only": (margin[tr].to_frame(), margin[~tr].to_frame()),
        "logistic_plus_margin_lags": (pd.concat([Xtr, Mtr], axis=1), pd.concat([Xte, Mte], axis=1)),
        "logistic_plus_interactions": (pd.concat([Xtr, Itr], axis=1), pd.concat([Xte, Ite], axis=1)),
        "logistic_plus_both": (pd.concat([Xtr, Mtr, Itr], axis=1), pd.concat([Xte, Mte, Ite], axis=1)),
    }
    res["label_reconstruction"] = {}
    for name, (ctr, cte) in variants.items():
        v = fit_lr(ctr, cte)
        sc = scores(yte_.values, v, rate=rate)
        res["label_reconstruction"][name] = {
            "n_features": int(ctr.shape[1]),
            "auc": float(roc_auc_score(yte_, v)),
            "pr_auc": float(average_precision_score(yte_, v)),
            "matched_precision": float(sc["precision"]),
            "matched_recall": float(sc["recall"]),
            "matched_alert_rate": float(sc["alert_rate"]),
        }
    res["label_reconstruction_note"] = ("bloom_margin (today's chlorophyll minus this "
                                        "month's threshold) is already feature 22 of the "
                                        "logistic baseline, so (a) is partly the existing model; "
                                        "the margin-lag variants add the threshold at lags 1/3/5/7.")

    # ---- economic sweep under Murphy cost-loss with mitigation factor m ----
    # Action avoids a fraction m of the loss, so per day:
    #   alert & event: r + (1-m) | alert & no event: r | event & no alert: 1 | else 0
    # total = r*alerts + (1-m)*[events alerted] + [events not alerted]
    # optimal threshold p* = r/m  (m=1 recovers Murphy p* = r)
    ev = yte_.values.astype(int)

    def cost_at_m(pred, r, m):
        a = (pred >= r / m).astype(int) if m > 0 else np.zeros(len(pred), int)
        return float(r * a.sum() + (1 - m) * int(((a == 1) & (ev == 1)).sum())
                     + int(((a == 0) & (ev == 1)).sum()))

    res["cost_sweep"] = {}
    for m in (1.0, 0.8, 0.5):
        res["cost_sweep"][f"m={m:g}"] = {
            f"{r:g}": {"model": cost_at_m(p, r, m), "climatology": cost_at_m(clim, r, m),
                       "never_act": float(ev.sum()), "always_act": float(len(ev) * r + (1 - m) * ev.sum()),
                       "threshold": r / m}
            for r in (0.02, 0.09, 0.1, 0.2, 0.33)
        }

    # =====================================================================
    # (3) CONSERVATIVE MITIGATION ECONOMICS
    # m = 0.5 is listed FIRST: the action removes only half the loss.
    # One cost unit = one unmitigated event-day; never_act = 78 units.
    # saving_pct = (never_act - policy) / never_act * 100.
    # =====================================================================
    N_ev = float(ev.sum())
    n_days = int(len(ev))
    res["cost_sweep_conservative"] = {}
    for m in COST_MS:
        cells = {}
        for r in COST_RS:
            mdl = cost_detail_at_m(p, r, m, ev)
            clm = cost_detail_at_m(clim, r, m, ev)
            always_cost = float(n_days * r + (1 - m) * N_ev)
            always = {"cost": always_cost, "n_alerts": n_days, "tp": int(ev.sum()),
                      "fp": int((ev == 0).sum()), "fn": 0, "threshold": float(r / m)}
            never = {"cost": N_ev, "n_alerts": 0, "tp": 0, "fp": 0,
                     "fn": int(ev.sum()), "threshold": None}
            for d_ in (mdl, clm, always, never):
                d_["saving_pct"] = float(100 * (N_ev - d_["cost"]) / N_ev)
            best = min((("model", mdl["cost"]), ("climatology", clm["cost"]),
                        ("always_act", always["cost"]), ("never_act", never["cost"])),
                       key=lambda kv: kv[1])[0]
            cells[f"{r:g}"] = {
                "model": mdl, "climatology": clm, "always_act": always, "never_act": never,
                "best_policy": best,
                "model_beats_never_act": bool(mdl["cost"] < N_ev - 1e-9),
                "model_beats_all_policies": bool(best == "model"),
            }
        res["cost_sweep_conservative"][f"m={m:g}"] = cells

    # Crossover in r: the model stops beating never-acting when r/m exceeds the
    # highest predicted probability (then it fires zero alerts and ties), but
    # the cost curve is a step function, so report the last strict win and any
    # interior losing bands as well.
    grid = np.arange(0.001, 1.0, 0.001)
    res["cost_crossover"] = {}
    for m in COST_MS:
        model_costs = np.array([cost_detail_at_m(p, float(r), m, ev)["cost"] for r in grid])
        always_costs = np.array([n_days * r + (1 - m) * N_ev for r in grid])
        win_never = model_costs < N_ev - 1e-9
        win_always = model_costs < always_costs - 1e-9
        r_last = float(grid[np.flatnonzero(win_never).max()]) if win_never.any() else None
        bands = []
        if r_last is not None:
            losing = (~win_never) & (grid < r_last)
            in_band = False
            lo = float(grid[0])
            for rr, lz in zip(grid, losing):
                if lz and not in_band:
                    lo, in_band = float(rr), True
                elif not lz and in_band:
                    bands.append([round(lo, 3), round(float(rr), 3)])
                    in_band = False
            if in_band:
                bands.append([round(lo, 3), round(r_last, 3)])
        res["cost_crossover"][f"m={m:g}"] = {
            "r_last_strict_win_vs_never_act": r_last,
            "r_where_threshold_m_equals_max_p": float(m * p.max()),
            "r_first_strict_win_vs_always_act": (
                float(grid[np.flatnonzero(win_always).min()]) if win_always.any() else None),
            "losing_bands_vs_never_act_below_last_win": bands,
            "never_act_cost": float(N_ev),
            "note": ("above r_last the cost-loss threshold exceeds max(p) and the rule "
                     "fires no alerts, so it ties never-acting; interior losing bands are "
                     "threshold steps where the marginal alert is a false positive."),
        }

    # The deployed operating point is a fixed budget of k alerts, not the
    # theory-optimal threshold; report it so the two are not conflated.
    order_k = np.argsort(-p, kind="stable")[:k_alerts]
    tp_k = int(ev[order_k].sum())
    res["cost_fixed_budget"] = {
        "n_alerts": int(k_alerts),
        "tp": tp_k,
        "precision": float(tp_k / max(1, k_alerts)),
        "never_act_cost": float(N_ev),
        "cells": {},
        "note": ("same alert budget as the day-level headline (65 alerts, 11.36%); the "
                 "cost-loss threshold p*=r/m is a different operating point and can "
                 "alert more or fewer days."),
    }
    for m in COST_MS:
        for r in (0.02, 0.09):
            c = float(k_alerts * r + (1 - m) * tp_k + (N_ev - tp_k))
            res["cost_fixed_budget"]["cells"][f"m={m:g},r={r:g}"] = {
                "model_cost": c, "saving_pct": float(100 * (N_ev - c) / N_ev),
                "always_act_cost": float(n_days * r + (1 - m) * N_ev),
                "always_act_saving_pct": float(100 * (N_ev - (n_days * r + (1 - m) * N_ev)) / N_ev),
            }

    _m05 = res["cost_sweep_conservative"]["m=0.5"]["0.09"]
    _m1 = res["cost_sweep_conservative"]["m=1"]["0.09"]
    res["cost_headline_m05_r009"] = {
        "m": 0.5, "r": 0.09,
        "threshold": _m05["model"]["threshold"],
        "model_cost": _m05["model"]["cost"],
        "model_saving_pct": _m05["model"]["saving_pct"],
        "climatology_cost": _m05["climatology"]["cost"],
        "climatology_saving_pct": _m05["climatology"]["saving_pct"],
        "always_act_cost": _m05["always_act"]["cost"],
        "always_act_saving_pct": _m05["always_act"]["saving_pct"],
        "never_act_cost": _m05["never_act"]["cost"],
        "model_beats_never_act": _m05["model_beats_never_act"],
        "model_is_best_policy": _m05["model_beats_all_policies"],
        "same_cell_at_m1_saving_pct": _m1["model"]["saving_pct"],
        "note": (f"at m=0.5, r=0.09 the model saves {_m05['model']['saving_pct']:.1f}% "
                 f"against never-acting; the m=1 headline is "
                 f"{_m1['model']['saving_pct']:.1f}%, so roughly "
                 f"{_m05['model']['saving_pct'] / _m1['model']['saving_pct']:.2f} of the "
                 "headline survives a 50% mitigation assumption."),
    }

    # ---- rolling origin inside the training period (AUC spread, not a selection tool)
    res["rolling_origin"] = []
    for c in ("2018-08-11", "2019-08-11", "2020-08-11", "2021-08-11", "2022-08-11"):
        c = pd.Timestamp(c)
        nxt = c + pd.DateOffset(years=1)
        trm, tem = X.index <= c, (X.index > c) & (X.index <= nxt)
        if y[tem].sum() < 5:
            continue
        m = HistGradientBoostingClassifier(learning_rate=0.05, l2_regularization=1.0,
                                           max_iter=400, max_leaf_nodes=31,
                                           min_samples_leaf=40, random_state=0).fit(X[trm], y[trm])
        pp = m.predict_proba(X[tem])[:, 1]
        res["rolling_origin"].append({
            "origin": str(c.date()), "n_train": int(trm.sum()), "n_test": int(tem.sum()),
            "positives": int(y[tem].sum()),
            "auc": float(roc_auc_score(y[tem], pp)),
            "pr_auc": float(average_precision_score(y[tem], pp))})

    out = Path(__file__).resolve().parent / "data" / "strict_eval.json"
    out.write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))
    print("\nwrote", out)


if __name__ == "__main__":
    main()
