# BloomShield — INDEPENDENT PITCH AUDIT (MiyahThon final, Dec 2026)

**Auditor:** independent (no stake in the outcome) · **Date:** Oct 12, 2026
**Brief:** find everything in the pitch materials that would lose the room at MiyahThon, and score
the pitch as a judge would. Exact quotes only; a missed violation costs more than a false alarm.

---

## 0. FILES REVIEWED (and what was not there)

| File | Read | Version / date |
|---|---|---|
| `docs/pitch/WINNING_PITCH.md` | ✅ full | v4.2, Oct 12 (self-declared **authoritative**) |
| `docs/pitch/EXECUTIVE_SUMMARY.md` | ✅ full | v4, Oct 10 |
| `docs/pitch/PITCH_DECK.md` | ✅ full | v4.1, Oct 10 |
| `docs/pitch/AI_DECK_PROMPT.md` | ✅ full | Oct 11 |
| `docs/pitch/PROMPT_INVESTOR.md` | ✅ full | Oct 12 |
| `docs/pitch/PROMPT_JUDGES.md` | ✅ full | Oct 12 |
| `docs/pitch/build_deck.py` | ✅ full | Oct 11 — **renders `BloomShield_Pitch.pptx`, the deck a judge actually sees** |
| `docs/problem/PROBLEM_STATEMENT.md` | ✅ full | v4.2, Oct 12 |
| `docs/research/EVIDENCE_LEDGER.md` | ✅ full | v4.2, Oct 12 (audit baseline) |
| `docs/competition/MIYAHTHON_PLAN.md` | ✅ full | v4, Oct 10 |
| `docs/pitch/JUDGE_QA.md` | ❌ **not present** | sibling agent had not written it |
| `docs/pitch/BUSINESS_CASE.md` | ❌ **not present** | sibling agent had not written it |
| `docs/pitch/SAUDI_FIT.md` | ❌ **not present** | sibling agent had not written it |

**The single structural finding that frames everything below.** `WINNING_PITCH.md` declares itself
the one authoritative pitch — *"every deck, prompt, demo caption and Q&A note in this repo defers to
THIS file. If a document contradicts this file, this file wins and the other document is corrected"*
(lines 5–6) — **but the other six artefacts were never corrected.** They still carry the exact
defects v4.2 says were fixed (the broad fouling claim, the missing R ≥ 9 condition, suspend-chlorination
without the toxin caveat). WINNING_PITCH is the best pitch document in the repo; the repo is not a
single pitch, it is that document plus six contradicting ones. A judge who opens any file other than
WINNING_PITCH catches an inconsistency. That is the leak.

---

## 1. VERDICT

> ### **CLOSE BUT LEAKING — 6.5 / 10** with a MiyahThon panel.
> **Justification:** the *authoritative* artefact (WINNING_PITCH v4.2) is disciplined, self-correcting
> and would survive a hostile engineer — but the other six pitch files still print the retracted broad
> claim, the un-conditioned threshold and the un-caveated chlorination advice, and the actual `.pptx`
> is rendered from the stale `build_deck.py`, so the deck a judge sees is not the deck WINNING_PITCH
> describes. Fix the doc-set and it is a 7.5; fix the doc-set *and* land one plant's data and it is
> WIN-READY. Nothing is broken that a judge would reward; several things are broken that a judge
> would catch.

---

## 2. HARD-RULE VIOLATIONS

Each item: rule → file → **quoted offending line**.

### Rule 8 — the decision threshold must never appear without the R ≥ 9 condition
*("it must never appear as a precise percentage without the condition that the headline holds only
while R ≥ ~9"; ledger C13: "the sensitivity must be shown wherever the threshold is shown — not just
the point estimate".)*

**This is a systematic violation: every pitch artefact except WINNING_PITCH prints p\* bare.**

| File | Quoted line |
|---|---|
| `EXECUTIVE_SUMMARY.md` | L55: "R = 10 and **p\* ≈ 9%** (*SIMULATED*). Because the payoff is **asymmetric, a bloom probability as low as ~10% already justifies pre-dosing**" — no R ≥ 9 condition, no sensitivity |
| `PITCH_DECK.md` | L28 (slide 9): "Worked default: 250,000 / 25,000 SAR ⇒ **R = 10, p\* ≈ 9%**" — no condition |
| `PITCH_DECK.md` | L61 (demo script): "the layer computes the threshold (**p\* ≈ 9%** at `R = 10`)" — no condition |
| `AI_DECK_PROMPT.md` | L88 (slide 9): "**R = 10** and the threshold is **p\* ≈ 9%**" — no condition |
| `PROMPT_INVESTOR.md` | L49: "the ratio **R = 10** and the act-threshold is **p\* ≈ 9%**. Even a 1-in-11 forecast justifies acting." — no condition |
| `PROMPT_JUDGES.md` | L120 (slide 9): "**R = 10 → p\* ≈ 9%** … a forecast with only a ~1-in-11 chance already justifies acting" — no condition |
| `MIYAHTHON_PLAN.md` | L58: "the layer computes the threshold (**p\* ≈ 9%** at `R = 10`)" — no condition |
| `PROBLEM_STATEMENT.md` | L266: "give R = 10 and **p\* ≈ 9%**. *SIMULATED*" — no condition (L285 does add "illustrative, not a setpoint", which is close but not the numeric condition) |

**Clean:** `WINNING_PITCH.md` L155/254/258 prints the condition every time — *"**This holds ONLY while
R ≥ ~9.** At R = 2.5, p\* = 28.6% and the same rule says **WAIT** on a 10% signal."* This is the
correct handling and it is the only file that does it.

### Forbidden claim #11 / guardrail G-n — advising to suspend oxidant without the toxin-barrier requirement
*(ledger §2 #11: "Any advice to suspend oxidant during a bloom must be accompanied by the
toxin-barrier requirement.")*

The five-response menu lists **containment = suspend chlorination** in every file, and in every file
except WINNING_PITCH the toxin caveat is absent from the whole document.

| File | Quoted line |
|---|---|
| `EXECUTIVE_SUMMARY.md` | L73: "**Containment** — throttle/stop, suspend chlorination, non-oxidizing biocide (DBNPA), CIP afterwards." — no toxin caveat anywhere in the file |
| `PITCH_DECK.md` | L29 (slide 10): "contain (throttle + suspend chlorination + DBNPA + CIP)" — no toxin caveat in the file |
| `AI_DECK_PROMPT.md` | L96 (slide 10): "⑤ contain (throttle/pause + suspend chlorination + DBNPA + CIP)" — no toxin caveat in the file |
| `PROMPT_JUDGES.md` | L130 (slide 10): "⑤ contain (throttle/pause, suspend chlorination, non-oxidizing biocide, CIP after)" — no toxin caveat in the file |
| `PROBLEM_STATEMENT.md` | L177 (option 5): "reduce capacity or **shut down the RO**; **suspend chlorination**; add a non-oxidizing biocide (**DBNPA**); **CIP afterwards**" — no toxin caveat |

**Mitigation, stated fairly:** the menu is presented as *the industry's own* consented actions (E35),
not as our invention, so the caveat could be argued to sit at the deck level. But four of these five
files contain **no** toxin material at all, so a reader of any one of them sees un-caveated
chlorination advice. `WINNING_PITCH.md` carries the caveat on slide 5 (*"We never claim no-lysis
removes the plant's toxin barrier"*), which is defensible — **but even WINNING_PITCH's slide-9
containment card (L172) does not repeat it**, so the caveat is two slides away from the advice.
**Fix:** put the one-line toxin-barrier tag on the containment card in every file, and surface G-n in
the demo when containment is selected.

### Correction C14 — the narrowed claim (see §4, the most important check)
Violations of the broad "we reduce fouling" claim are listed in full under **§4** rather than
duplicated here. Summary: **`EXECUTIVE_SUMMARY.md`, `PROBLEM_STATEMENT.md` §3.3, and `build_deck.py`
slide 9 still make the broad claim.**

### Rules with NO violations (what I checked, plainly)

- **Rule 1 (never claim we forecast / prediction is the gap):** **no violations.** Every file concedes
  it — e.g. `EXECUTIVE_SUMMARY.md` L44 "It does **not** forecast"; `PITCH_DECK.md` L25/103 "we do not
  forecast"; `build_deck.py` L208 "So we do not pitch prediction."
- **Rule 2 (never propose a physical device):** **no violations.** Acoustophoresis is named only to be
  rejected (`build_deck.py` L289; `PITCH_DECK.md` L53).
- **Rule 3 (zero TEP / removes all TEP / TEP sensor):** **no violations.** The only TEP figure is the
  sourced Adom "~30% of TEP removed" (`build_deck.py` L187; ledger E2). No "zero TEP", no sensor claim.
- **Rule 4 (membrane replacement because of a bloom):** **no violations.** Every file says the opposite
  (`build_deck.py` L148 "0 deterioration observed").
- **Rule 5 (no forecast-accuracy figure):** **one soft violation** — `PROMPT_JUDGES.md` L112 puts
  "**confidence 71%**" in the alert. WINNING_PITCH's own appendix (item 3) flags this as reading like a
  forecast-accuracy figure. Not a skill number, but it is un-labelled and a hostile judge can hear it
  as one. (See §3.)
- **Rule 7 (no market size without source / no implied endorsement):** **no hard violation.** The
  Vision-2030 material in `PROMPT_INVESTOR.md` L116–124 is framed as "alignment, never as endorsement"
  and the funding bodies (Monsha'at, KAUST Innovation, Wa'ed) are named as capital sources, not
  endorsers. **Soft flags in §3** for grade-C facts stated as fact.
- **Rule 11 (marketing adjectives):** **no violations.** Searched `revolutionary|game-chang|cutting-edge|
  seamless|disrupt` across all pitch files — zero matches.
- **Retracted claims (0.4–0.8 mg Fe/L; 45–60% TPR):** **not present in any file.** All use the verified
  0.5–1.5 mg Fe/L (E33).

---

## 3. NUMBERS AUDIT

Standard: every number is (a) traceable to a graded ledger entry, or (b) explicitly labelled
SIMULATED / ESTIMATED. Numbers that fail:

| # | Number | File | Why it fails |
|---|---|---|---|
| N1 | "confidence **71%**" | `PROMPT_JUDGES.md` L112 | Not in the ledger (rule 10) **and** reads as a forecast-accuracy figure (rule 5). WINNING_PITCH appendix flags it. |
| N2 | "ACV per plant (P1, mid-capacity) **≈ SAR 300k (~$80k)**" | `PROMPT_INVESTOR.md` L100 | Un-labelled model figure; not in ledger. The file's own hard rule 6 says "Label every modelled number SIMULATED or ESTIMATED." |
| N3 | "Gross margin **85–90%**, software-only." | `PROMPT_INVESTOR.md` L41, L101 | Same — un-labelled, not ledgered. |
| N4 | "CAC **SAR 150–400k** P0-led and high-touch" | `PROMPT_INVESTOR.md` L101 | Same. |
| N5 | "10–20 plants in the Gulf over 5 years ≈ **single-digit-$M ARR**" | `PROMPT_INVESTOR.md` L105; `WINNING_PITCH.md` L188 | A market-size projection, neither ledgered nor chipped. (WINNING_PITCH L39 promises "every number … appears in the ledger or carries a SIMULATED chip" — this one does neither.) |
| N6 | "total bloom event **897,181 SAR**" | `PROBLEM_STATEMENT.md` L268 | SIMULATED in the FCI model, but **not reconciled** with the 250,000 SAR headline. WINNING_PITCH appendix item 2 already flags the 250k / 615k / 897,181 incoherence — a judge with the numbers can ask. |
| N7 | **p\* ≈ 9%** (bare) | the eight files in §2 | The threshold is printed without the R ≥ 9 condition. All label it SIMULATED/ESTIMATED, so it is *not* presented as measured — the label part is compliant, the condition part is not. |
| N8 | Demo scenario values **P = 62%**, **~8 h** | every file (e.g. `PITCH_DECK.md` L60) | Not ledger entries. These are demo-scenario parameters, which is fine — **provided they are labelled as a scenario, not a measurement.** Currently unlabelled. |

**Compliant numbers (spot-checked, all ledgered):** $15M (E7), >60% (E6), 28% / 30% (E28), >650 t
(E5), 90%/30% Adom (E2), 35 buoys / 3,400 km (E25), 40–50% DAF (E31), 20–90%+ GMF (E32), >99% / 0.5–1.5
mg Fe/L UF (E33), 75–90% subsurface (E29).

**The threshold point, stated plainly:** the label discipline is good — every file marks p\* SIMULATED
or ESTIMATED, so the hard rule *"never present R = 10 / p\* = 9.1% as measured"* is **not** broken. What
is broken is the companion requirement: **the R ≥ 9 condition is absent from every file except
WINNING_PITCH.** A judge who reads `PITCH_DECK.md` or `PROMPT_JUDGES.md` alone sees "act at ~9%" with no
hint that at R = 2.5 the same rule says WAIT on a 10% signal.

---

## 4. THE NARROWED CLAIM CHECK (the single most important check)

The product is a **response-timing and production-loss decision layer** and must **not** claim to
control, reduce or optimise the fouling load (ledger C14). Every sentence that still makes the broader
claim:

| File | Quoted offending line |
|---|---|
| **`EXECUTIVE_SUMMARY.md`** | L35: "**Two things improve at once: cost *and* risk.**" — followed by L40–41: "So a selector that prefers non-lytic methods where they are adequate **lowers cost and lowers fouling risk at the same time** — which is the whole point of the project." **This is the exact C14 claim: it says the controller lowers fouling risk.** |
| **`PROBLEM_STATEMENT.md`** | L197: "**Why this reduces cost *and* risk.**" — and L206: "choosing a non-lytic method where it is adequate lowers cost *and* **lowers the fouling risk the whole project exists to avoid.**" This directly contradicts the same file's own §0 scope (L27–40: "The controller does **not** claim to control fouling … Any sentence claiming we control, reduce or optimise the fouling load is out of scope and must be rewritten"). **The file contradicts itself.** |
| **`build_deck.py`** | Slide 9 (L256–278): kicker "**Two things improve at once**", headline "**Cost AND risk**", right column "**RISK — don't pop the algae**" / "Lysis releases the organic matter that fouls your membrane". This is the deck that renders the `.pptx` a judge sees; it presents fouling-risk reduction as half the product's value. |
| **`build_deck.py`** | Slide 10 (L300): subsurface intake card — "biopolymers & polysaccharides that foul membranes **virtually eliminated**, opex −5–30% — filtered, not lysed." (Sourced to E29, but placed as a method the selector picks, which reads as a fouling-control outcome.) |

**Soft / borderline (mechanism statements that skirt the line but do not assert control):**
- `AI_DECK_PROMPT.md` L31: "the response menu avoids lysis ('don't pop the algae')." — design rule, not a
  reduction claim. Acceptable.
- `PROMPT_INVESTOR.md` L46–47: "the correct move is usually *not* to kill the bloom — and because
  **avoiding the damage** saves far more than a false alarm costs". "Avoiding the damage" is ambiguous
  (production loss vs fouling). Rewrite to "avoiding the production loss" for safety.

**Clean:** `WINNING_PITCH.md` explicitly fences this on L15–16, L49, L96, L141 and L277 — *"We do not
claim to control, reduce or optimise the fouling load."* `PITCH_DECK.md` and `PROMPT_JUDGES.md` are
also clean on C14 (they carry the mechanism and the design rule, not a control claim).

**Why this is the biggest risk:** the C14 narrowing is the correction the whole v4.2 round exists to
make, and it is honoured in the authoritative file but **undone in three others** — including the one
that produces the actual slide deck.

---

## 5. TONE AUDIT

- **Marketing adjectives:** none found. The forbidden list is honoured everywhere.
- **Reads as a student project, not a company:**
  - `EXECUTIVE_SUMMARY.md` L5: "**Team:** 4 CS students, Effat University, Jeddah." — honest, and
    WINNING_PITCH also states it (L50), so this is a deliberate disclosure, not a slip. Keep it, but
    pair it with the pre-registered protocol so it reads as "rigorous team," not "students."
  - `PITCH_DECK.md` L85: "*"Can four students build this?"*" — inviting the doubt. The answer is good,
    but the question pre-loads the room. Consider not seeding it.
- **Unsupported superlatives / over-claims:**
  - `build_deck.py` L328 / `AI_DECK_PROMPT.md` L109 / `EXECUTIVE_SUMMARY.md` L94: "a **single-digit-$M
    ARR business**" — stated as a business fact; it is our own estimate and should be chipped
    ESTIMATED (see N5).
  - `EXECUTIVE_SUMMARY.md` L96–100 "Why this team can do it" reads slightly like a résumé. The claims
    are true (a working frontend exists) but the tone drifts from the otherwise excellent
    concession-forward register.
- **Overall tone:** genuinely strong and rare — the self-correction on membranes (`WINNING_PITCH.md`
  L81/L207: "we changed the claim, not the event") and the "what we do not claim" fence (L267–293) are
  the best assets in the set. The tone problem is not hype; it is **inconsistency between files.**

---

## 6. THE CREDIBILITY INDEX

**Ten strongest credibility assets**
1. The concession slide — "prediction is already solved here" (35 buoys, SWCC/ACWA/TAQA). Disarms the
   number-one attack before it is thrown.
2. The membrane self-correction — "the membranes survived, the production didn't" + "$15M stockpile,
   never needed." Rare intellectual honesty; reads as competence.
3. Pre-registered kill criteria and the null-result promise (K1–K9, T1–T8, D1–D3).
4. The narrowed C14 claim, stated on the slide — survives the hostile process engineer.
5. The R ≥ 9 honesty condition on the money slide (WINNING_PITCH only) — turns the weakest number into
   a trust signal.
6. The public-health / toxin justification (E39) and its limit (E40) — closes the utility-risk
   reviewer's single blocker.
7. Shuqaiq 2021, ~28% of daily production lost — a **grade-A, Saudi, production-loss** event.
8. The working demo — 0 console errors, live slider flip at the threshold.
9. The Adom 90%-chlorophyll / 30%-TEP number — grade A, the single most persuasive evidence held.
10. The evidence-grading discipline (A/B/C/D/X chip on every figure) — the dimension all five hostile
    critics scored highest.

**Five biggest credibility liabilities**
1. **No plant data, no pilot, no LOI, no paying customer.** Everything is modelled; the whole thing
   turns on one dataset.
2. **The threshold is 250,000 ÷ 25,000 — two chosen numbers.** A judge can flip the headline (C13).
3. **The repo contradicts itself.** Six pitch files still carry the defects v4.2 says are fixed; a judge
   reading any file other than WINNING_PITCH catches it.
4. **Four students, no domain expert on the team, advisory-only with a human in the loop.**
5. **The honest niche is tiny** (single-digit-$M ARR; the investor critic scored it 2/10 and called the
   ceiling "the death sentence").

**The single change that would most improve the score:**
**Collapse the pitch set to one file.** Delete or rewrite the six stale artefacts
(`EXECUTIVE_SUMMARY.md`, `PITCH_DECK.md`, `AI_DECK_PROMPT.md`, `PROMPT_INVESTOR.md`,
`PROMPT_JUDGES.md`, `build_deck.py`) so that WINNING_PITCH.md is the only pitch that exists, and
re-render the `.pptx` from a build that matches it. This removes every hard-rule violation found in §2
and §4 in one move, and it eliminates the self-contradiction that is the most likely ambush. (The
higher-value change — one plant's records — is not a writing task and cannot be done in a week; see §8.)

---

## 7. HOW A HOSTILE DOMAIN JUDGE BREAKS THIS IN THE FIRST 90 SECONDS

1. **"Your whole product is 250,000 divided by 25,000 — two numbers you invented. Show me why I
   shouldn't just flip them."**
   → *Fix:* lead with the R ≥ 9 condition and the 2.4%–28.6% band on the slide, and call the threshold
   a calibration target, not a result. (WINNING_PITCH already does this; make every file do it.)
2. **"You don't control fouling — your own slide says so. So what do you actually sell?"**
   → *Fix:* "response timing and avoided production loss," with the append-only audit log named as the
   deliverable a regulator asks for after an event.
3. **"No plant has used this. No pilot, no LOI. This is a class project."**
   → *Fix:* say it first (WINNING_PITCH §6), then the falsifiable test and the free retrospective offer.
4. **"You'd tell me to switch off chlorination during a bloom at a toxin-forming species — you're
   trading a membrane risk for a public-health risk."**
   → *Fix:* the toxin-barrier slide + guardrail G-n, delivered *before* they ask, and a G-n tag on the
   containment card in the demo.
5. **"Anyone can build a dashboard. Where's the moat?"**
   → *Fix:* the calibrated cost pair (C_fa, C_hit measured on a real plant) + the audit trail; concede
   a dashboard is copyable.
6. **"Saudi already predicts blooms — you've added a slider."**
   → *Fix:* the concession slide, then the decision the forecast does not make.
7. **"Membranes are the real cost, not uptime."**
   → *Fix:* Sept 2026 — $15M stockpiled, unused; Shuqaiq was a production event.
8. **"That '71% confidence' on your demo — is that your forecast accuracy?"**
   → *Fix:* relabel it "provenance / surrogate-agreement confidence" with an on-screen caption that it
   is not a forecast-accuracy claim.

---

## 8. THE GAP LIST (not writing tasks — what must exist before December)

1. **One plant's records** (bloom + CIP + chemical + production logs) under NDA. The single blocker;
   nothing else raises the ceiling.
2. **Operator conversations, logged, in their own words** — the brief says ≥5, MIYAHTHON_PLAN §4 says
   "10th." Pick one number and hit it.
3. **Calibrate or clearly fall back** on C_fa / C_hit / C_mit, and put the sensitivity band in the
   demo, not just in a doc.
4. **Reconcile 250k / 615k / 897,181 SAR** into one stated conservative floor + modelled mean.
5. **Relabel the demo "confidence 71%"** → provenance confidence, with a caption.
6. **Confirm the MiyahThon date in writing with SWIC** (Dec 14–16 vs Dec 8–10) and resolve the
   AquaSentinel Dec 8–10 clash.
7. **Re-verify the grade-C facts** (E27 SWCC/ACWA/TAQA forecasting; E16 "world's largest producer")
   against a primary source before either goes on a slide.
8. **Add the toxin-barrier caveat to the containment card** and surface G-n in the demo.
9. **Re-render the `.pptx`** from a build that matches WINNING_PITCH (the current deck is stale).
10. **One dry run in front of a real desalination engineer** — a hostile review of the *deck*, not the
    design (the design has already been reviewed; the deck has not).
11. **Confirm the demo runs offline, twice in a row, on the venue laptop** (MIYAHTHON_PLAN §6).

---

*End of audit. Every violation above is quoted from the file at the stated line. Where a file is clean,
it is named clean and the check performed is stated. The one change that clears the most risk is §6:
make WINNING_PITCH.md the only pitch file that exists.*
