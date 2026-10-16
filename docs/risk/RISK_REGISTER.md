# BloomShield v4 — Risk Register
## Rescored for the software-only model, with triggers and owners

**Date:** Oct 10, 2026 · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Scale:** L = likelihood (1 rare … 5 near-certain) · I = impact
(1 minor … 5 project-ending) · score = L × I

---

## 1. Existential / gate risks

| ID | Risk | L | I | Score | Mitigation | Trigger to act | Owner |
|---|---|---|---|---|---|---|---|
| R1 | **No plant data (G1/K1)** — the product cannot be validated | 4 | 5 | **20** | Mentor introductions; NDA-first; 10-field request sheet; fallback narrative | Nov 15 read-out | Ahmd |
| R2 | **Bloom cost is invisible in plant records (K2)** — no usable signal | 3 | 5 | **15** | Pre-registered tests; matched baselines; report null honestly | Retrospective run #1 | Ahmad H. |
| R3 | **Model cannot beat the naive baseline (K3)** | 3 | 4 | 12 | Simple, auditable terms; winners weighted to verifiable data (production, chemicals) | Backtest result | Ahmad H. |
| R4 | **Operators reject the premise (K4)** | 3 | 5 | 15 | 10 discovery conversations before building further; ask cost questions, not pitch questions | After 5 calls with no owned pain | Faisal |
| R5 | Lysis-avoidance advantage is wrong (K5) | 2 | 4 | 8 | Literature-only hedging; design rule kept because it is defensible even if the advantage is modest | Any credible counter-evidence | Mohammed |

## 2. Technical risks

| ID | Risk | L | I | Score | Mitigation |
|---|---|---|---|---|---|
| R6 | Satellite/CMEMS latency or cloud cover makes `L(d)` unusable during the critical window | 4 | 3 | 12 | Plant observations + surrogates as primary in-event; satellite as lead indicator; confidence shown |
| R7 | Surrogate↔fouling correlation is weak at the partner plant | 3 | 4 | 12 | Pre-registered surrogate sanity test (T6); drop the surrogate and fall back to production/chemical terms |
| R8 | TEP cannot be measured online at all → model relies on proxies | 2 | 3 | 6 | Never claim a TEP sensor; use turbidity/SDI/chl-a and say so |
| R9 | Replay engine produces different results across runs (non-reproducibility) | 2 | 4 | 8 | Append-only evidence log; seeded runs; deterministic planner |
| R10 | Demo failure on stage | 2 | 4 | 8 | 90-second backup video tested twice; offline replay mode; no live dependency on external APIs |

## 3. Commercial & organisational risks

| ID | Risk | L | I | Score | Mitigation |
|---|---|---|---|---|---|
| R11 | Long B2B water cycle outlives the team's bandwidth | 4 | 3 | 12 | P0 wedge; share-of-savings option; keep the pilot-to-LOI ask small |
| R12 | Data-governance/NCA requirements block a pilot | 3 | 4 | 12 | On-prem option; data minimisation; compliance asked early, not at contracting |
| R13 | Niche ceiling (single-digit-$M ARR) disappoints stakeholders | 3 | 2 | 6 | State it early and often; expand by hazard coverage, not by inflation |
| R14 | Team bandwidth vs university load | 4 | 3 | 12 | Scope rule: cut the model's polish, never W1 coverage or the evidence discipline |
| R15 | A vendor bundles a similar feature into plant kit | 2 | 4 | 8 | Speed to a reference plant; the plant-history data moat |
| R16 | Over-claiming caught by a domain judge | 3 | 4 | 12 | Forbidden-claims list enforced at every rehearsal; every deck number in the evidence ledger |
| R17 | Key-person dependency (one member owns the model) | 3 | 3 | 9 | Pair on the FCI model; written specs (this directory) |

---

## 4. Forecast, decision-layer & measured-model risks (new in v4.1; R23 added v4.10)

These risks belong specifically to the forecast-aware framing: an alert (probability + lead time)
and a threshold that decides act-versus-wait. They are scored in the same format.

| ID | Risk | L | I | Score | Mitigation | Trigger to act | Owner |
|---|---|---|---|---|---|---|---|
| R18 | **The alert's probability `p` may not transfer to Saudi water** — our own onset model is measured (69.4% precision @ 55.8% recall, ROC-AUC 0.887 on a **572-day unseen California holdout**; 6 of 8 majors caught at the never-miss tier (7 of 8 with the ramp tier); one sudden-onset major missed), but **nothing is validated on Saudi water yet** (satellite-only replication = honest no-skill, masked AUC 0.545), and any consumed third-party forecast carries no verified marine-HAB skill figure (E13 is a freshwater lake) | 4 | 4 | **16** | Recalibrate on the plant's own record (T8, `../feasibility/RETROSPECTIVE_PROTOCOL.md` §4b) — 1–3 months of unlabeled intake data restores skill (measured in CA: raw transfer 40.5% → 57.8% zero-label); ship `p` as **measured-in-CA / labelled** for Saudi, never as a Saudi accuracy claim; expose a confidence floor below which the alert is downgraded | Any backtest where `p` fails to separate hit from no-hit events | Ahmad H. |
| R19 | **Operator distrusts a probabilistic recommendation** — wants a yes/no, not a number | 4 | 3 | 12 | Show the threshold *with the costs* so the number is auditable; offer a deterministic-rule mode; sell to the champion who owns the SOP | ≥2 of 10 discovery calls reject probability framing | Faisal |
| R20 | **False-alarm fatigue erodes trust** if the threshold is set too low (the p\* ≈ 9% default, valid only while R ≥ 9, may over-trigger) | 3 | 3 | 9 | Hysteresis (test D2); log every decision and its outcome so the true false-alarm rate is visible; keep p\* adjustable and show the trade-off | >2 pre-doses the plant judges unwarranted in a season | Mohammed |
| R21 | **Over-fitting the decision model to one plant** | 3 | 4 | 12 | Keep the rule to three interpretable cost terms (`C_fa`, `C_hit`, `C_mit`), no learned black box; report `R` with a CI; re-derive per plant, never transfer | A second plant's `R` differs >2× with no explanation | Ahmad H. |
| R22 | **Reliance on a third-party forecast feed we do not control** (accuracy, rate-limits, ToS, outage) | 3 | 3 | 9 | Treat the feed as a replaceable input behind an adapter; degrade to plant-observation surrogates and `HOLD` on stale data (G-c); never build on a single vendor | Any feed outage or ToS change | Mohammed |
| R23 | **The load-bearing intake sensor is not deployed, or fails silently** — the onset signal depends on the **intake chlorophyll probe**; satellite-only has **no skill** (masked Gulf AUC 0.545; persistence 0.614 beats it), and channels fail **channel-by-channel** (Newport chlorophyll blank since 2026-08-11 while its thermistor reports) | 4 | 4 | **16** | Deploy the intake fluorometer + thermistor **first** (Version A); sensor **redundancy + channel monitoring**; when a channel is dead, degrade to a labelled low-confidence state rather than running on a stale feed | Any channel blank while the others report | Mohammed |

**Threshold validity (applies to R18–R22).** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal
error in both costs cancels: the `p\* ≈ 9%` default holds **only while R ≥ 9** (at R = 2.5 the same
rule says **WAIT** on a 10% signal, p\* = 28.6%). Every threshold is **MODELLED** (SIMULATED), not
measured, until a plant calibrates `R`. The layer is **advisory** (human-in-the-loop) and does not
control the fouling load.

---

## 5. Top 5 to watch (weekly review)

1. **R1** — nothing else matters until a contact is in motion.
2. **R4** — the cheapest falsification test available; run conversations before building more.
3. **R2** — the result that either justifies the product or kills it cleanly.
4. **R16** — the failure mode that loses hackathons a domain expert is judging.
5. **R14** — academic calendars always win arguments with plans.

*(Once a forecast path is on the critical path, R18 — unproven marine-HAB skill — joins this list;
it is the decision layer's version of R1.)*

---

## 6. Risks we have accepted (and why)

| Accepted risk | Why |
|---|---|
| No wet-lab evidence at all | The v3 physics analysis closed that path (400–700 mL/min per channel); a lab result would not rescue plant-scale treatment, so spending budget there is waste |
| Software-only in a desalination track | The verified evidence is operational and economic, not mechanical; judges score technical *and* commercial viability — we compete on the second with evidence |
| Relying on an operator's own records for truth | There is no substitute; public data cannot produce a plant-level cost number |
| Small market | A fundable niche beats a fictional TAM |
