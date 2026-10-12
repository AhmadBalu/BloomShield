# CRITIC 1 — DOMAIN / PROCESS ENGINEERING

**Reviewer:** hostile senior SWRO process engineer (20+ yr plant experience). Not affiliated with the team.
**Date:** Oct 12, 2026 · **Scope:** the technical core, judged on its own cited evidence plus domain judgement.
**Convention:** claims from the team's docs are quoted; **[OPINION]** marks my own judgement, not a source.

---

## VERDICT: **NOT FEASIBLE** as a *fouling-control controller* — **CONDITIONALLY FEASIBLE** only after being demoted to a *response-timing / production-loss* advisory. Score **4/10**.

The 4 is not zero because the latency reframing is real. The core "forecast-aware adaptive *pretreatment* controller" — a layer that adapts treatment to a bloom — does not survive contact with what a plant can measure, control, or verify. They have already half-discovered this themselves in v4 (they moved the headline from lysis to latency); the honest move is to finish the retreat and drop the pretreatment-selection claim.

---

## THE KILL SHOT

The controller optimises a quantity it cannot measure, cannot control with the levers it offers, and cannot verify after the fact: TEP/AOM fouling load. There is no online TEP sensor (their own forbidden-claims list #1), the Adom evidence they lean on shows their available pretreatment removes only ~30% of TEP, and the one lever that does attack dissolved TEP — coagulation — is already baseline operation at every plant. So the "adaptive" decision layer varies a dose and a draw depth over a hidden variable, against an objective the plant cannot observe, and then reports a modelled cost difference as if it had controlled something. That is not a controller; it is a dashboard with a decision rule attached.

---

## RANKED OBJECTIONS

**1. The founding claim misreads the guide and is contradicted by their own citations.**
*(a)* "The AOM is more important in terms of negative impacts than the intact cells, **which are more easily removed during pretreatment**."
*(b)* The quote is a *caution against chlorination-dechlorination during a bloom* — a specific SOP warning — not a hierarchy of foulants. Two moves are smuggled in: (i) "more important than intact cells" becomes "the dominant foulant"; (ii) "more easily removed" becomes "pretreat easily." But their own E31/E32 kill (ii): seawater DAF removes only **40–50%** of cells, GMF **20–90%**, full-scale seawater DAF experience "very limited." If cells pretreated easily, the guide's Chapter 9 would not exist. Intact cells are not benign: they form the cake layer, they are the biofilm substrate, they blind filters, and they *carry* the AOM. "Hard to remove" (Adom: 90% chlorophyll, 30% TEP) also does not equal "dominant cause of flux decline" — they conflate *removal difficulty* with *fouling causality*.
*(c)* Needed: a plant-scale mass balance showing TEP-derived biopolymer flux to the membrane exceeds cell-derived cake/biofilm resistance in the same event. No such measurement is cited, and they admit none exists.

**2. The no-lysis rule is stated as an absolute and is internally self-contradicting.**
*(a)* "G-a is the design rule of the whole project… a controller that can add oxidant is a controller that can add the foulant."
*(b)* It bans oxidants, then recommends **DBNPA** (option 5) — a biocide that kills cells too. The rule is not "no lysis," it is "no *oxidising* lysis," and that distinction is never defended. Worse, the prohibition ignores where cells actually lyse: intact cells carried onto the RO membrane rupture *under 60–80 bar and shear*, releasing AOM and toxins at the membrane face — the worst possible location. There are documented cases where controlled lysis **upstream with capture** (oxidant + coagulation + DAF/GMF) beats letting cells through. And on intake integrity: pre-chlorination often exists to control macrofouling (mussels, biofilms) in tunnels and pipelines; a blanket "suspend chlorination" during a bloom can foul the intake itself — a new hazard they never price.
*(c)* Needed: evidence that a non-lytic sequence leaves a lower *measured* foulant load than a lysing-with-capture sequence at plant scale. Their own falsifiable-claim #4 concedes this is their "weakest claim." It is not weak — it is the load-bearing assumption, and it is unproven.

**3. The "industry-standard five" is not a decision taxonomy; it is a chapter list.**
*(a)* "The response set is the plant's own treatment train."
*(b)* Three of the five are not responses an operator can select. **Subsurface intake** is a 10–30-year capital project — *not selectable at 03:00 during a bloom*, as they themselves admit (§3c). Selling it inside a real-time decision UI to a brownfield open-intake operator is a greenfield option dressed as a lever. **GMF** is the *baseline design* of most SWRO plants (their own E32: "most commonly used… today") — that is not a response, that is what they are already running. **Depth bias** is void in mixed water (their own admission). Strip those and the menu collapses to: "run DAF if you have it, run UF if you have it, else throttle" — which is exactly what operators already do. The claimed novelty ("select *which* treatment for *which* species") rests on a taxon→method table that no plant can feed in real time (they need imaging/flow-cytometry they do not have).
*(c)* Needed: a species→method mapping validated on real intake events showing a *different* method is optimal for different taxa at equal chlorophyll — otherwise the "species-aware" claim is a plausible story, not a product.

**4. The numbers are modelled all the way down, and the UI presents them as if they are not.**
*(a)* "decision: p = 0.62 > p* = 0.09 (C_fa 25k) → ACT."
*(b)* `p*` is derived from `C_hit`, `C_mit`, `C_fa` — all SIMULATED, none calibrated, and they admit no plant data exists. So the flagship output ("act at ~9%") is arithmetic on invented inputs, shown to three significant figures. The `tepToMembrane` values (18/32/12/0) in the menu are "invented" by their own RESPONSE_OPTIONS §5. And there is a definitional wobble: `C_hit − C_mit` is supposed to be the *avoidable* cost of being unprepared, but they set it to "one production day" (250k) while their own modelled avoidable is 615k — they picked the floor, which is defensible as conservatism but makes p* arbitrary. The evidence base supports **no** threshold at all.
*(c)* Needed: one plant's bloom + CIP + chemical + production records, from which a *fitted* `β1` beats a naive bloom-month baseline on a hold-out event (their own K3). Until then, showing percentages in a decision UI is false precision, not a demo.

**5. The 8-hour lead time is fabricated precision.**
*(a)* "Bloom expected to reach the intake in ~8 hours, P = 62%."
*(b)* No operational marine-HAB forecast delivers an 8-h point-arrival probability at a specific intake; CMEMS/ASIMUTH-style products are regional, days-to-week, probability-of-bloom scale. They hold **no** forecast-skill number (their own G-k). They have taken a 24–72 h regional forecast and relabelled it as an 8-h arrival probability with a confidence — inventing the input their whole decision rule consumes. Compounding it: "8 hours is time to top up coagulant stocks." Bulk coagulant arrives by tanker; **8 h is not a chemical-delivery timescale** — stock top-up is days, not hours. Staging DAF/UF and staffing is hours-real; chemical resupply is not.
*(c)* Needed: a named forecast product with a published point-intake arrival skill at ≤12 h, and a dosing/logistics plan showing which actions genuinely complete inside the lead time.

**6. Missimer 2013 does not transfer to a 100,000 m³/d Gulf plant.**
*(a)* "SDI lowered 75–90%, nearly all algae removed… opex −5 to −30%."
*(b)* The paper's own title flags **capacity limitation**; the underlying dataset is a synthesis of existing plants, several small/mid-scale with favourable, permeable hydrogeology (carbonate sands, volcanic coasts). Gulf conditions are the hostile case: high salinity, low aquifer yield, fine-sediment clogging, and — critically — **brine/reject recirculation risk** back into a beach-well gallery on a congested coastline. Many Gulf plants use open intakes *precisely because* wells cannot yield the flow. Their supporting Jeddah evidence (E12) is likewise not a 100,000 m³/d case. Presenting −5 to −30% opex and 75–90% SDI to a Gulf operator is borrowing a result from a different hydrogeology.
*(c)* Needed: a subsurface-intake plant at ≥100,000 m³/d in the Red Sea/Gulf with a published multi-year SDI, algae and biopolymer series, plus a site-specific aquifer-yield study.

**7. The claimed benefit does not follow from the levers.**
*(a)* "Response latency — not membrane destruction — is the dominant verified bloom cost."
*(b)* [OPINION] This reframing is correct and is their best work. But it does not rescue the controller. Pre-positioning stock, staff and storage does not change how much load reaches the membrane — it only makes the plant ready to react faster to something it already reacts to. With an unskilled forecast, a 9% threshold fires often; every false positive adds `C_fa` to a cost model that already has no measured downside. The net modelled saving (69% avoidable) is admitted over-claiming and should not exist in the spec at all.
*(c)* Needed: a retrospective replay on real records showing the early-action sequence beats CRITICAL-only reaction net of false-alarm cost. That is a legitimate, obtainable test — and it is the only one that matters.

---

## THINGS THEY GOT RIGHT

- **The latency reframing** (production loss > membrane death) is genuinely correct and evidence-backed (Israel 2026, Shuqaiq 2021). It is the strongest idea in the project.
- **Epistemic hygiene** is unusually good: graded ledger, explicit retractions (E22, E23), a hard forbidden-claims list, and labelling of SIMULATED/ESTIMATED. Better than most funded startups.
- **Rejecting acoustophoresis** on throughput grounds (~400–700 mL/min per channel) is correct and they had the discipline to drop it.
- **Quoting the guide's seawater DAF 40–50%** rather than the freshwater 99% is honest and shows they actually read the source.
- The **per-action threshold** insight (cheap reversible actions should fire early, expensive ones late) is sound decision theory and a real refinement over a single plant-wide trigger.

---

## WHAT WOULD CHANGE MY MIND

1. **One plant's 12–24 months of records** (bloom dates, CIP, dosing, production) showing (i) a bloom signal above noise and (ii) the early sequence beating CRITICAL-only reaction *net of false alarms*. This single dataset converts most of the above from "unfounded" to "tested."
2. **A measured TEP/surrogate-to-flux correlation at plant scale** proving the levers actually move the fouling load — i.e. that the variable they optimise is controllable.
3. **A named ≤12 h point-intake forecast product with published skill**, replacing the invented 8 h / 62%.
4. **A ≥100,000 m³/d Gulf subsurface-intake case**, or honest reclassification of subsurface intake as greenfield-only.
5. **Evidence that the non-lytic sequence beats lysing-with-capture** on measured foulant load (their falsifiable-claim #4).

## CONFIDENCE IN MY OWN CRITICISM

**High** on objections 3, 4, 5 and 6 — these rest on the team's own quotes, their own admissions, and checkable engineering facts (chemical logistics, forecast-product scale, hydrogeology). **Medium-high** on 1 and 2 — the *misreading* of the quote is demonstrable, but the deeper question of AOM-vs-cell dominance is genuinely contested in the literature and I am partly on **[OPINION]** there. **Medium** on 7 — the reframing is right and my objection is to the inference drawn from it, not the fact. I have not re-verified the guide page numbers or Missimer's site list; if those are misquoted, that is a *worse* finding, not a defence.
