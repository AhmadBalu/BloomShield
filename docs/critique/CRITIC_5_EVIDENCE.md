# CRITIC 5 — Evidence & Epistemics Audit

**Date:** Oct 12, 2026 · **Auditor:** adversarial research-integrity review · **Scope:** the evidence base, not the idea.

**VERDICT: PARTIALLY EVIDENCE-BASED — 6.5/10 for evidentiary integrity.**

The citations are real, the load-bearing quote is verbatim, and the self-correction discipline is
genuinely unusual. But the project's operating claim (the controller lowers cost) has no measured
anchor, its headline decision rule is an artefact of two inputs the team chose, and every test that
could actually falsify it is deferred to data the team does not hold. It is not a narrative
masquerading as evidence; it is evidence wrapped around an unfalsified model.

## The kill shot

BloomShield's central architecture — "never add lysis" — is presented as resting on
"the industry's own words" (E30), but the product's *value* claim does not rest on that rule at
all: it rests on `p* ≈ 9%`, which is not a finding but `250,000 ÷ 25,000` using two numbers the
team invented (`FEASIBILITY.md` §4.3, "worked default (ESTIMATED)"). Under a plausible 2× error on
those inputs the threshold ranges from ~2.4% to ~29% and the headline conclusion ("a bloom
probability as low as roughly 10% already justifies pre-dosing") **reverses** — so the project's
one quantified claim is a property of its own assumptions, not of the world. Everything that could
test it (T1–T8, K2–K5) is gated on "one real plant's records" the team concedes it does not have,
and the gate's failure is pre-planned to *degrade rather than kill* (K1) — which removes the kill.

## Grade audit

I verified the sources. The **quotes are accurate and correctly page-cited**: I pulled the IOC/UNESCO-IDA
Guide No. 78 PDF and confirmed E30 verbatim at §9.11 p.307 ("The AOM is more important in terms of
negative impacts than the intact cells…") *and* repeated at §9.2 — it is stated twice, not once.
E29 (Missimer 2013), E31 (DAF 40–50%), E32 ("most commonly used"), E33 (0.5–1.5 mg Fe/L), E25 (35
buoys), and the Sept-2026 Israel event (CNN, Globes) all check out. The grades I would change:

- **E30–E36 (Guide No. 78 statements): A → B.** The ledger's own scale defines A as
  "peer-reviewed/primary." A consensus manual is *institutional synthesis*, which is its B. Calling
  the guide "first-party evidence" (`RESPONSE_OPTIONS.md` §1) is a category error. This is the single
  biggest inflation — it makes the no-lysis rule look primary when it is consensus.
- **E34 (Neumann/DuPont, IDRA 2024): B/A → B (arguably C).** Vendor-authored conference paper with a
  commercial interest in UF; the ledger itself says "vendor-authored." Not A.
- **E9 (Ghallilah) A/B → B; E11 (Evides) A/B → B.** Both are operator/press reports, not primary.
- **E37 (Neumann Fig. 3 chl-a bands) B → C.** Vendor figure, unverified independently.
- **Frontend `PROVEN` list:** "DAF is the standard separation…; Ghallilah…" graded **A** conflates a
  peer-reviewed comparison (A) with industry press (B). Should be B.
- Correctly graded: E1, E2, E28, E29 (A); E13 honestly split; E19–E21 and E38 honestly D/X.

## Forbidden-claim violations found

The list is largely honoured — no TEP sensor, no forecast-accuracy %, the retracted 0.4–0.8 mg Fe/L
and 45–60% TPR stay retracted, and membrane replacement is correctly *reversed*. Concrete breaches:

1. **`frontend/src/data/forecast.ts:119` — `cHitSar: 531894`.** The ledger (E38) contains only
   250,000 and 25,000; 531,894 appears nowhere in the ledger. This violates the team's own rule #10
   ("Never state a number in a deck that does not appear in this ledger"). Worse, it **contradicts
   `FCI_MODEL.md` §6b**, which defines `C_hit` as "the full event under the baseline response: PL + CC
   + CIP + EN + MEM" = **897,181** (§6). The demo asserts a `C_hit` 41% below its own spec, on screen
   (`decision-panel.tsx:90`), with no derivation. That is a modelled figure presented as a base number.
2. **`response-panel.tsx:197–200`** — response cards print `{r.tepToMembrane}% to membrane` (88 / 12 /
   34 / 28 / 14 / 0) and `uptime` (96/92/91/88/70/30%) as hard numbers. Rule #6 requires modelled
   figures be "labelled SIMULATED / ESTIMATED, or… not shown." The card face carries no label; the
   "modelled… projection" wording sits in the detail `basis` text and a panel-level badge. Borderline,
   but the number a judge reads first is unlabelled. `RESPONSE_OPTIONS.md` §5 already flagged these
   as "invented."
3. **`BUSINESS_MODEL.md:80`** — "single-digit-$M ARR" ceiling is derived from the team's own pricing
   (D), stated without an inline grade, against rule #8. Minor.

## Sensitivity test

`p* = 1/(1+R)`, `R = (C_hit−C_mit)/C_fa`. Base: 250k / 25k → **R=10, p*=9.1%**.

- Net downside halved (125k) **and** false-alarm doubled (50k): R=2.5 → **p*=28.6%** — you should
  **WAIT** at p=0.10. The headline claim is now false.
- Reverse (500k / 12.5k): R=40 → **p*=2.4%** — act almost always.
- One-sided 2× on either term alone: p* moves 9.1% → **16.7%** or **4.8%**.

The direction of break: if the true asymmetry is smaller than assumed (a cheaper hit, or a costlier
false alarm), the "act early on a modest probability" conclusion **flips**. The claim survives only
while R ≳ 9. Note also the internal inconsistency: the FCI example's own "modelled avoidable" is
615,288 (§6), which would give **p*=3.9%** — so the repo contains two different thresholds, and the
headline uses the discretionary floor. The demo's displayed verdict (ACT) survives the 2× error only
because the headline probability, **p=62%, is itself a simulated number the team chose** — set above
the entire plausible threshold range. Change p to 10% and the demo's own decision flips under the same
cost error.

## The strongest case for abandonment

Abandon it. Strip the rhetoric and the deliverable is a spreadsheet of self-chosen coefficients,
a decision threshold that is arithmetic on those coefficients, and a control rule quoted from a
consensus manual — none of it validated against a single real plant, and all of it structurally
insulated from disproof. The one hard dependency is "one real plant's records," which a four-student
team with no pilot, no LOI and no data has not obtained across four revisions; the plan for failing
to get it is to *re-pitch the same product with the numbers relabelled* (K1 fallback). Prediction is
already a commodity (E25–E27, verified); the treatment hardware is the plant's (E29–E35); the
"savings" are modelled; the novelty is self-graded X and the team's own docs admit "possible
explanations include 'not worth it'." A project whose central metric is unmeasurable without an
asset it cannot acquire, whose tests are all deferred, and whose failure mode is pre-forgiven is not
an evidence-based product — it is a well-documented hypothesis with a dashboard. The honest output is
a two-page methods note and a data request, not a product.

**What would have to be true for the opposite:** one real plant's bloom + CIP + chemical + production
records, from which `C_hit`, `C_mit` and `C_fa` are *measured* and `R` lands within a stated CI;
FCI beating the naive baseline on a held-out event (K3); and the calibrated `p*` still low enough
(R ≳ 9) that "act early" holds. All three are obtainable; none is in hand.

## What would change my mind

1. **One plant's false-alarm and hit records** producing a measured `R` with a CI (T7/T8). If the
   calibrated `R` ≈ 10, the headline survives; if `R` < 3, it dies.
2. **K3 result**: FCI within ±40% of observed cost on a held-out bloom, beating the naive baseline.
3. **K5 evidence**: the no-lysis sequence shown not to leave a higher TEP load than the oxidant route
   — a genuine falsifier of the design rule.
4. A **primary-literature corroboration** for E30 (chlorination→AOM release) beyond the guide, so the
   rule stops resting on one institutional source.
5. A **published null** from any of the above, honoured rather than absorbed by the K1 fallback.

## Confidence in my criticism

**Sourced (high confidence):** the verbatim accuracy of E30; the twice-stated rule; the grade-vs-scale
mismatch for the guide; the `531,894` contradiction; the sensitivity arithmetic; that no world-facing
test is runnable pre-data. I read the primary guide PDF and the demo data files directly.
**Judgement (medium):** that the guide grade-inflation is *material* rather than cosmetic — reasonable
auditors could call a UNESCO/IDA consensus manual "A-grade institutional." **Unverified by me:**
Neumann/IDRA 2024 (could not retrieve the paper) and E37's chl-a bands; both are vendor-sourced and
should be treated as C until seen. I found no fabricated citation and no misquote — the integrity
failures here are inflation and unanchored modelling, not invention.
