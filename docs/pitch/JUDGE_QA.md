# BloomShield v4.2 — Judge Q&A Armour & Demo Run-Sheet
## For the MiyahThon final, Jeddah, Dec 2026 (Pillar 2 — desalination / sustainable production)

**Status:** v4.2 · **Author:** Ahmd + Hermes · **Date:** Oct 12, 2026
**Purpose:** survive a hostile domain judge who has read IOC/UNESCO–IDA Guide No. 78 and knows the
difference between a consensus manual and peer-reviewed primary data.

**How to use this document.** §1 is the answer bank for the twenty questions that can actually
hurt us. §2 is the five we cannot answer — own them out loud; bluffing loses more points than
conceding. §3 maps our evidence to the two scored axes and names the weakest link on each. §4 is
the projector-failure backup. §5 is the click-by-click live demo. §6 is the rehearsal order.

**The three rules that govern every answer in this document.**
1. **Concede what is true, then narrow to what we can defend.** The hostile critics were right on
   most counts. Our defence is never "no" — it is "yes, and here is the smaller claim that survives."
2. **Never answer with a number we cannot grade.** Every figure below carries its ledger grade or
   the word SIMULATED / ESTIMATED / MODELLED.
1. **Say the condition, not just the headline.** We never print `p*` without `R ≳ 9`. We never
   present `p* ≈ 9%` as calibrated. We never claim we control fouling load, that we forecast
   day-level events, or that no-lysis removes the toxin barrier. (We *do* quote our measured
   **onset** model — 73.9% precision / AUC 0.899, 10 of 10 majors (peak ≥35 µg/L) on a 572-day California holdout —
   always with its site and holdout attached.)

**Scope of the claim (memorise this sentence).** *BloomShield is a response-timing and
production-loss decision layer: it consumes the bloom forecast the plant already receives, decides
act-now vs wait, and selects which of five industry-standard responses to run. It does not
forecast, does not sell hardware, and does not claim to control fouling load.* (PROBLEM_STATEMENT
§0; EVIDENCE_LEDGER §5 C14.)

---

## §1. THE TOP 20 HOSTILE QUESTIONS

Format per question: **Q** (as a judge phrases it) · **A** (three sentences) · **Backing** (evidence
+ grade) · **Mistake to avoid**. Sources are the five independent critic files in
`../critique/` — these are their kill shots and top-ranked objections, not easier inventions.

---

### Q1. "Your controller optimises TEP fouling load — a quantity you admit you cannot measure online, cannot control with coagulation that is already baseline, and cannot verify without a pilot. What, exactly, are you controlling?"
*Source: Critic 1, the kill shot.*

**A.** You are right, and we stopped making that claim. The artefact does not control fouling; it
**times** a response and **selects** one, to reduce **avoided production loss** — a response-timing
and production-loss decision layer. The verified cost driver is response latency, not membrane
destruction: Shuqaiq (Red Sea, Aug 2021) lost ~28% of daily production with RO suspended, and the
recorded cause was pretreatment clogging — a production event, not a membrane event.

**Backing.** PROBLEM_STATEMENT §0 (capability scope narrowed, tracked as C14); E5 (2008–09 Gulf:
weeks–months of shutdowns, attributed to TEP/pretreatment clogging — A/B); E20 (latency is the
dominant verified cost — D, strongly suggested); E28 (Shuqaiq ~28% daily production lost, cause
recorded as pretreatment clogging — A). The engineer's objection is quoted and
**accepted** in our own problem statement.

**Mistake to avoid.** Do not re-defend "we optimise the fouling load" — that is the exact claim we
retracted, and a domain judge will hold the retraction against us harder than the original error.
Never say "we control fouling."

---

### Q2. "You quote the guide saying AOM matters more than intact cells. But that line is a caution against chlorination-dechlorination during a bloom, not a hierarchy of foulants — and intact cells form the cake layer and carry the AOM. Isn't your founding claim a misreading?"
*Source: Critic 1, objection 1.*

**A.** We accept the correction: it is an SOP warning, and we do **not** claim AOM is the dominant
foulant, nor that intact cells "pretreat easily." We use the line only as a **design rule** — do not
add lysis ahead of the barrier — and we quote the guide's own honest seawater removal figures (DAF
40–50%, GMF 20–90%+) rather than the freshwater 99%. The deeper question of AOM-versus-cell
dominance is genuinely contested, so we hold it as grade D, not as fact.

**Backing.** E30 (guide consensus, **B** — regraded from A in v4.2); E31 (seawater DAF 40–50% — B);
E19 (no-lysis leaves a lower load — **D**, our weakest claim). The guide text is quoted verbatim and
page-cited; the criticism is demonstrable from our own source.

**Mistake to avoid.** Never say "cells pretreat easily" — the guide's entire Chapter 9 exists
because they do not. Never present the AOM hierarchy as settled science.

---

### Q3. "Your no-lysis rule has us withhold the oxidant during the one event where toxin risk peaks. Oxidant dosing is also a barrier-control lever for drinking water. Where is your public-health analysis?"
*Source: Critic 3, the approval blocker; Critic 1, objection 2.*

**A.** This was the single defect that would have blocked a utility signature, and we fixed it: the
guide gives the no-lysis rule a **toxin** justification, not only a fouling one — "retaining toxins
inside the algal cells will improve their removal in SWRO pretreatment processes," stated in three
independent places. We therefore treat lysis-avoidance as the better **default**, carry guardrail
**G-n** (toxin risk overrides no-lysis, and any advice to withhold oxidant must state the
toxin-barrier requirement alongside it), and we explicitly do **not** claim no-lysis removes the
toxin barrier. Our own ledger now records the counter-side too: oxidants do degrade some toxins
(ozonation significantly reduced, but did not eliminate, brevetoxin).

**Backing.** E39 (no-lysis has a public-health justification — B, three guide locations: Ch.6 §6.2
p.200, Ch.6 §6.6 p.199, Ch.8 §8.3 p.228); E40 (the honest limit — B); forbidden-claim #11; G-n.
EVIDENCE_LEDGER §5 C10/C11.

**Mistake to avoid.** Never say the no-lysis rule removes the need for a toxin barrier or toxin
monitoring. That is forbidden-claim #11, and it converts our best guardrail into a liability.

---

### Q4. "You ban oxidants, then recommend DBNPA — a biocide that kills cells too. And intact cells lyse anyway under 60–80 bar at the membrane face. So your rule isn't 'no lysis', it's 'no oxidising lysis', a distinction you never defend."
*Source: Critic 1, objection 2.*

**A.** Correct on the wording — it is **no oxidising lysis during a bloom**, and we now say so. DBNPA
is non-oxidising and applied to the RO, not to the feed ahead of the barrier, so it does not create
the dissolved-AOM slug the guide warns about; and we concede the rule is a defensible default, not
an absolute (our falsifiable claim #4 states this is our weakest claim). We keep it because it is
defensible even where the advantage is modest, and because a controller that can add oxidant is a
controller that can add the foulant.

**Backing.** G-a (no oxidant branch; exhaustive state × load test); E30/E39 (B); falsifiable claim
#4 in PROBLEM_STATEMENT §6 ("weakest claim; say so out loud"); K5 (kill criterion if shown wrong).

**Mistake to avoid.** Do not claim the rule is absolute or that non-lytic sequencing is proven to
leave a lower measured load — E19 is grade D and the pilot that would test it does not exist.

---

### Q5. "Three of your 'five responses' aren't selectable at 3 a.m.: subsurface intake is a 10–30-year capital project, GMF is the baseline design of most plants, and depth bias is void in mixed water. Isn't your menu just the plant's existing train, relabelled?"
*Source: Critic 1, objection 3.*

**A.** Largely yes — and we reclassified accordingly. Subsurface intake now sits in a **structural /
capex horizon** (guardrail G-j forces us to state capacity limits, site-specific feasibility and a
payback horizon), not in the operational menu; the operational set is depth bias (stratified sites
only) → coag + DAF → coag + GMF → coag + UF → throttle, which **is** the plant's own kit by design —
the product is the **choice**, not the kit. We do not claim the five are novel, and we no longer
claim that no one else sells the choice: the adjacent space is **occupied** — **SEAWATCH® (Fugro)**
sells desalination intake forecasts with pre-event DAF/dosing activation, and **Spectromarine** sells
"predictive biofouling control ... decision enablement" (vendor material, grade C; Luhede et al. 2025
applies the same cost threshold to a fishery, grade A). What survives is a **domain transfer (grade
D)** — applying cost-loss decision theory at an SWRO intake with a no-lysis menu — and it is **not a
moat**.

**Backing.** CONTROLLER_SPEC §3c (two horizons, G-j); E31/E32 (seawater DAF 40–50%; GMF "most
commonly used" — B); E21 (**RETRACTED v4.4** — novelty claim falsified; prior art named), C18.

**Mistake to avoid.** Never present subsurface intake as an overnight operational lever, and never
call the taxonomy proprietary — it is published in Guide No. 78 Ch.9.

---

### Q6. "Your headline — act at ~9% — is 250,000 ÷ 25,000, two numbers you invented. A 2× error on both swings p* from 2.4% to 28.6%, which reverses your claim. Isn't your one quantified claim a property of your own assumptions?"
*Source: Critic 5, the kill shot; Critic 1, objection 4.*

**A.** Yes, and every place we show `p*` now carries that condition: it is a **modelled default**
(grade D), shown with the sensitivity band, and it is only true while **R ≳ 9** (the avoided hit is
worth at least ~9× a false alarm). Because R is a **ratio**, an equal error in both costs cancels —
what actually matters is whether the ratio holds, and at R = 2.5 the same rule says **wait** on a 10%
signal. It closes only with one plant's false-alarm and hit records, and until then we never present
`p* ≈ 9%` as calibrated.

**Backing.** E38 (decision-rule default — **D**); THRESHOLD_SENSITIVITY (R=40→2.4%, R=10→9.1%,
R=2.5→28.6%); EVIDENCE_LEDGER §5 C13 ("cannot be closed by any edit").

**Mistake to avoid.** Never print `p* ≈ 9%` as a bare number without the R ≥ 9 condition, and never
imply the sensitivity is closed by relabelling. Critic 5's phrase is exact: the headline is a
property of our assumptions until a plant calibrates R.

---

### Q7. "You show a threshold to three significant figures and a verdict in a UI, on inputs you admit are simulated. Isn't that false precision dressed up as a demo?"
*Source: Critic 1, objection 4.*

**A.** The panel is badged **SIMULATED**, the sensitivity band sits inline under the threshold, and
the demo's job is to prove the rule is a **rule** — it flips deterministically at the threshold — not
that the number is right. The decision layer's properties (threshold moves monotonically with the
costs; it does not churn on a noisy probability) are tested, so what a judge is watching is a tested
mechanism, not a claim about the world. The exact riyal inputs are placeholders until a plant's
records replace them.

**Backing.** decision-panel `SIMULATED` badge and `dp-sensitivity` block; acceptance tests D1
(monotonicity), D2 (no churn), D3 (reproducibility) in FEASIBILITY §4.3.

**Mistake to avoid.** Do not defend the exact number — defend the mechanism and point at the label.
The moment you say "9.1%" without "modelled," you have handed the judge Critic 5's kill shot.

---

### Q8. "No operational marine-HAB forecast delivers an 8-hour point-arrival probability at a specific intake — those products are regional and days-to-week. And 8 hours isn't a chemical-resupply timescale; bulk coagulant arrives by tanker in days. Where does '8 h, P = 62%' come from?"
*Source: Critic 1, objection 5.*

**A.** It is a **SIMULATED** headline, labelled as such — not a headline we produce. It is the incoming event forecast we consume, and our own prediction is the measured seasonal risk. The headline maps the plant's existing 24–72 h forecast and exposes a lead time and a probability as a mapping; we hold **no** day-level event-forecast skill figure and never quote one — but we *do* hold a measured **onset** model (**73.9% precision / 61.5% recall, AUC 0.899, 10 of 10 majors (peak ≥35 µg/L)** on a 572-day unseen California holdout; the Gulf satellite-only replication was an honest **no-skill**). On resupply you are right, and we should say "confirm
on-site stock," not "top up": the 8-hour window buys the actions that are genuinely hours-real —
staging DAF/UF, clearing storage, rostering the shift, verifying CIP chemicals. We should not have
implied tanker-scale resupply inside the lead time.

**Backing.** forecast.ts `HEADLINE_FORECAST` (SIMULATED, "no verified marine-HAB accuracy figure");
G-k (never publish a forecast skill figure); E23 (the old 45–60% figure — **retracted**);
PREPARATION_ACTIONS (lead times 2–8 h, and the resupply-relevant one is "confirm," not "order").

**Mistake to avoid.** Never imply we generate the 8-h arrival, or that we hold a **day-level
event-forecast** skill figure. If asked for accuracy, the correct answer is "we hold no day-level
event-forecast number — what we do have is a measured **onset** model: 73.9% precision / 61.5%
recall / AUC 0.899, 8-of-8 majors on a 572-day unseen California holdout."

---

### Q9. "Missimer 2013's own title flags capacity limitation; it's a synthesis of small and mid-scale plants on favourable hydrogeology. Why should a 100,000 m³/d Gulf plant believe −5 to −30% opex and 75–90% SDI reduction?"
*Source: Critic 1, objection 6.*

**A.** It shouldn't be sold as a transferable number — it is a site-specific capex case, and guardrail
G-j requires us to state capacity limits, site-specific feasibility and the assumed payback horizon
whenever we raise it. Gulf conditions are the hostile case (high salinity, low aquifer yield,
fine-sediment clogging, brine-recirculation risk), so we present subsurface intake as a **structural
option requiring a feasibility study**, not as an operational claim. The honest framing is "this is
the best-evidenced method in the document, and it is a capital project with a capacity ceiling."

**Backing.** E29 (Missimer et al. 2013 — **A**, peer-reviewed, but capacity-limited by its own
title); CONTROLLER_SPEC §3c; G-j (`test_structural_advice_qualified`).

**Mistake to avoid.** Never quote 75–90% SDI or −5 to −30% opex as if it transfers to a Gulf plant
without the caveat — that is exactly the borrowing Critic 1 caught.

---

### Q10. "Pre-positioning stock and staff doesn't change how much load reaches the membrane. With an unskilled forecast, a 9% threshold fires often, and every false positive adds C_fa to a cost model with no measured downside. Where's the net benefit?"
*Source: Critic 1, objection 7.*

**A.** We do not claim to change the load — we claim to cut **latency**, and latency is the verified
cost driver (Shuqaiq lost ~28% of daily production with RO suspended). The net-benefit question is
legitimate and has a written test: a retrospective replay showing the early-action sequence beats
CRITICAL-only reaction **net of false-alarm cost** (kill criterion K3, test T7/T8), which we cannot
run until a plant gives us records. We also do not present the "69% avoidable" style saving in the
spec — that was admitted over-claiming and has been removed.

**Backing.** E20 (latency — D); E28 (Shuqaiq — A); K3 (FCI must beat a naive baseline or we report
the null); R20 (false-alarm fatigue is a scored risk, mitigation = hysteresis D2 + logged outcomes).

**Mistake to avoid.** Never claim fouling-load reduction, and never quote a net saving percentage —
we have no measured downside and no plant records.

---

### Q11. "Your own ceiling — 10–20 plants × SAR 180k ≈ $0.5–1.0M ARR — is below the size a venture fund needs to return capital. Walk me through, arithmetically, how a 10× return happens."
*Source: Critic 2, the kill shot and the room question.*

**A.** It doesn't, and we don't pitch it as venture-scale — **this is a realistic niche business, not
a venture-scale rocket, and the ask is sized to match (SAR 400k–1M).** We pitch a grant- or
strategic-funded niche tool and we state the ceiling out loud, because candour about a micro-market
is a feature to plant managers and judges, not a hidden risk. The v4.10 price cut made the ceiling
smaller and we present it proudly as realism: a lower, defensible price on the same plant count is
a more honest number than an inflated one, and a smaller ask is easier to justify against it. The only honest path to a larger pool is **adjacent
hazards** (turbidity events, oil, brine intrusion) on the same rails, and we have not sized that
bottom-up — so we don't claim it. If the room needs a venture outcome, the honest answer is that
this is the wrong shape for it.

**Backing.** BUSINESS_MODEL §4 (ceiling stated, ≈ $0.5–1.0M ARR); Critic 2 kill shot; RISK R13
(niche ceiling — accepted). Ladder superseded by **v5**: free retrospective audit → **Monitor**
subscription → **success fee per validated catch** → **fleet licence**, anchored on the plant's
coagulant spend (1–2% of its chemical budget).

**Mistake to avoid.** Never inflate the TAM or promise venture-scale ARR. Do not dodge the ceiling
question — answering it plainly is the only move that keeps credibility.

---

### Q12. "Even at the new prices, a referral-plant CAC of ≤ SAR 100–150k on a SAR 180k ACV is 56–83% of revenue — you still don't self-fund; every plant is bought with investor money."
*Source: Critic 2, objection 2.*

**A.** Agreed, which is why we call it a plan and not a result. What the v4.10 repricing changed:
the **first plant is acquired for free** — its acquisition cost is the team's in-kind time during
the free-P0 window, so no investor money buys plant one — and the referral-plant CAC target is
**≤ SAR 100–150k** against an **SAR 180k ACV**, giving a payback of **≈ 8–16 months** on P1 gross
profit. That is better arithmetic, not self-funding: the fix is still a **signed channel agreement**
with an EPC or coagulant vendor that pushes CAC further down — and we have not secured one, so the
unit economics remain a target, not a result. Payback in revenue is vanity; we state the
cash-payback problem rather than hiding it.

**Backing.** BUSINESS_MODEL §4 (ACV/CAC/gross margin — D, modelled); GTM §6 (channel models);
Critic 2 objection 2 (arithmetic). Note: the ladder has since moved to **v5** (free audit → Monitor
subscription → success fee per validated catch → fleet licence); the ACV arithmetic above predates it.

**Mistake to avoid.** Never present the "≈ 8–16 month payback" as achieved or as if P0 delivery cost
is not also a cost — Critic 2's arithmetic already accounts for that and a judge may too.

---

### Q13. "P0 is a bespoke audit delivered by humans — 20–40% margin, doesn't scale. One-off studies don't convert to software; they convert you into a services firm."
*Source: Critic 2, objection 3.*

**A.** That is the base rate, and we know it: P0 is a **wedge**, not a product, and it only counts if
a P0 produces a **signed P1**. We have neither a converted pilot nor a subscription yet, so the
conversion claim is unproven. What P0 does buy is the one thing we cannot otherwise get — the
plant's own records, which is the single hard dependency of the entire project.

**Backing.** BUSINESS_MODEL §2 (the free P0 retrospective as the entry wedge); Critic 2 objection 3; R1/R11
(data + long cycle are the top-scored risks).

**Mistake to avoid.** Never present P0 as recurring revenue or as a product. Its only justification
is that it is the same artefact as the retrospective that calibrates the model.

---

### Q14. "Your moat is a calibrated cost pair — one plant's numbers — and a species→method taxonomy that is published in Guide No. 78. An incumbent with the historian copies it in one pilot. And 'we searched and found nothing' is an argument from absence, not a moat."
*Source: Critic 2, objection 4; Critic 4, objections 1 and 3.*

**A.** True on all counts — and **the argument-from-absence clause is now retracted**: an
independent prior-art check falsified it. We concede the incumbents by name. **SEAWATCH® (Fugro)**
sells 7-day desalination intake forecasts and states pretreatment (DAF, chemical dosing) "can be
activated before the event arrives", with a live Middle East desalination case study; **Spectromarine**
sells "predictive biofouling control" with SCADA integration and "decision enablement, not reporting"
(both vendor material, grade C); **Luhede et al. 2025** already applies the identical act/wait cost
threshold — to a shellfish fishery (grade A). So the physics and the taxonomy are public consensus
(grade B), the cost-loss threshold is textbook, and the **only surviving claim is a domain transfer
(grade D)**: applying that threshold at an SWRO intake with a no-lysis-constrained response menu. It
is **not a moat** — an incumbent can add it in a sprint. The only durable asset would be multi-plant
longitudinal records under exclusive terms, which we do not have, so the "calibrated cost pair" is a
moat only against someone with no plant relationship.

**Backing.** E21 (**RETRACTED v4.4** — prior art named: SEAWATCH®/Fugro, Spectromarine, Luhede et al.
2025), C18; E30–E35 (taxonomy — B); Critic 4 "what is genuinely new."

**Mistake to avoid.** Never call published consensus a moat, and never treat a failed search as
proof of novelty — our own ledger now records that search as **failed and retracted** (E21/C18) and
grades what survives **D, a domain transfer**.

---

### Q15. "You're four CS students with no domain co-founder, no sales record, and no right to ask for plant data, in a five-buyer market with a 12–24 month procurement cycle. How do you sell anything?"
*Source: Critic 2, objection 5; Critic 4, objection 6.*

**A.** We don't claim we can yet — that is exactly why the ask is a **mentor introduction and a
dataset, not a cheque**. The two named door-openers are a domain co-founder or sales lead with prior
SWCC/ACWA procurement wins, and a signed channel partner — neither of which we have. Mentor
introductions are hope, not distribution, and we say so.

**Backing.** GTM §1 (stated plainly); Critic 2 objection 5; Critic 4 objection 6 (procurement
friction); R1 (no plant data is the top-scored risk).

**Mistake to avoid.** Never present mentor introductions as a sales channel, and never imply a
procurement relationship we do not have. No implied endorsement by SWCC, SWA, MEWA or any
university.

---

### Q16. "The moment an operator asks, I add a cost-weighted threshold and a response table to the dashboard my engineers already sit in — one quarter, one engineer, on data I already hold. Why is this a company and not a feature?"
*Source: Critic 4, the kill shot.*

**A.** At today's demand level it may well be a feature, which is why we grade the incumbent threat
as real — their own verdict was "ignore them, 2/10," and a low threat score cuts both ways. The
incumbent holds the historian, the forecast integration and the support contract, so in the plants
they serve our per-plant calibration becomes their by-product. Our only counter is speed to a
reference plant and the plant-history moat — and neither exists yet.

**Backing.** Critic 4 kill shot and build-vs-buy estimate ($60–150k, one quarter); E21 (**RETRACTED
v4.4** — the per-action expected-value threshold is a domain transfer (D), not a novel asset), C18.

**Mistake to avoid.** Never deny the incumbent can build it — the honest position is that it is a
feature until a reference plant makes it a product.

---

### Q17. "You graded Guide No. 78 statements as A — but your own scale says A is peer-reviewed/primary. A consensus manual is B. And your demo hard-coded a C_hit (531,894) that appeared nowhere in the ledger."
*Source: Critic 5, the grade audit and forbidden-claim violations.*

**A.** Both were found in hostile review and fixed in v4.2: E30–E36 were regraded **A → B** (the
guide is the sector's consensus reference, high-authority B, not primary literature), and `C_hit` is
now **derived** — `C_mit` (281,894, FCI_MODEL §6) + the documented delta (250,000) = 531,894 — in
both the code and FCI_MODEL §6b. We no longer call the guide "first-party evidence." The residual
honesty point is that the response cards print modelled `tepToMembrane` and `uptime` figures, which
we label MODELLED.

**Backing.** EVIDENCE_LEDGER §5 C9 (regrade) and C12 (C_hit derivation); E30–E36 (now B); forecast.ts
(derived cHit). Critic 5 verified the quotes are accurate and page-cited — the failure was
**inflation, not invention**.

**Mistake to avoid.** Never insist the guide is A-grade primary literature. Concede the regrade
before the judge has to point at it — it reads as discipline, not weakness.

---

### Q18. "You'd have us change a regulated operating procedure — dosing, throttling — on a probability whose cost inputs are invented. No auditor signs that. And 'advisory-only' just moves the liability onto us."
*Source: Critic 3, objections 2 and 3.*

**A.** Correct on both counts, and we don't ask anyone to sign it today: the layer is **advisory-only
with no write path to plant control** (guardrail G-f, tested), and it is not deployable until the
retrospective calibrates `p*`, `C_fa` and `C_hit` on the plant's own records with a pre-registered
decision rule and confidence intervals. On liability, we accept that advisory moves rather than
removes risk, so a pilot requires an executed agreement allocating liability and naming the plant as
owner of the output. The method is defensible; the inputs are not yet evidence.

**Backing.** G-f (`test_no_writeback`); Critic 3 conditions of approval 2 and 3; EVIDENCE_LEDGER §5
C13 (thresholds stay modelled until calibrated).

**Mistake to avoid.** Never claim it is ready to change an SOP, and never imply advisory-only
eliminates the plant's liability — it does not.

---

### Q19. "Your docs say SOP wins every conflict — but your whole value is acting sooner than the SOP. If SOP wins, you can't deliver during the events that matter; if you override it, you breach compliance. Which is it?"
*Source: Critic 3, objection 4.*

**A.** Today, neither — the contradiction is unresolved, and we should say so rather than paper over
it. The resolution is an **SOP-deviation pathway** naming the eligible clauses, the authorising role,
and how the deviation is recorded against change control, which we have not defined. Until that
exists, the product cannot deliver during the events that matter, and pretending otherwise is the
kind of claim a risk officer signs against.

**Backing.** Critic 3 objection 4; REGULATORY open questions (flagged, not invented); G-d
(reversibility + logging).

**Mistake to avoid.** Never claim "SOP wins" and "act sooner than the SOP" in the same breath — a
domain judge will catch the contradiction instantly.

---

### Q20. "Your integration tier reads a plant historian — on critical national infrastructure. Where is your segmentation, data residency, and safety case?"
*Source: Critic 3, objection 5; Critic 4, objection 4.*

**A.** P2 is the last tier and is explicitly gated on the plant's own **safety case, interlocks,
commissioning and liability chain** — we have none of that and say so. Any pilot would require a
read-only, one-way historian export, no route to OT, a stated hosting jurisdiction, and an
NCA-mapped segmentation design, which we have not built. In v4 there is no write-back path at all
(G-f), so P2 is a description of a future tier, not an available product.

**Backing.** G-f (`test_no_writeback`); Critic 3 objection 5; Critic 4 objection 4 (write-back needs
a safety case); BUSINESS_MODEL §2 (P2 as license + SaaS, gated).

**Mistake to avoid.** Never sell P2 as available or as safe-by-design. Four students cannot produce a
functional-safety case, and claiming otherwise is the fastest way to lose a utility judge.

---

## §2. THE FIVE QUESTIONS WE CANNOT FULLY ANSWER

Owning these is worth more than bluffing. For each: the question, and the honest holding response.

| # | The question we cannot answer | Honest holding response |
|---|---|---|
| **H1** | **"Does your controller actually improve outcomes?"** | "We don't know, and we won't pretend. We have no plant validation, no pilot and no measured result. What we have is verified third-party evidence, a prototype that runs on replayed data, and a pre-registered protocol ready for the first plant that gives us records. The test that would answer you is written down (K2/K3, T7/T8) — it just needs the dataset." |
| **H2** | **"What is the accuracy of your bloom probability p?"** | "We hold no **day-level event-forecast** skill figure and never quote one — the one we once cited was retracted because it came from a freshwater-lake study. What we *have* measured is an **onset** model: 73.9% precision / 61.5% recall, AUC 0.899, 10 of 10 majors (peak ≥35 µg/L) on a 572-day unseen California holdout  — and the Gulf satellite-only replication was an honest **no-skill**. The alert's day-level probability is a **modelled** mapping of the plant's existing forecast to site relevance; its calibration is a deliverable of the retrospective, not a claim we make today." |
| **H3** | **"Is p* ≈ 9% the right threshold?"** | "Not proven. It is a modelled default (grade D) from two chosen costs, and it is only true while R ≳ 9. A 2× error on both terms swings p* from 2.4% to 28.6% and reverses the headline below R ≈ 3. It closes only with one plant's false-alarm and hit records — and until then we show the condition, not just the number." |
| **H4** | **"Does the no-lysis sequence actually leave a lower foulant load than lysing-with-capture?"** | "That is our weakest claim — we grade it D, a hypothesis, not a finding. It needs a pilot or published counter-evidence (kill criterion K5), and we say so out loud rather than papering over it. We keep the design rule because it is defensible even if the advantage turns out to be modest." |
| **H5** | **"Do you have a customer, an LOI, or any adoption?"** | "No. No plant data, no pilot, no LOI, no paying customer. That is why the ask is a dataset and a mentor introduction, not money. Our operator conversations are still being run (the Q2 ten-conversation test), and if they show no operator owns bloom cost, the thesis is falsified, not just the pitch — kill criterion K4." |
| **H6** | **"Why not train ONE model on monitoring data from many sites around the world?"** | "We tested exactly that, because it was our own first instinct. Pooled across Europe's national monitoring programme (REPHY: 592 stations, 1987–2022) a model trained on every station but one beats a persistence null on **74 of 85** held-out stations (**AUC 0.829** v 0.728) — so it works *within* a region. Carried across an ocean it **loses to the null** (train Europe, test North America: **0.683** v 0.710). The constraint is not geography, it is **cadence**: the public in-situ record is fortnightly-to-monthly (median gap 14 days), and a 7-day warning cannot be built from a 14-day series. That is precisely why we ask a plant for its own record." |
| **H7** | **"Can't satellites just detect blooms anywhere, without ground data?"** | "Not at plant scale, and we measured it at the easiest possible point: **same-day** detection, no forecast required, satellite chlorophyll against Florida's actual *Karenia brevis* cell counts at Tampa Bay — **AUC 0.651** (PR-AUC 0.197, base rate 10.4%), decaying to **0.584** at a 7-day lag, against **0.941** for the in-situ model on the same site. Three measured reasons: only **21%** of the box's pixels are valid on an average day (cloud/land/quality), Tampa Bay is Case-2 turbid water where ocean colour is least reliable, and chlorophyll is not the species — other algae carry it too. Satellites can *see* a large surface bloom; they cannot carry the detection claim." |
| **H8** | **"Can you predict which way a bloom will move?"** | "Not demonstrated, and we will not claim it. Bloom transport is real physics, but at Tampa Bay the station arrival order only *suggests* the expected direction (arrival rank v distance from the Gulf mouth: r = +0.56, **permutation p = 0.109** on 9 stations), and the wind/current 'signal' we first measured (p = 0.000) turned out to be **seasonal** — within the same calendar month it is a coin flip (4/8 months), and the current anomaly is **1.2 cm/s**, about **7.5 km/week**, against typical coastal currents of 5–20 cm/s. Answering it properly needs a Lagrangian drift model with assimilated currents — a different build, which we would scope before promising." |
| **H9** | **"What about wind? Every bloom model uses wind."** | "We tested it and it does not add skill here. Paired leave-one-station-out on the same 14 stations in both arms (CMEMS 10 m L4 wind, monthly, 2015–2022): **+0.018 AUC, 95% CI [−0.006, +0.041] — includes zero**, and it helped on 8 of 14 stations. That matches our two earlier measurements: ERA5 wind *degraded* the California model, and wind was tested and rejected in the Gulf work. Wind stays out of the feature set — context, not signal." |

**The rule for all five:** state the gap, state the test that closes it, state what we are doing about
it. Never fill the gap with a number we cannot grade. A hostile judge rewards "we don't know, here is
how we'd find out" and punishes a confident fabrication without mercy.

---

## §3. SCORING-CRITERIA MAPPING

MiyahThon winners were selected on **technical and commercial viability**, judged roughly **50/50**
(MIYAHTHON_PLAN §2). This maps our evidence to each axis and names the weakest link honestly.

### 3a. Technical viability (~50%)

| Sub-criterion | What we bring | Evidence / grade | Honest read |
|---|---|---|---|
| **Problem evidence** | Shuqaiq 2021 (Saudi Red Sea; RO suspended, ~28% daily production lost); 2008–09 Arabian Gulf (weeks–months of shutdowns, >650 t fish) | E28 (A), E5 (A/B) | **Strong.** Verified, dated, sourced — and on Saudi and regional ground. |
| **Mechanism soundness** | Latency is the cost driver; lysis adds AOM; the five responses are the industry's own | E20 (D), E30–E35 (B) | **Good but consensus-grade.** Mechanism is the guide's, not measured by us. |
| **Buildability / demo** | Software-only, offline replay, working frontend, 0 console errors; ~$150–600 compute | FEASIBILITY §6; demo verified | **Strong.** A working artefact exists. |
| **Differentiation / novelty** | Method-choice by species from a probabilistic forecast, priced | E21 (**RETRACTED v4.4**), C18 | **Weakest link #1.** No novel claim survives — the adjacent space is **occupied** (SEAWATCH®/Fugro, Spectromarine; Luhede et al. 2025 applies the same threshold to a fishery). Our differentiation is a **domain transfer (grade D)**, not a moat. |
| **Validation** | Measured **onset model** (California): 73.9% precision / 61.5% recall, AUC 0.899, **10 of 10 majors (peak ≥35 µg/L)** on a 572-day unseen holdout; honest **no-skill** Gulf satellite-only replication (0.545 < 0.614 persistence). Plant-facing tests (T1–T8, D1–D3, K1–K9) still have no result | `machine learning/` POC_REPORT; E51 | **Partial.** A measured anchor exists for the *onset/risk* layer — not for the controller's plant-level benefit, which stays the weakest link. |

**Technical weakest link:** *no measured validation of the controller's plant benefit* — that is
unfalsified and every test that would close it needs plant data we do not hold. (The **onset/risk**
layer *is* measured — 73.9% precision / AUC 0.899 / 8-of-8 majors on a 572-day California holdout —
but that is a data-science result, not the commercial decision layer's benefit.) The
evidence-integrity dimension is genuinely strong (graded ledger, retractions, forbidden-claims list)
— but integrity is not proof.

### 3a-bis. Measured findings added since this Q&A was last revised (2026-10-15)

Five measured findings landed after the last revision; they sharpen — and in one case **correct** —
the evidence above. All live in `machine learning/`.

- **The Gulf replication came back an honest NO-SKILL — and it corrects an earlier claim.** The
  satellite-only Arabian Gulf model scored a land-masked holdout **AUC 0.545**, *below* a plain
  **persistence baseline of 0.614**. Root cause: **31% of the study box was land pixels**
  (896 → 616 seaward px/day) and daily coastal satellite chlorophyll is noise-dominated. A previously
  claimed "SST lifts Gulf AUC to 0.683" is **retracted** (land-masked value 0.244 on 105 days). Net:
  **no satellite product is load-bearing; the intake fluorometer is the sensor that matters.**
- **One instrument is enough; record length is the lever.** Adding piers as features buys nothing
  (Newport-only 0.907 vs +Scripps 0.890 vs +all three 0.900). **Length** moves the score: 3y 0.833,
  5y 0.879, 8y 0.952, 11y 0.920 (below ~3 years the monthly baselines are underfit). Cross-site
  transfer is partial (Newport→Scripps 0.798, →Santa Monica 0.824, →Stearns 0.454 = fails);
  zero-label recalibration recovers **40.5% → 57.8%** precision against **73.9%** same-site.
- **The land mask is mandatory in the satellite layer.** Land pixels averaged **21.9 µg/L** (peak
  99.9) against ocean **0.21 µg/L** — the earlier "patches" were land contamination. In the last 90
  days exactly **one** real patch (2026-09-09, 6 px, ~94 km offshore).
- **Real species-level ground truth exists at our own pier.** `HABs-NewportBeachPier` (CalHABMAP, on
  the same ERDDAP) carries weekly cell counts since 2008 (*Pseudo-nitzschia*, *Alexandrium*,
  *Dinophysis*, *Lingulodinium*, *Akashiwo*, *Cochlodinium*) plus particulate domoic acid — 64 of our
  68 episodes have a species sample within ±7 days, and 41 of those 64 are confirmed algal. That is
  the path to an algal-vs-non-algal label. (Note: **"NOAA HABSOOS" does not exist**; the real NOAA
  system is **HABSOS**, Gulf of America, *Karenia brevis*.)
- **Sensors fail channel-by-channel, silently.** The SCCOOS Newport chlorophyll channel has returned
  **blank since 2026-08-11** while its temperature channel is live — never imply the chlorophyll feed
  is currently live.

The 2026-10-15 free-sensor sweep rejected wind after a 4-pier replication (mean +0.0025, only 2 of 4
sites positive), precipitation is harmful, and gap-filled Kd490 (+0.0054, p=0.70) / SPM (+0.0031,
p=0.65) are noise — every free atmospheric/marine variable moved |ΔAUC| ≤ 0.011.

### 3b. Commercial viability (~50%)

| Sub-criterion | What we bring | Evidence / grade | Honest read |
|---|---|---|---|
| **Market & pain** | A named, costly, recurring pain; buyer named (SWCC, ACWA, Veolia, Doosan, Metito) | E6/E7 (B); BUSINESS_MODEL §3 | **Good.** The pain is real and verified; the *ownership* of it by operations is unproven (K4). |
| **Pricing** | v5 ladder: free retrospective audit → **Monitor** subscription → **success fee per validated catch** → **fleet licence**, anchored on the plant's coagulant spend (1–2% of its chemical budget) | BUSINESS_MODEL §2 (v5) | **Plausible, unvalidated.** No operator has agreed a price. |
| **Unit economics** | ACV ~SAR 180k (~$48k), GM 85–90%, referral-plant CAC target ≤ SAR 100–150k | BUSINESS_MODEL §4 (**D**) | **Weakest link.** CAC is still 56–83% of revenue; not self-funding without a signed channel. |
| **GTM & team** | Staged funnel; P0 wedge; channel options | GTM §2/§6 | **Weak.** No domain co-founder, no sales record, no reference plant, 5-buyer market, 12–24 month cycles. |
| **Defensibility & risk** | Species→method taxonomy + accumulated plant history; scored risk register | E21 (**RETRACTED v4.4**), C18; RISK_REGISTER | **Weak.** No novelty claim survives (SEAWATCH®/Fugro, Spectromarine occupy the space); the moat is a moat only against someone with no plant relationship. |
| **Honesty (judge signal)** | Ceiling stated, forbidden-claims list, null-result stories pre-written | BUSINESS_MODEL §4; RISK §5 | **Strong.** Candour reads as competence to judges who punish inflation. |

**Commercial weakest link:** *no signed customer and a CAC that exceeds the ACV* — the business is a
plan with arithmetic, not a business with a buyer. The VC critic's "$0.5–1.0M ARR, honestly
uninvestable for venture" is the number to own, not to argue with.

### 3c. The one-line verdict to give a judge who asks "how do you score?"
> "Technically, our evidence is graded and our artefact runs, but our benefit is unvalidated and our
> novelty is unproven — we'd score ourselves around **6–7/10 on technical evidence** and **3/10 on
> commercial execution**, because we have no customer, no pilot and a CAC we haven't solved. We're
> telling you that rather than a higher number we can't defend."

---

## §4. THE 90-SECOND BACKUP VIDEO SCRIPT

**Design constraint:** must work if the projector fails. Therefore it is an **audio-led screen
recording** of the same offline replay, playable on the venue laptop's own screen (judges gather
round) or sent as a file. The narration carries the whole argument, so it survives even if nobody
can see the screen. No live API, no internet. Record at 1080p, 90 seconds, and keep a copy on a USB
stick and in cloud storage.

| # | Time | Shot (screen) | Narration (what must land) |
|---|---|---|---|
| 1 | 0:00–0:08 | Title card: "BloomShield — the decision layer on top of the forecast you already get." | "Saudi Arabia already monitors and forecasts blooms. Thirty-five smart buoys, AI intake models 24 to 72 hours ahead. **We predict this site's risk, then we decide what to do about the forecast.**" |
| 2 | 0:08–0:22 | Forecast alert panel: "BLOOM EXPECTED IN ~8 H", P = 62%, surrogate agreement 71%, chl-a 63.1 µg/L Category IV (the site's own 28.8-yr record event). | "This alert is simulated, and we say so. It shows what a raw forecast stops at: a lead time and a probability. The plant's real forecast is an input we consume — we quote no accuracy figure for it, and none for Gulf water. What we measured ourselves is the California onset model (AUC 0.899, 10 of 10 majors (peak ≥35 µg/L))." |
| 3 | 0:22–0:38 | Decision panel: costs C_fa 25k, C_hit 531,894, C_mit 281,894, R = 10, p* = 9.1%. | "Here's the decision a raw forecast leaves out. Act when the hit is more likely than the false-alarm-to-hit ratio: p* = 1 over 1 plus R. In the default, the avoided hit is worth ten times a false alarm, so the threshold sits at nine percent." |
| 4 | 0:38–0:54 | Slider dragged from 62% down to 9%: verdict flips ACT → WAIT; drag back to 10%: flips to ACT. | "Watch the verdict flip. Above nine percent the layer says act; below it, wait. That flip point is the product — a rule, not a mood. And note: every cost here is modelled; the headline holds only while R is about nine or more." |
| 5 | 0:54–1:08 | Response-train view: five cards — Intercept, Capture, Media Filter, Polish, Throttle — one marked Recommended. | "The response set is the industry's own five, from Guide 78 — the plant's own treatment train. We propose no device. Oxidation is the rejected counterfactual: it bursts the cells and releases the organic matter that fouls the membrane." |
| 6 | 1:08–1:20 | Authorization modal → checkbox ticked → "Authorize Treatment" → walkthrough auto-steps the five cards. | "Nothing enters the feed without the operator. Authorize, and the layer steps through each response. This is advisory-only — there is no write path to plant control." |
| 7 | 1:20–1:30 | Closing card: "One plant's records. That is the whole ask." | "We have no plant data yet, and we won't pretend otherwise. What we're asking for is one plant's records under NDA — and we'll tell you honestly whether the number holds. Thank you." |

**If the video is played because the demo failed:** open with one spoken line before pressing play —
"the live demo isn't cooperating, so here is the same run, recorded" — then play it straight through
without narrating over it.

---

## §5. THE LIVE DEMO RUN-SHEET

Route: the local decision-layer build at **`/demo`** (repo `frontend/`) — the run-sheet below.
**The live, public panel is `bloom-shield.com/Live`** (repo `webapp/`), a four-tab ML dashboard —
**Overview / Map / Bloom history / Plant view** — and that is the panel the newest meeting prep
demos; show it first on stage. The `/demo` replay runs **offline** from a replayed dataset — no live
API, no external dependency. Default state on load: **DEMO mode, replay playing** (starts at
"Baseline monitoring").
The replay auto-advances one stage every 7 seconds and **deliberately pauses at stage 6,
"Authorization required," awaiting the operator** — it cannot run past that point without
authorization, so it will wait for you. Stages 4–6 also show a red "HARMFUL ALGAL BLOOM DETECTED"
banner.

**Exact click sequence, in order.**

| Step | Click | What to say |
|---|---|---|
| **1. Forecast alert** | On load, the **Forecast alert panel** sits at the top of the Command center. Point at it. (If you are not there, click **"Command center"** in the left nav.) | "Bloom expected in about eight hours, probability 62%, surrogate agreement 71% — that is agreement between the surrogate signals, not a forecast-accuracy figure — chlorophyll 63.1, our site's record event, Category IV severe. This is simulated, and labelled. A raw forecast stops here: a lead time and a probability. What it doesn't give you is a decision." |
| **2. Decision slider (the flip)** | In the **"Risk & cost decision"** panel on the right, find the **"Vary bloom probability p"** slider (default 62%). **Drag it left to 9.** The verdict flips from **ACT – PRE-DOSE** to **WAIT – MONITOR**. **Drag it right to 10.** It flips back to **ACT – PRE-DOSE**. | "The layer computes the threshold — p-star equals one over one plus R. At the default costs, R is ten, so the threshold is nine point one percent. Above it: act. Below it: wait. The flip point is shown on the gauge, so you can see this is a rule, not a mood. And I'll say it plainly: the costs are modelled; this holds only while R is about nine or more." |
| **3. Advance to authorization** | If the replay has not yet reached stage 6, click the **⏭ Step forward** button (bottom replay dock) until the status reads **"Awaiting operator authorization."** (At stage 6 the step button locks — that is intentional.) | "The replay has walked the bloom from a regional anomaly to a confirmed approach at Intake A. It now waits for a human — nothing is autonomous." |
| **4. Five response cards** | Click **"Response train"** in the left nav. The **Response menu** shows the five cards: **Intercept, Capture, Media Filter, Polish, Throttle**, with one marked **Recommended** (at risk 89, that is **Polish**). | "Five responses, the industry's own from Guide 78: avoid, separate gently, separate conventionally, polish, or contain. The recommended one updates with risk. We propose no device — every lever belongs to the plant." |
| **5. Authorize walkthrough** | In the **"Operator control"** panel below the cards, click **"Review & Authorize Treatment."** In the modal, **tick "I confirm authorization of this treatment cycle,"** then click **"Authorize Treatment."** The cards begin auto-stepping through all five, counter **N / 5**. | "Operator-authorized. The layer now steps through each response in turn — this is the sequencing decision, not an action. Advisory only: no command reaches hardware." |
| **6. (Optional) Freeze / replay** | Click **"Take control"** to stop the walkthrough on the current card, or click any card to select it. Click **"Step through every response again"** to replay. | "I can take control at any point — the plant keeps the choice." |

**The two most likely things that break live, and the recovery line for each.**

1. **The authorize button is disabled or the walkthrough won't start.** Cause: the replay has not yet
   reached stage 6 (still auto-advancing), or you are in the wrong view so the button isn't visible.
   *Recovery line:* "The replay is still walking the bloom in — it holds at the authorization gate by
   design. One moment." *Then:* click **⏭ Step forward** until the status reads "Awaiting operator
   authorization," and confirm you are in **Response train** (or Command center, where the same
   Operator control panel appears).

2. **The decision slider doesn't visibly flip.** Cause: a trackpad drag on a projector misses the
   range input, or you drag to a value that reads as above the threshold. *Recovery line:* "Let me
   set it exactly — the flip is at nine point one percent." *Then:* click near the left end of the
   slider track, then nudge with the arrow keys to **9** (WAIT) and **10** (ACT); if it still won't
   move, point at the **threshold gauge** (the p* 9.1% marker) and state the rule verbally.

**Third-order fallback (not counted in the two, but have it ready):** if the app itself won't load
(wrong URL, dev server down, venue Wi-Fi), **play the 90-second backup video** (§4) and narrate the
Q&A from this document. The demo is offline-capable, so this should only happen if the laptop, not
the network, is the problem.

---

## §6. REHEARSAL PLAN

**Order of drilling** (do not reorder — each step depends on the one before):

1. **Script read-through (30 min).** One person reads §5 top to bottom while the demo runs; the
   presenter narrates from memory. Goal: the six demo steps in the right order, no notes.
2. **Demo muscle memory (×5, timed).** Run §5 end to end five times, timed, until it is under 90
   seconds without looking at the screen. Break it deliberately: start from the wrong view, from a
   paused replay, mid-walkthrough — and recover.
3. **Q&A drills on the Top 20 (§1).** A teammate fires the twenty questions in random order; the
   presenter answers in the three-sentence form. Score each on: did you concede the true part, cite a
   grade, and avoid the stated mistake?
4. **The five unanswerables (§2).** Drill H1–H5 until the holding response is automatic. The failure
   to rehearse against is **bluffing** — inventing a number under pressure.
5. **Hostile mock (×2).** One teammate plays the domain engineer (Guide No. 78 open), one the utility
   risk officer, one the VC. They attack, not encourage. Full 3-minute pitch + demo + 10-minute Q&A.
6. **Forbidden-claims audit.** Before every rehearsal, read the deck and demo against
   EVIDENCE_LEDGER §2 (11 forbidden claims). Any slide or line that breaches one is cut.
7. **Backup-video test.** Play the §4 video twice on the **actual venue laptop**, offline. Confirm it
   runs with Wi-Fi off.
8. **Timing.** 3-minute pitch + 90-second demo + Q&A, timed, three times on the final day.

**The three failure modes to rehearse against.**

| # | Failure mode | Why it loses | Rehearsal drill |
|---|---|---|---|
| **F1** | **Over-claiming under Q&A pressure.** Saying "we control fouling," "we forecast," "zero TEP," or printing p* without the R ≥ 9 condition. | A domain judge catches it instantly and it is the single fastest way to lose the round (RISK R16). | Drill 3 + the forbidden-claims audit; a teammate shouts "FLAG" whenever a forbidden phrase is spoken, and the answer restarts. |
| **F2** | **The demo beat failing live.** The slider not flipping, or the authorize walkthrough not starting. | It is the one moment that separates us from a slide deck; a dead demo reads as a dead product. | Drill 2 (break-and-recover) + the two recovery lines in §5, memorised. |
| **F3** | **Bluffing on an unanswerable.** Inventing a plant-validation result, a forecast-accuracy figure, or a customer. | It converts an honest gap into a credibility collapse; the five §2 questions are the ones most likely to tempt it. | Drill 4 — rehearse the holding responses until "we don't know, here's how we'd find out" is the reflex. |

**Pre-final must-be-true checklist** (from MIYAHTHON_PLAN §6):
1. The demo runs offline on the replayed event, twice in a row, on the venue laptop.
2. Every quantitative claim is in the evidence ledger or tagged SIMULATED.
3. The team can name the buyer, the price and the pilot path without hesitation.
4. ≥5 operator conversations are logged, with the operators' own words about bloom cost.
5. A written null-result story exists for each kill criterion K1–K9.
6. The demo shows the forecast alert **and** the slider flipping the verdict at the threshold —
   offline, twice in a row.
