"use client";

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";

export type Lang = "en" | "ar";

const STORAGE_KEY = "bs-lang";

/* ------------------------------------------------------------------------- */
/* Dictionaries. `en` is the source of truth for key names; `ar` must match.  */
/* Segmented strings (a / strong / b) exist so bold terms can survive        */
/* translation without embedding markup in the dictionary.                   */
/* ------------------------------------------------------------------------- */

export const en = {
  /* nav */
  "nav.home": "BloomShield home",
  "nav.sections": "Sections",
  "nav.problem": "The problem",
  "nav.system": "The system",
  "nav.number": "The number",
  "nav.evidence": "Evidence",
  "nav.cta": "Run the demo",
  "nav.lang": "العربية",
  "nav.langLabel": "Switch to Arabic",

  /* hero */
  "hero.eyebrow": "Bloom-cost control layer · Miyahthon 3 · v4",
  "hero.title1": "Price the bloom.",
  "hero.title2": "Stay ahead of it.",
  "hero.lede1":
    "A bloom does not have to destroy a membrane to cost an operator money. In August 2021 it cost Shuqaiq’s RO system its uptime on Saudi Arabia’s own Red Sea coast —",
  "hero.ledeStrong1": "~28% of daily production",
  "hero.lede2": ", with pretreatment clogging the recorded cause. BloomShield turns a bloom into a",
  "hero.ledeStrong2": "cost number",
  "hero.lede3":
    "and sequences a response that keeps the pretreatment train ahead of it — without ever adding lysis.",
  "hero.cta1": "Run the response demo",
  "hero.cta2": "See the number",
  "hero.fact1v": "~28%",
  "hero.fact1l": "of Shuqaiq’s daily production lost, Aug 2021",
  "hero.fact2v": "~30%",
  "hero.fact2l": "of TEP removed by conventional pretreatment",
  "hero.fact3v": "Zero oxidant",
  "hero.fact3l": "lysing cells adds the foulant",
  "hero.figLabel": "Bloom response diagram",
  "hero.caption":
    "The bloom approaches the intake (left). BloomShield prices it, draws the clean depth, and sequences the plant’s own unit processes — while the oxidant stays where it is.",
  "hero.svg.surface": "SURFACE",
  "hero.svg.bloom": "HAB bloom · drifting in",
  "hero.svg.clean": "CLEAN LAYER · drawn",
  "hero.svg.cleanSub": "bloom stays out of the plant",
  "hero.svg.draw": "dispatch this draw, no more",
  "hero.svg.plant": "RO PLANT",
  "hero.svg.plantSub": "production retained",

  /* problem */
  "problem.eyebrow": "The problem",
  "problem.title": "The bloom doesn’t have to kill the membrane to cost you.",
  "problem.lede":
    "Bloom forecasts already exist and are free. What does not exist is the layer that answers the operator’s actual question during those days: what is this going to cost me, what do I do first — and did it work?",
  "problem.verifiedTag": "Verified, Aug 2021 — Saudi Red Sea",
  "problem.number": "~28%",
  "problem.numberUnit": "of Shuqaiq’s daily production lost",
  "problem.numberBody":
    "A bloom suspended the entire Shuqaiq RO production system; water pumped to the Asir and Jazan regions was cut 30%. The recorded cause was pretreatment clogging and unacceptable feedwater quality — not dead membranes.",
  "problem.p1.title": "Latency is the cost",
  "problem.p1.body":
    "Blooms outrun the pretreatment train. In August 2021 a bloom suspended the entire Shuqaiq RO production system on Saudi Arabia's Red Sea coast — ~28% of daily production lost.",
  "problem.p2.title": "TEP passes the pretreatment",
  "problem.p2.body":
    "At full scale, conventional pretreatment removes ~90% of chlorophyll and SDI — and only ~30% of TEP, the polysaccharide that actually fouls RO membranes.",
  "problem.p3.title": "Killing makes it worse",
  "problem.p3.body":
    "Oxidants and cavitation lyse cells and release more AOM — the industry's own guide states the released AOM matters more than the intact cells. We never select an oxidant.",
  "problem.p4.title": "The record is thin",
  "problem.p4.body":
    "Plants improvise under pressure and keep no comparable bloom-cost record. Nobody sells the number that would tell them what the next one is about to cost.",
  "problem.reframeTag": "THE REFRAME",
  "problem.reframe1": "Stop asking",
  "problem.reframeQ1": "“how do we remove the algae?”",
  "problem.reframe2": "Ask",
  "problem.reframeQ2": "“what will this bloom cost, and how do we respond before the train is swamped?”",
  "problem.reframe3":
    "Those two questions lead to different operating plans — and the second one is measurable.",

  /* system */
  "system.eyebrow": "The system",
  "system.title": "An intelligence layer, and the response it sequences.",
  "system.lede":
    "We do not build unit processes, and we do not treat m³/s of water. We build the layer that prices the bloom and decides the order of operations — then hands the plant a recommendation with its reasoning attached.",
  "system.layerA": "LAYER A",
  "system.layerAName": "Price & decide",
  "system.layerARole": "Software · the product",
  "system.a1": "Bloom signal → exposure index, with confidence",
  "system.a2": "Fouling-Cost Impact in riyals, per candidate response",
  "system.a3": "Recommended mode, dose and timing — with the reasoning shown",
  "system.a4": "Auditable event log → the post-event retrospective",
  "system.aOut": "Output: a decision and the evidence for it.",
  "system.sequences": "sequences",
  "system.layerB": "LAYER B",
  "system.layerBName": "Act",
  "system.layerBRole": "Existing plant kit · we sequence it",
  "system.b1": "Depth-selective draw, where the column stratifies",
  "system.b2": "Gentle coagulation + DAF — low shear, no oxidant",
  "system.b3": "UF with in-line coagulation as the polish step",
  "system.b4": "Controlled throttle as the last resort",
  "system.bOut": "Output: the plant’s own train, responding on time.",
  "system.menuEyebrow": "Layer B · the response menu",
  "system.menuTitle": "Four ways to answer a bloom — plus the one that makes it worse.",
  "system.lysis": "Lysis risk",
  "system.cost": "Cost",
  "system.notBuildTag": "WHAT WE DON’T BUILD",
  "system.notBuild1":
    "No hardware, no chambers, no chemicals of our own. Plant-scale physical treatment of bloom water was ruled out on throughput grounds and documented in the repo, and patented routes are deliberately avoided. Our contribution is the",
  "system.notBuildEm": "decision layer: the metric, the species-to-method selection and the record",
  "system.notBuild2": ".",

  /* responses (keyed by RESPONSES[].key) */
  "resp.conventional.name": "Conventional",
  "resp.conventional.tagline": "Kill the bloom",
  "resp.conventional.does":
    "Killing the algae bursts the cells and releases their algal organic matter — including the sticky TEP — straight into the feed. The IOC/UNESCO–IDA guide is explicit: “broken cells will release AOM, causing downstream fouling”, and the AOM matters more than the intact cells. It protects the intake while poisoning the membrane.",
  "resp.conventional.lysis": "High — by design",
  "resp.conventional.cost": "Low chemical · high membrane",

  "resp.intercept.name": "Intercept",
  "resp.intercept.tagline": "Subsurface intake + depth-selective draw",
  "resp.intercept.does":
    "A subsurface intake — well, beach-well or seabed gallery — acts as engineered pretreatment: it removes nearly all algae and more than 90% of bacteria, lowers SDI by 75–90%, and virtually eliminates the sticky biopolymers behind organic biofouling (Missimer et al. 2013). Depth-selective draw is the weak form: in well-mixed water it is void, and motile species move through the column.",
  "resp.intercept.lysis": "None",
  "resp.intercept.cost": "Low opex · well capex",

  "resp.capture.name": "Capture",
  "resp.capture.tagline": "Gentle coagulation + dissolved-air flotation",
  "resp.capture.does":
    "Coagulation clumps the cells and DAF lifts them out with a gentle, low-shear bubble field instead of an oxidant. DAF is the standard separation for algal-laden water, and Ghallilah (RAK) was designed with DAF for red tides. It removes cells and a useful share of the AOM without lysing anything.",
  "resp.capture.lysis": "None",
  "resp.capture.cost": "Moderate opex · DAF capex",

  "resp.media.name": "Media",
  "resp.media.tagline": "Dual-media / granular filtration",
  "resp.media.does":
    "Granular media filtration handles lighter blooms and is the documented polish behind DAF. It is protection, not a bloom solution: the industry guide notes cartridge and media stages will most likely foul during or after a bloom. Paired with coagulation it buys time for the rest of the train.",
  "resp.media.lysis": "None",
  "resp.media.cost": "Low opex · existing kit",

  "resp.polish.name": "Polish",
  "resp.polish.tagline": "Ultrafiltration with in-line coagulation",
  "resp.polish.does":
    "UF removes cells and particulates at high rejection, but at severe bloom it is not sustainable alone: a full-scale campaign collapsed at reduced flux until in-line coagulation at 0.5 mg/L Fe restored permeability. The point of the sequence is to have UF as the polish step, not the first line of defence.",
  "resp.polish.lysis": "Low — shear can damage cells",
  "resp.polish.cost": "Moderate opex · UF capex",

  "resp.pause.name": "Pause",
  "resp.pause.tagline": "Controlled throttle as the last resort",
  "resp.pause.does":
    "Reducing capacity or stopping the RO is the consented action when the front of the bloom cannot be held. It is the most expensive option and the one the industry already knows. A forecast exists so that this is a scheduled decision with a lead time, not a surprise at the intake.",
  "resp.pause.lysis": "None",
  "resp.pause.cost": "Highest — lost production",

  /* evidence */
  "evidence.eyebrow": "Evidence ledger",
  "evidence.title": "What we’re sure of — and what we’re not.",
  "evidence.lede":
    "Every claim on this site is graded A–X against a source, and the links that failed verification were retracted rather than reworded. Domain experts punish over-claiming harder than they reward ambition.",
  "evidence.verified": "Verified",
  "evidence.unproven": "Not proven — and that is the point",
  "evidence.forbidden": "Claims we are not allowed to make",
  "evidence.callout1": "Each of these is answered by",
  "evidence.calloutStrong": "one plant’s records",
  "evidence.callout2":
    "and a pre-registered test protocol — written before we see any data, so the result cannot be cherry-picked.",

  /* footer */
  "footer.eyebrow": "The ask",
  "footer.title": "One plant’s records turns this from a model into a product.",
  "footer.body":
    "Twelve to twenty-four months of production, dosing, CIP and turbidity records — under NDA, aggregated, nothing raw leaving the site. In return: a retrospective on what the last bloom actually cost, free, with our assumptions on page one.",
  "footer.cta": "See the number",
  "footer.note": "v4 · Miyahthon 3 · Jeddah, Dec 2026 — all demo figures simulated and labelled.",
  /* demo + fci */
  "demo.eyebrow": "Live demo",
  "demo.title": "Pick a bloom. Pick a response. See the membrane.",
  "demo.lede":
    "A bloom develops on the left. Choose how the plant answers it, and watch the TEP load that reaches the membrane — and the production you keep. All values are modelled.",
  "demo.step1": "1 · Bloom conditions",
  "demo.step2": "2 · Response",
  "demo.step3": "3 · Outcome",
  "demo.bloomConditions": "Bloom conditions",
  "demo.response": "Response",
  "demo.intakeRisk": "Intake risk",
  "demo.recommend": "System recommendation:",
  "demo.tepOut": "TEP reaching membrane",
  "demo.prodOut": "Production kept",
  "demo.lysis1": "Lysis:",
  "demo.lysis2": ". The shared rule — never add lysis — is what keeps the first bar low.",
  "demo.verdictNaive": "This is what most plants do today — and exactly why the membrane fouls.",
  "demo.verdictMatch": "This matches the system's recommendation for the current conditions.",
  "demo.verdictOther": "A valid choice — but not what the system would recommend right now.",
  "demo.disclaimer":
    "Illustration only. Figures are modelled targets pending one plant’s real bloom and membrane records.",

  "fci.eyebrow": "The number",
  "fci.title": "Fouling-Cost Impact — the metric nobody sells.",
  "fci.lede":
    "Every incumbent sells “we removed X% of algae”. Nobody sells what a bloom is about to cost this plant, which response is cheapest, and whether the choice worked afterwards. That is the product — and the numbers below are simulated, which we label rather than hide.",
  "fci.exampleTag": "Worked example · 10-day moderate event",
  "fci.simulated": "SIMULATED · literature defaults",
  "fci.plantTag": "reference plant 100,000 m³/d",
  "fci.attributed": "FCI attributed to the bloom",
  "fci.claimLabel": "Claim discipline:",
  "fci.claimBody":
    "the model can show a large modelled difference between reacting at WATCH and reacting at CRITICAL. We do not pitch it. We claim only what a plant’s own records later confirm — which is why the first deliverable is a free retrospective on their history, not a savings promise.",
  "fci.controllerEyebrow": "The controller · advisory in v4",
  "fci.guardrailLabel": "Guardrail G-a:",
  "fci.guardrailBody":
    "there is no branch that raises oxidant dose to lyse cells. The only path to more oxidant is a human-approved deviation, logged as an override. A controller that can add oxidant is a controller that can add the foulant.",
  "fci.transitions":
    "Transitions need persistence — 6 h to advance, 24 h to retreat — so a drifting bloom produces fewer, better-timed actions instead of reactive churn.",
  "fci.correctionsTitle": "Corrections we made getting here (v3 → v4)",
  "fci.retractions":
    "We keep the retractions on the site on purpose. A team that cites a number which is not in its own reference loses a domain judge’s trust on the spot.",
  "fci.stripStrong": "BloomShield v4",
  "fci.stripTag": "demo numbers simulated",
  "fci.stripBody":
    "The cockpit below sequences the response. The fouling-cost number lives on the landing page.",
  "fci.stripLink": "See the FCI model",
  "conf.High": "High",
  "conf.Medium": "Medium",
  "conf.Low": "Low",

  "scen.calm.label": "Calm",
  "scen.calm.note": "No bloom signal. Clean column; normal operations.",
  "scen.watch.label": "Watch",
  "scen.watch.note":
    "Satellite anomaly + rising chlorophyll. Pre-position now — response latency is the cost driver.",
  "scen.warning.label": "Warning",
  "scen.warning.note": "Bloom confirmed offshore, drifting toward the intake.",
  "scen.critical.label": "Critical",
  "scen.critical.note":
    "Dense bloom at the intake. High TEP load in the feed; pretreatment is the constraint.",
  "fci.term.0.name": "Production loss",
  "fci.term.0.basis": "6 days at 25% capacity reduction × 2.5 SAR/m³",
  "fci.term.1.name": "Extra coagulant",
  "fci.term.1.basis": "10 mg/L extra over 10 days",
  "fci.term.2.name": "Extra other chemicals",
  "fci.term.2.basis": "plant log assumption",
  "fci.term.3.name": "CIP events",
  "fci.term.3.basis": "3 extra CIPs × (chemicals + 6 h offline)",
  "fci.term.4.name": "Energy penalty",
  "fci.term.4.basis": "+3% specific energy over 10 days",
  "fci.term.5.name": "Membrane amortisation",
  "fci.term.5.basis": "3 CIPs × 1.25% of element-set value — weakest assumption",
  "ctl.idle.posture": "Baseline operation",
  "ctl.idle.detail": "No bloom signal. Nothing changes.",
  "ctl.monitor.posture": "Verify the signal",
  "ctl.monitor.detail":
    "Satellite anomaly without plant confirmation — increase surrogate sampling, confirm with the plant's own observations.",
  "ctl.watch.posture": "Pre-position",
  "ctl.watch.detail":
    "Confirm stratification; prepare coagulant; bias the draw depth if a clean layer exists. This is the state that removes response latency.",
  "ctl.warning.posture": "Capture",
  "ctl.warning.detail": "Gentle coagulation + DAF, low shear, oxidant flat. Cells and particulate TEP out.",
  "ctl.critical.posture": "Capture + polish",
  "ctl.critical.detail":
    "Add UF with in-line coagulation; consider controlled throttle. Coagulant stays inside the plant's design range.",
  "ctl.throttle.posture": "Protect quality",
  "ctl.throttle.detail":
    "Reduce or pause intake; the FCI panel prices the production loss against the risk of breakthrough.",
  "corr.0.claim": "v3 pitched membrane replacement as the flagship cost.",
  "corr.0.correction":
    "Demoted. In the best-documented 2026 event the feared membrane deterioration never materialised — the loss was uptime, chemicals and pretreatment overload.",
  "corr.1.claim": "v3 cited a 0.4–0.8 mg Fe/L coagulation dose.",
  "corr.1.correction":
    "Retracted. The verified Evides figure is unstable buffer-tank dosing at 1–4 mg Fe/L, fixed by moving coagulation in-line.",
  "corr.2.claim": "v3 quoted a 45–60% forecast skill figure.",
  "corr.2.correction":
    "Retracted — the number is not in the cited paper, which concerns a freshwater lake. We now state forecast skill qualitatively and sell the cost layer instead.",
  "footer.links": "Problem|System|Number|Evidence",
};

export type Dict = typeof en;

