# BloomShield v4 — Utility Risk, Compliance & Operational-Safety Sign-Off
## Review desk: risk / compliance / operational safety, large state SWRO operator
**Reviewer posture:** signature carries consequences. **Reviewing:** REGULATORY.md, CONTROLLER_SPEC.md, SYSTEM_ARCHITECTURE.md, RISK_REGISTER.md, TEST_PLAN.md, plus the pricing ladder and response-options note. **Date:** Oct 12, 2026.

---

## Verdict

**NOT DEPLOYABLE AS DESCRIBED — adoptability 3/10.** As an advisory concept with a clean evidence log it has real merit; as a thing I would let touch a live plant's operating decision it is, today, a well-documented liability with a public-health gap at its centre.

---

## The approval blocker

The controller's central design rule — never advise oxidative treatment during a bloom — is presented as an unqualified fouling benefit, and nowhere in the reviewed set is the *drinking-water toxin* side of that trade-off stated, priced or gated. At a plant with a toxin-forming taxon, oxidant dosing is also a barrier-control lever; advising against it to protect membranes without a documented toxin-risk assessment trades a hazard I can see for one I cannot. I will not sign a change to operating philosophy that suppresses a barrier control without a public-health analysis naming the taxa, the toxin route and the residual barrier — and I cannot find that analysis.

---

## Ranked objections

**1. Public-health trade-off is absent, not merely thin.** (a) The no-lysis rule (G-a, G-i, §9.11 quote) is framed purely around AOM/fouling; toxins appear only in passing (DAF "removes toxins"; copper sulfate "little toxin degradation"), and nothing analyses what happens to dissolved toxins when you *withhold* the oxidant that would otherwise destroy or partition them. (b) A drinking-water plant that removes a barrier-control input on a vendor's recommendation, during the one event where toxin risk peaks, is an exposure I cannot defend after the fact. (c) Clear it with a toxin-risk annex: taxon-by-taxon toxin likelihood, the plant's barrier stack, the residual barrier when oxidant is held, and a hard rule that toxin risk *overrides* the no-lysis preference. Absent that, G-a is a hazard, not a guardrail.

**2. Pre-emptive action rests on an admitted-fiction number.** (a) `p* ≈ 9%`, `C_hit−C_mit = 250,000 SAR`, `C_fa = 25,000 SAR` are all labelled MODELLED/ESTIMATED/SIMULATED and the team states it holds no plant data. (b) Changing a regulated operating procedure — dosing, throttling — on a probability whose cost inputs are invented is not defensible to an auditor, however tidy the arithmetic. The *method* is defensible; the *inputs* are not yet evidence. (c) Clear it only after the retrospective (L4) calibrates `p*`, `C_fa`, `C_hit` on this plant's own records, with a stated confidence interval and a pre-registered decision rule filed before the season.

**3. Advisory-only moves the liability, it does not remove it.** (a) G-f / §4 keep BloomShield out of the control path and invent no indemnity; the pilot agreement "must say" who owns the output and "should be the plant." (b) If I act on your advice and it is wrong, the plant still answers — so I am accepting a recommendation from a party with no skin in the outcome, no insurance, and no executed liability instrument. No risk function signs that. (c) Clear it with an executed pilot agreement: defined liability allocation, insurance or a capped-indemnity clause, and a single sentence naming the plant as owner of the output. Until that exists, "advisory" is a disclaimer, not a control.

**4. The change-control contradiction is not resolved.** (a) The docs say recommendations must not conflict with regulator-required procedures and "SOP wins; conflict logged as data" — while the whole value proposition is to change what the plant does *sooner* than the SOP does. (b) If the SOP wins every conflict, the product cannot deliver during the events that matter; if it overrides the SOP, the compliance boundary is breached. (c) Clear it with an SOP-deviation pathway: eligible clauses, the authorising role, and how the deviation is recorded against change control.

**5. Cybersecurity and control-layer exposure is one table row.** (a) The docs name NCA expectations and a "small VPS," but there is no segmentation model, no data-residency statement, no OT/IT boundary, no incident-response or patch posture — and P2 "Response Control" sits in the published pricing ladder as a control-integration tier. (b) A new layer reading a plant historian and *priced toward control* is an attack surface on critical national infrastructure; "align with NCA rather than arguing" is not an architecture. (c) Clear it with a segmentation design (read-only, one-way historian export; no route to OT), a stated hosting jurisdiction, and a mapping to our NCA control obligations before any pilot data moves.

**6. Data governance is intent, not instrument.** (a) The first sale is an audit of this plant's bloom, CIP, chemical and production records — but the docs offer "NDA-first" and "on-prem option" as principles, with no named NDA, cloud or jurisdiction. (b) A student team holding critical-infrastructure records needs a signed instrument and a named legal entity, not a design preference. (c) Clear it with an executed NDA naming the data controller, jurisdiction and retention/deletion terms, with on-prem as the *default* for non-aggregated data.

**7. Operator trust mitigation is specified but unproven.** (a) Hysteresis, dead-band and persistence are documented in the spec, but the only evidence is a *synthetic* property test (D2/P4); R20 concedes the 9% default "may over-trigger." (b) A recommendation wrong twice is ignored forever, and the mitigation is currently paper. (c) Clear it with a per-season false-alarm budget, an operator-agreed tolerance, and logged outcomes showing the realised rate against that budget.

**8. Fail-safe posture is asserted, not operationalised.** (a) "Stale ⇒ HOLD" exists (G-c) but there is no defined behaviour at shift change, no authority handover, no drift-instrument escalation, no owner when the tool is silent. (b) A tool that fails to a silent HOLD during an event leaves the plant without the support it bought. (c) Clear it with a written operating procedure: handover behaviour, degraded-mode ownership, and an escalation path that never leaves a shift with no posture.

---

## What they got right operationally

- **The no-write-back boundary (G-f) is genuine and tested** — no path to plant control in the shipped build. Correct starting posture.
- **The evidence log is audit-grade in design** — append-only, deterministic, replayable, every decision carrying `p`, `p*`, costs and provenance (G-e, D3, R5). Exactly the artefact an auditor or insurer wants after an event.
- **Per-action thresholds with enforced ordering (G-m) is sound** — cheap reversible actions fire early, expensive ones demand stronger evidence.
- **Refusing to claim a forecast-skill number it does not hold (G-k)** is rare honesty and it counts.

---

## Conditions of approval (before any pilot at my plant)

1. A **toxin/public-health annex** covering toxin-forming taxa, the barrier stack, residual-barrier analysis when oxidant is withheld, and a rule that toxin risk overrides no-lysis.
2. **Executed pilot agreement**: liability allocation, insurance or capped indemnity, and the plant named as owner of the output.
3. **L4 retrospective complete** — `p*`, `C_fa`, `C_hit`, `C_mit` calibrated on our records, with a pre-registered decision rule and confidence intervals.
4. A **cybersecurity/segmentation design and data-residency statement** mapped to our NCA obligations; on-prem as default for raw data.
5. An **SOP-deviation pathway** naming eligible clauses, the authorising role, and the change-control record.
6. A **written fail-safe operating procedure** (stale feed, shift change, instrument drift) with named ownership.
7. A **false-alarm budget and realised-rate log** agreed with the operations team before the first bloom season.

---

## Confidence in my criticism

**Judgement, not cited regulation.** I am not aware of a specific Saudi statute forbidding action on a forecast probability, and I have deliberately not invented one — the team's own REGULATORY.md correctly flags these as open questions for their compliance officer. My objections rest on general utility risk practice: barrier-control integrity for drinking water, change-control discipline, liability allocation for third-party advice, and critical-infrastructure security expectations. Those are the standards I sign against; they are why the answer is "not yet," not "never." The method is sound; the evidence and the public-health framing are what is missing.
