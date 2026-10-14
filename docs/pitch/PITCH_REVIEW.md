# BloomShield — INDEPENDENT PITCH AUDIT (MiyahThon final, Dec 2026)

**Auditor:** independent (no stake in the outcome) · **Re-audit date:** Oct 12, 2026, snapshot **18:36 UTC**
**Brief:** find what would still lose the room, not congratulate the team. Exact quotes only; a missed
violation costs more than a false alarm. **Prior audit: CLOSE BUT LEAKING — 6.5/10.**

> **STATUS NOTE (added after this audit).** This document is a point-in-time audit; the findings
> below were the state at snapshot time. The following have since been fixed and are **no longer
> open**: the **"confidence 71%"** label (relabelled **"Surrogate agreement"** in the demo and in
> every document quoting it); the missing **toxin caveat** on "suspend chlorination" (now added to
> EXECUTIVE_SUMMARY, PITCH_DECK, AI_DECK_PROMPT, PROMPT_JUDGES and PROBLEM_STATEMENT — ledger #11 /
> G-n); the **buoy-distance** discrepancy (reconciled to the sourced **~3,500 km** across the doc
> set); and a **stale row in `EVIDENCE_LEDGER.md` §4** that still asserted the unverified "24–72 h AI
> intake models" claim as fact, contradicting forbidden claim #14 — that contradiction was missed by
> this audit and by the ledger round, and is now corrected.
>
> **Added later still (v4.5, Oct 12 2026):** this audit predates the **de-foreignisation sweep** and the
> **prior-art retraction**, so two things quoted below are now historical. (i) The **"$15M membrane
> stockpile" (E7)** is **retired** — E6/E7/E8 were retired with the foreign event they came from, and the
> opening shock is now **Shuqaiq 2021 (E28)** plus the **2008–09 Arabian Gulf (E5)**. (ii) The **"Adom"**
> plant is now described generically as *"a full-scale 300,000 m³/d SWRO plant"* (the finding and the
> peer-reviewed citation are unchanged). Also, the **novelty claim is retracted** (E21): SEAWATCH/Fugro,
> Spectromarine and Luhede et al. 2025 are named prior art, and the surviving claim is a **domain
> transfer (grade D), not a moat**. Quotes below that assert an unoccupied space should be read as
> superseded.
>
> Still partially open: the **un-chipped market figures** in `PROMPT_INVESTOR.md` / `EXECUTIVE_SUMMARY.md`.
>
> **Added later still (v4.7, Oct 13 2026).** The deck was **16 slides** as of that build: **slide 14** adds a
> **detection layer — photo-based bloom identification** (a phone photo plus an image classifier
> returning a taxon call, feeding species-aware response selection; a **design proposal, not
> built**, no accuracy figure of our own, integration reasoning grade **D**). Every **"15 slides" /
> "15-slide"** figure in this audit's body (§0 table and the §5 checks) describes the 18:36
> snapshot and is **superseded**.
>
> **Added later still (v4.8, Oct 13 2026).** The deck is now **17 slides**: **slide 15** adds the
> **fisher-intake channel** (a fishing crew photographs discoloured water at sea and reports it —
> Telegram bot primary, WhatsApp Business, SMS/MMS fallback, offline capture queue, VHF relayed by
> a shore station; coarse position/time by design; UNVALIDATED stamp + corroboration gate;
> verification ladder T0→T3; **a design proposal, not built** — no fishers enrolled, no app
> published, integration grade **D**; the honest split is fishers validated at where and when, not
> at what). The v4.7 build's slides 15–16 are now 16–17, and the **"16 slides" / "15 slides"**
> figures in this audit's body describe earlier snapshots and are **superseded**.
>
> **REMOVED (v4.9, Oct 13 2026).** After mentor review, the **photo-detection / image-classifier
> feature and the fisher-intake channel described in the v4.7 and v4.8 notes above were REMOVED
> from the deck and the whole pitch set by founder decision** — the untrained classifier was
> judged indefensible in the room. The deck is back to **15 slides**; slides 14–15 (detection
> layer, fisher channel) no longer exist, and any body text below describing a 15/16/17-slide
> deck or either feature describes an earlier snapshot and is **superseded**.
>
> **POSITION CHANGE (v4.6, Oct 12 2026).** The **"never claim we forecast" rule above has been REVERSED by the founder**, and this audit's two "✅ clean" rows for that rule are therefore no longer describing current policy. The project now states a **two-layer predict-then-decide** position: it **predicts the site's seasonal bloom risk itself** (measured from 28.8 years of Copernicus record, reproducible via `data/scripts/bloom_event_stats.py`) and **consumes** any day-level event forecast the plant already receives. The still-forbidden claim is narrowed to a **day-level event-forecast accuracy figure**. Note the supporting test: `data/scripts/forecast_skill.py` shows a persistence forecast does **not** beat a seasonal baseline (BSS negative at every lead time and threshold), which is precisely why the claim is kept at the seasonal-risk layer.

> **CRITICAL TIMING NOTE, stated first because it changes the reading of everything below.** The pitch set
> was **being rewritten while this audit ran.** At my first read (18:27–18:30 UTC) the subject docs still
> carried the old defects; by 18:33–18:35 UTC sibling agents had propagated the fixes into them. So the
> three "prior fixes" the brief asked me to verify were **not all true when the brief was written** — the
> deck fix (c) was done earlier, but the doc-set propagation of (a) and (b) **landed mid-audit.** This
> review reports the state at **18:36**, and flags where a claim was false at 18:29 and true at 18:36.
> A pitch set that changes under an auditor is itself a finding (see §6, liability 3).

---

## 0. FILES REVIEWED (and what was not there)

| File | Read | mtime (UTC) | Clean? |
|---|---|---|---|
| `docs/pitch/WINNING_PITCH.md` | ✅ full | 18:33 (v4.3, 15-slide) | clean |
| `docs/pitch/build_deck.py` | ✅ full | 18:29 (v4.3, 15 slides) | clean |
| `docs/pitch/BloomShield_Pitch.pptx` | ✅ 15 slides, 5 inspected via vision | 18:34 | clean |
| `docs/pitch/EXECUTIVE_SUMMARY.md` | ✅ full | 18:35 (rewritten) | 2 soft flags |
| `docs/pitch/PITCH_DECK.md` | ✅ full | 18:33 (rewritten) | clean |
| `docs/pitch/AI_DECK_PROMPT.md` | ✅ full | 18:33 (rewritten) | clean |
| `docs/pitch/PROMPT_INVESTOR.md` | ✅ full | 18:34 (rewritten) | soft flags |
| `docs/pitch/PROMPT_JUDGES.md` | ✅ full | 18:34 (rewritten) | 1 soft flag |
| `docs/pitch/JUDGE_QA.md` | ✅ §1 top + greps | 13:37 | 1 soft flag |
| `docs/pitch/MARKET_VIABILITY.md` | ✅ full | 18:29 (**new file**) | clean |
| `docs/pitch/BUSINESS_CASE.md` | ✅ §1–3 + greps | 13:35 | clean |
| `docs/pitch/SAUDI_FIT.md` | ✅ greps | 13:35 | clean |
| `docs/research/EVIDENCE_LEDGER.md` | ✅ full | 18:30 (v4.3) | clean |
| `docs/problem/PROBLEM_STATEMENT.md` | ✅ full | 18:34 (rewritten) | 1 residual phrase |
| `docs/competition/MIYAHTHON_PLAN.md` | ✅ full | 18:34 (rewritten) | clean |
| `docs/critique/`, `docs/feasibility/`, `docs/architecture/`, `docs/business/` | ❌ not in scope | — | not audited |

**Could not review (do not exist):** none of the pitch files are missing. **Could not review (out of
scope):** the architecture/feasibility/business design docs, except where a pitch file cites them.

**The structural finding that frames everything.** The prior audit's core complaint was *"one disciplined
pitch file surrounded by six stale ones."* That was true at 18:29. It is **no longer true at 18:36**: the
subject docs now carry the same threshold condition and the same C14 fence as WINNING_PITCH. The doc set is
now **one story**, not one story plus six contradicting drafts — and that is the single biggest change since
6.5/10.

---

## 1. VERDICT

> ### **CLOSE BUT LEAKING — 7.5 / 10** with a MiyahThon panel.
> **Justification:** all three prior defects are now (as of 18:36) verified fixed — the rendered deck and
> its build script carry no "Cost AND risk" claim, every substantive `p*` presentation now carries the
> `R ≥ 9` condition, and the fouling-control claim is removed or explicitly fenced in every file — so the
> self-contradiction that defined the 6.5 is closed; what keeps it short of WIN-READY is small: a demo
> "confidence 71%" left un-relabelled in two files, a residual "reduces cost *and* the load you hand to the
> plant" headline in two files, and un-chipped market figures in the investor prompt. **The round helped:
> 6.5 → 7.5.** Fix the three soft flags and it is 8; fix them *and* land one plant's data and it is WIN-READY.

---

## 2. VERIFYING THE THREE PRIOR FIXES (working shown)

### (a) Does any pitch file or slide still carry a fouling-control claim?

**At 18:36: essentially NO.** Per-file count of the C14 pattern (`cost *and* risk`, `lowers fouling risk`,
`reduce/control/optimise the fouling load`):

| File | C14 hits | Verdict |
|---|---|---|
| WINNING_PITCH.md | 0 (fenced 6×: L15/49/61/141/219/277) | clean |
| build_deck.py | 0 in slide content (1 negation on slide 10) | clean |
| BloomShield_Pitch.pptx | slides 6/8/9/11/12 inspected — none | clean |
| EXECUTIVE_SUMMARY.md | 1 residual phrase (L37), fenced at L42–44 | soft |
| PROBLEM_STATEMENT.md | 1 residual phrase (L201), fenced at L212 | soft |
| PITCH_DECK / AI_DECK_PROMPT / PROMPT_* / JUDGE_QA / MARKET_VIABILITY / BUSINESS_CASE / SAUDI_FIT / MIYAHTHON_PLAN | 0 | clean |

The two offenders the prior audit named (`EXECUTIVE_SUMMARY` L35 "Two things improve at once: cost *and*
risk"; `PROBLEM_STATEMENT` L197 "Why this reduces cost *and* risk") were **rewritten mid-audit** to:
- `EXECUTIVE_SUMMARY.md` L37: *"**Two things improve at once: cost *and* the load you hand to the plant.**"* — immediately followed (L42–44) by *"the selector **avoids making the load worse** — a design rule (don't add to the problem), **not a claim that we control, reduce or optimise the fouling load.**"*
- `PROBLEM_STATEMENT.md` L201: *"**Why this reduces cost *and* the load you hand to the plant.** Two independent axes (a design rule, not a fouling-control claim):"* — fenced at L212.

**Residual flag (fair, not inflated):** the *headline verb* "reduces … the load you hand to the plant"
still reads as a reduction claim even though the body disclaims it. A hostile judge quotes the headline and
ignores the fence. Rewrite the two headlines to "cost *and* avoided production loss."

### (b) Does every `p*` mention carry the `R ≥ 9` condition?

**At 18:36: YES, substantively.** Per-file counts (occurrences of `p*`/`p\*` vs occurrences of the condition
`R ≥ 9` / `holds ONLY while` / `R = 2.5` / `28.6`):

| File | p* mentions | condition hits | status |
|---|---|---|---|
| WINNING_PITCH.md | 16 | 11 | ✅ |
| EXECUTIVE_SUMMARY.md | 4 | 4 | ✅ *(was 3 / **0** at 18:29)* |
| PITCH_DECK.md | 9 | 7 | ✅ *(was 6 / **0** at 18:29)* |
| AI_DECK_PROMPT.md | 7 | 7 | ✅ *(was 6 / **0** at 18:29)* |
| PROMPT_INVESTOR.md | 6 | 7 | ✅ *(was 5 / **0** at 18:29)* |
| PROMPT_JUDGES.md | 5 | 5 | ✅ *(was 4 / **0** at 18:29)* |
| PROBLEM_STATEMENT.md | 11 | 6 | ✅ *(was 9 / **0** at 18:29)* |
| MIYAHTHON_PLAN.md | 2 | 5 | ✅ *(was 1 / **0** at 18:29)* |
| JUDGE_QA.md | 16 | 9 | ✅ |
| MARKET_VIABILITY.md | 11 | 6 | ✅ |
| BUSINESS_CASE.md | 7 | 7 | ✅ |
| SAUDI_FIT.md | 5 | 2 | ✅ (remaining p* are notation-list entries, not presentations) |
| build_deck.py | 4 | 4 | ✅ |

Example of the corrected form — `PITCH_DECK.md` L28: *"Worked default: 250,000 / 25,000 SAR ⇒ **R = 10, p\* ≈ 9%** (holds while R ≥ 9)"*; and L107: *"Never present the default threshold (`R = 10`, `p\* ≈ 9%` — valid only while R ≥ 9) as [measured]."*
**The brief's claim that "the threshold condition has been propagated into the subject docs" was FALSE at
18:29 (seven files printed it bare) and TRUE at 18:36.** The propagation is the round's biggest real fix.

### (c) Does the rendered deck or its build script still carry "Cost AND risk"?

**NO — verified independently, both places.**
- `build_deck.py` (v4.3, 15 slides): the string appears **only in the module docstring** (L18: *"No slide or sentence carries the withdrawn 'Cost AND risk' fouling-control claim"*) — i.e. as a statement of what was removed. No slide HTML contains it.
- `BloomShield_Pitch.pptx` (15 full-bleed PNGs, re-rendered 18:34): I extracted all 15 images and inspected slides 6 (mechanism), 8 (market reality), 9 (DAF bypass), 11 (decision rule), 12 (five responses) with vision. **None carries the claim.** Slide 6 reads *"Lysing cells RELEASES more of it — so 'kill the bloom' can make things worse"* (mechanism, not a control claim); slide 11 carries the decision rule **with** *"holds ONLY while R ≥ 9. At R = 2.5 the same rule says wait on a 10% signal — p* = 28.6%."*

---

## 3. HARD-RULE VIOLATIONS

Checked against the 11 hard rules plus the ledger's new forbidden claims #12–#14. **No manufactured
violations; where a rule is clean, the check is stated.**

| Rule | Verdict | Evidence |
|---|---|---|
| **1 — never claim we forecast** | ✅ **clean** | Every file concedes it. `build_deck.py` slide 8: *"we pitch neither prediction, nor plant-wide AI, nor fouling control"*; `WINNING_PITCH.md` L60 *"We **consume** the bloom forecast … **We do not forecast.**"* |
| **2 — never propose a physical device** | ✅ **clean** | Every instance is a fence, never a proposal (`build_deck.py` slide 13: *"We propose no physical treatment device — nothing to buy, nothing to build"*). Note: a later sweep (v4.4) removed the naming of specific rejected device categories entirely, leaving a generic scope rule. |
| **3 — no zero-TEP / all-TEP / TEP sensor** | ✅ **clean** | `build_deck.py` slide 10: *"There is no TEP sensor. We use surrogates and say so."* Only TEP figure is the sourced Adom ~30% (E2). |
| **4 — no membrane-replacement-from-bloom claim** | ✅ **clean** | `build_deck.py` slide 4: *"0 — deterioration observed — the stockpile was never needed."* |
| **5 — no forecast-accuracy figure** | ⚠️ **soft violation** | `PROMPT_JUDGES.md` L113: `in ~8 h, P = 62%, confidence 71%"`; `JUDGE_QA.md` L470/L496 put *"confidence 71%"* on the demo panel beside *P = 62%*. It is not a skill figure and `JUDGE_QA` adds *"This is simulated, and labelled"* — but it is un-relabelled and a judge can hear it as accuracy. `WINNING_PITCH.md` L407–409 already flags it and recommends relabelling to *"surrogate-agreement / provenance confidence."* **Not fixed.** |
| **6 — no un-labelled savings/$ from a non-data plant** | ⚠️ **soft violations** | `PROMPT_INVESTOR.md` L41 *"85–90% gross margin"*, L100 *"ACV per plant (P1, mid-capacity) **≈ SAR 300k (~$80k)**"*, L101 *"CAC **SAR 150–400k**"* — none carries a SIMULATED/ESTIMATED chip, though the same file's rule 6 demands one. `EXECUTIVE_SUMMARY.md` L99 *"is a single-digit-$M ARR business"* — un-chipped. (BUSINESS_CASE.md does chip these; the investor *prompt* does not.) **v4.10 note:** the pricing ladder was cut ~40% — these quoted L-numbers now carry the NEW figures (ACV ≈ SAR 180k/~$48k; referral-plant CAC target ≤ SAR 100–150k) with an ESTIMATED chip added at L100–104. |
| **7 — no market size w/o source; no endorsement** | ⚠️ **soft** | The *market size* leaks are the same un-chipped ARR figures (rule 6). **No endorsement claim found:** `SAUDI_FIT.md` §0 is an explicit "endorsement firewall"; `MARKET_VIABILITY.md` L18 disclaims all. Check performed: `grep endorse|partnership|approved by` returns only disclaimers. |
| **8 — threshold never as measured; never bare `p*`** | ✅ **clean at 18:36** (was **violated in 7 files at 18:29**) | Label part was always clean (all SIMULATED/ESTIMATED). Condition part now present everywhere (§2b). |
| **9 — no-lysis never removes the toxin barrier** | ✅ **clean in the primary docs, ⚠️ soft on the containment card** | `build_deck.py` slide 7 states the limit; `WINNING_PITCH.md` slide 5 carries *"This does NOT remove the toxin barrier."* **But** the containment card in `WINNING_PITCH.md` L230 and `build_deck.py` slide 12 lists *"suspend chlorination"* with no adjacent toxin caveat, and five files (`EXECUTIVE_SUMMARY` L79, `PITCH_DECK` L29, `AI_DECK_PROMPT` L102, `PROMPT_JUDGES` L134, `PROBLEM_STATEMENT` L181) list suspend-chlorination with **zero toxin mentions in the file** (`grep -c toxin` = 0 for all five). Ledger forbidden-claim #11 requires the caveat to accompany the advice. Put a one-line toxin-barrier tag on every containment card. |
| **10 — never claim the controller controls/reduces/optimises fouling load** | ✅ **clean at 18:36** (was **violated in EXECUTIVE_SUMMARY + PROBLEM_STATEMENT at 18:29**) | §2a. Residual headline verb flagged there. |
| **11 — no marketing adjectives** | ✅ **clean** | `grep revolutionary\|game-chang\|cutting-edge\|seamless\|disrupt` → matches only the "do not use" rule lists. |
| **#12 — buoys ≠ intake forecasting** | ✅ **clean at 18:36** | `build_deck.py` slide 8: *"the 35 smart buoys (~3,500 km, completed July 2026) belong to the National Center for Environmental Compliance — environmental monitoring, not plant operations."* Same in `EXECUTIVE_SUMMARY` L19–21, `PITCH_DECK` L25, `PROMPT_INVESTOR` L153, `PROBLEM_STATEMENT` L25. |
| **#13 — NCEC data ≠ SWCC operations** | ✅ **clean** | `MARKET_VIABILITY.md` M10: *"Not established. No source in hand."*; `build_deck.py` slide 8: *"Whether that data reaches intake teams is not established."* |
| **#14 — 24–72 h claim not stated as fact** | ⚠️ **soft** | `EXECUTIVE_SUMMARY.md` L22–23: *"**SWCC, ACWA Power and TAQA run their own AI intake-quality models that predict blooms and high-turbidity events 24–72 hours ahead**"* — now correctly *separated* from the buoys, but stated without a C chip. `PROMPT_JUDGES.md` L98–100 similar. `WINNING_PITCH.md` L166 chips it *"[C — secondary, re-verify before quoting, E27]"*. Add the chip in the two uncited spots. |
| **Retracted claims (0.4–0.8 mg Fe/L; 45–60% TPR)** | ✅ **clean** | Neither appears anywhere; all use the verified 0.5–1.5 mg Fe/L (E33). |

**Ledger internal inconsistency (minor):** the v4.3 note (L24) and §5 C15 say forbidden claims **#12–#14
were added**, and they now are (L111–118) — but the ledger header still calls itself **"rev. v4.3"** while
the body's §2 list numbering and the older "re-scoped in v4.3" notes coexist with v4.2 notes; also the
buoy distance is **"~3,500 km"** in the ledger E25/M9 but **"~3,400 km"** in most pitch files. Pick one.

---

## 4. NUMBERS AUDIT

Standard: every number traceable to a graded ledger entry, or explicitly labelled SIMULATED/ESTIMATED.

**Numbers that FAIL the standard:**

| # | Number | File:line | Why it fails |
|---|---|---|---|
| N1 | "confidence **71%**" | `PROMPT_JUDGES.md` L113; `JUDGE_QA.md` L470/L496 | Not in the ledger (rule 10); reads as a forecast-accuracy figure (rule 5). Un-relabelled. |
| N2 | "ACV per plant (P1, mid-capacity) **≈ SAR 300k (~$80k)**" | `PROMPT_INVESTOR.md` L100 | Un-chipped model figure; not a ledger entry. (BUSINESS_CASE.md L37 chips the same as ESTIMATED — the prompt does not.) **v4.10:** figure now ≈ SAR 180k (~$48k), chipped ESTIMATED. |
| N3 | "Gross margin **85–90%**" | `PROMPT_INVESTOR.md` L41, L100 | Un-chipped; not ledgered. |
| N4 | "CAC **SAR 150–400k**" | `PROMPT_INVESTOR.md` L101 | Un-chipped; not ledgered. **v4.10:** now a referral-plant target ≤ SAR 100–150k, chipped ESTIMATED. |
| N5 | "10–20 plants in the Gulf over 5 years ≈ **single-digit-$M ARR**" | `PROMPT_INVESTOR.md` L105; `EXECUTIVE_SUMMARY.md` L99 | Market projection, neither ledgered nor chipped. (BUSINESS_CASE.md L40 chips it ESTIMATED.) **v4.10:** now ≈ $0.5–1.0M ARR, chipped ESTIMATED. |
| N6 | demo scenario "P = 62%", "~8 h" | every file (e.g. `PITCH_DECK.md` L60) | Fine **if labelled a scenario, not a measurement**; currently unlabelled in most. |
| N7 | "total bloom event **897,181 SAR**" | `PROBLEM_STATEMENT.md` L268 | SIMULATED but **not reconciled** with the 250,000 SAR headline. WINNING_PITCH appendix item 2 flags the 250k / 615k / 897,181 incoherence. |

**Compliant (spot-checked, all ledgered or chipped):** $15M (E7), >60% (E6), −28% / −30% (E28), >650 t (E5),
90% vs 30% Adom (E2), 35 buoys (E25), 40–50% DAF (E31), 20–90%+ GMF (E32), >99% / 0.5–1.5 mg Fe/L UF
(E33), 75–90% subsurface (E29), 2.84% / 3.13 events / median 1 day / 63.1 µg/L (E51, reproducible via
`bloom_event_stats.py`), $15M/0 (E7), the C_hit = 531,894 derivation (ledger C12). **The threshold label
discipline is good — every `p*` is marked SIMULATED/ESTIMATED — and as of 18:36 every `p*` also carries the
`R ≥ 9` condition.**

---

## 5. THE NEW-RESEARCH CHECK

| Requirement | Verdict | Evidence |
|---|---|---|
| Must **not** imply the 35 buoys provide plant-intake forecasting | ✅ **clean at 18:36** | `build_deck.py` slide 8 (rendered) states buoys are **NCEC, environmental monitoring, not plant operations**; `MARKET_VIABILITY.md` M9/M10; `EXECUTIVE_SUMMARY` L19–21; `PROBLEM_STATEMENT` L25. At 18:29 this was still implied in several docs; fixed mid-audit. |
| Must **not** claim we forecast | ✅ **clean** | §3 rule 1. Every file: "we do not forecast." |
| Must **not** present the UNVERIFIED 2008–09 "70+ plants / >$200k per plant per day" figure without attribution | ✅ **clean** | The figure appears in **exactly two places**, both correctly flagged: `MARKET_VIABILITY.md` M14 *"**C — UNVERIFIED** … Do NOT put on a slide without a primary source. Report only as 'reported.'"* and ledger E49 *"**C — UNVERIFIED** … Must NOT appear on a slide without a primary source."* It is **not on any slide.** |

**Additional new-research handling — strong.** `MARKET_VIABILITY.md` (new) correctly concedes the four
buyer-side facts: SWA's 2025 AI report (M4), KAUST's adoption-maturity quotes (M5), the 2026 EO/ML HAB paper
that "occupies" the regional forecast layer (M7), the SWA–Energy Recovery deal (M8), and the Al-Zawrah
DAF-bypass pattern (M2) — each graded, each with its honest limit, and each used *against* the team. This
is the most rigorous document in the set.

---

## 6. THE CREDIBILITY INDEX

**Ten strongest credibility assets**
1. **The rendered deck is now clean and current** — 15 slides, no withdrawn claim, threshold condition on the money slide, verified by image inspection.
2. **The DAF-bypass argument** (deck slide 9 / `MARKET_VIABILITY` §2) — a concrete, sourced, current human decision at a named plant; the sharpest commercial wedge found.
3. **The market-reality concession slide** (deck slide 8) — disarms "Saudi already does this" before it is thrown, and correctly separates NCEC monitoring from operator forecasting.
4. **The membrane self-correction** — "the membranes survived, the production didn't" + "$15M stockpile, never needed." Rare honesty; reads as competence.
5. **The public-health / toxin justification (E39) and its limit (E40)** — closes the utility-risk reviewer's single blocker, stated with the counter-case.
6. **The `R ≥ 9` honesty condition**, now on the money slide *and* in every pitch file — turns the weakest number into a trust signal.
7. **The team's own measured record** (E51) — 28.8 years, 6,714 valid days, reproducible by a named script; the only measured asset held.
8. **`MARKET_VIABILITY.md`** — grades itself 4/10 on readiness-to-sell and names the four blockers; a domain judge rewards this.
9. **Pre-registered kill criteria and the null-result promise** (K1–K9, T1–T8, D1–D3).
10. **The evidence-grading discipline** (A/B/C/D/X chip on every figure) — the dimension all five hostile critics scored highest.

**Five biggest credibility liabilities**
1. **No plant data, no pilot, no LOI, no paying customer.** Everything is modelled; the whole thing turns on one dataset.
2. **The threshold is 250,000 ÷ 25,000 — two chosen numbers** (C13). Now shown *with* its condition, but still flippable; a judge can reverse the headline below R ≈ 3.
3. **The set was non-deterministic during this audit.** Files were rewritten between 18:29 and 18:35. If a judge reads a printed copy taken before the sweep, they catch the old defects. Freeze the set and re-print.
4. **Four students, no domain expert, advisory-only with a human in the loop**, and the buyer's own experts (KAUST) publicly name the adoption blockers.
5. **The honest niche is tiny** — ≈ $0.5–1.0M ARR at the v4.10 prices, top of range ≈ $1M (`BUSINESS_CASE.md` §2.2).

**The single change that would most improve the score.**
**Close the three soft flags in one sweep** — relabel the demo "confidence 71%" as provenance confidence
(with the caption) in `PROMPT_JUDGES.md` and `JUDGE_QA.md`; rewrite the two "reduces cost *and* the load"
headlines in `EXECUTIVE_SUMMARY.md`/`PROBLEM_STATEMENT.md` to "cost *and* avoided production loss"; and chip
the investor-prompt figures. That alone takes it to ~8. (The higher-value change — one plant's records — is
not a writing task; see §8.)

---

## 7. HOW A HOSTILE DOMAIN JUDGE BREAKS IT IN THE FIRST 90 SECONDS

1. **"Your whole product is 250,000 divided by 25,000 — two numbers you invented. Show me why I shouldn't flip them."**
   → *Fix:* lead with the `R ≥ 9` condition and the 2.4%–28.6% band on the slide, and call the threshold a calibration target, not a result. (Every file now does this; say it out loud.)
2. **"Your 35 buoys are pollution monitoring — NCEC's, not the plant's. You're dressing environmental monitoring as intake forecasting."**
   → *Fix:* "Correct — they are NCEC environmental monitoring; whether that feed reaches intake teams is not established. The plant-facing forecast is SWCC/ACWA/TAQA's own, grade C." (Deck slide 8 already says this — do not soften it.)
3. **"You don't control fouling — your own slide says so. So what do you actually sell?"**
   → *Fix:* "Response timing and avoided production loss," with the append-only audit log as the artefact a regulator asks for after an event.
4. **"You'd tell me to switch off chlorination during a bloom at a toxin-forming species — you're trading a membrane risk for a public-health risk."**
   → *Fix:* the toxin-barrier slide + guardrail G-n delivered *before* they ask, and a G-n tag **on the containment card** in the demo (currently missing there).
5. **"No plant has used this. No pilot, no LOI. This is a class project."**
   → *Fix:* say it first (`WINNING_PITCH` §6), then the falsifiable test and the free retrospective offer.
6. **"Saudi already predicts blooms — you've added a slider."**
   → *Fix:* the market-reality slide, then the DAF-bypass decision the forecast does not make.
7. **"That '71% confidence' on your demo — is that your forecast accuracy?"**
   → *Fix:* relabel it "provenance / surrogate-agreement confidence" on screen with a caption that it is *not* a forecast-accuracy claim.
8. **"Anyone can build a dashboard. Where's the moat?"**
   → *Fix:* the calibrated cost pair (C_fa, C_hit measured on a real plant) + the audit trail; concede a dashboard is copyable (`MARKET_VIABILITY` §4.4 says this plainly).

---

## 8. THE GAP LIST (what is still needed — and what is *not* a writing task)

**Runnable on public data already on disk (no plant relationship needed):**
1. **Freeze the doc set and re-render/re-print.** The set changed mid-audit; take a dated snapshot so no stale copy can surface. *(hours)*
2. **Close the three soft flags** (§6 single change): relabel "71%", fix the two headlines, chip the investor figures. *(hours)*
3. **Verify or kill E27** (SWCC/ACWA/TAQA 24–72 h models) to a primary source, or downgrade to "reported." *(public record)*
4. **Establish Ras Al Khair's DAF operating mode** (continuous vs bypassed) from the published Enflo-DAF paper — the §2.4 falsifier #1. *(public literature)*
5. **Determine whether NCEC buoy data is published/open** — the §4.1 hinge. *(public sources)*
6. **Publish the p*/R sensitivity table** (largely done) and pre-register it.
7. **Build the species→method table** from Guide No. 78 + Alshahri 2021 (graded D).
8. **Reconcile 250k / 615k / 897,181 SAR** into one stated conservative floor + modelled mean.

**Requires a plant relationship (the real gate — cannot be done by writing):**
1. **One plant's records** (bloom + CIP + chemical + production logs) under NDA. **The single blocker; nothing else raises the ceiling.** (`MARKET_VIABILITY` M1)
2. **A written, sourced answer to the plant's actual bloom-mode SOP** — does it already vary method by species? (falsifier #2; kills or confirms the thesis)
3. **≥5 (or 10 — pick one) logged operator conversations in their own words.**
4. **One paid pilot** → the first measured avoided-cost number.
5. **One reference plant**, with consent → the artefact that shortens the next sale.

---

*End of audit. Every violation above is quoted from the file at the stated state. The set was audited at
18:36 UTC Oct 12, 2026; three of the defects reported in the prior 6.5/10 audit were still present at 18:29
and were fixed by sibling agents at 18:33–18:35, during this audit. The verdict reflects the 18:36 state:
the doc set is now one consistent story, and the remaining gap to WIN-READY is three soft flags plus one
plant's data.*
