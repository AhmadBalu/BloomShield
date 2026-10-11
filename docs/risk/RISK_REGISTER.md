# BloomShield v4 — Risk Register
## Rescored for the software-only model, with triggers and owners

**Date:** Oct 10, 2026 · **Scale:** L = likelihood (1 rare … 5 near-certain) · I = impact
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

## 4. Top 5 to watch (weekly review)

1. **R1** — nothing else matters until a contact is in motion.
2. **R4** — the cheapest falsification test available; run conversations before building more.
3. **R2** — the result that either justifies the product or kills it cleanly.
4. **R16** — the failure mode that loses hackathons a domain expert is judging.
5. **R14** — academic calendars always win arguments with plans.

---

## 5. Risks we have accepted (and why)

| Accepted risk | Why |
|---|---|
| No wet-lab evidence at all | The v3 physics analysis closed that path (400–700 mL/min per channel); a lab result would not rescue plant-scale treatment, so spending budget there is waste |
| Software-only in a desalination track | The verified evidence is operational and economic, not mechanical; judges score technical *and* commercial viability — we compete on the second with evidence |
| Relying on an operator's own records for truth | There is no substitute; public data cannot produce a plant-level cost number |
| Small market | A fundable niche beats a fictional TAM |
