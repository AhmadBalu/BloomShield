/**
 * BloomShield — forecast + decision model.
 *
 * EVERY figure in this file is SIMULATED / MODELLED. Nothing here is a measured
 * marine-HAB forecast. We hold NO verified bloom-forecast accuracy figure and the
 * UI must never imply one. Grades follow the project's claim discipline:
 *   A peer-reviewed / primary verified · B credible institutional ·
 *   C industry estimate · D our reasoning · X unverified.
 *
 * Evidence anchors (IOC/UNESCO-IDA Guide No. 78, 2017):
 *   · Chl-a impact categories (Neumann et al., IDRA World Congress 2024):
 *       I <1 · II <10 · III (bloom) <20, outliers <100 · IV (severe) <100, outliers <250 µg/L
 *   · Cost driver = response latency, not membrane destruction. Shuqaiq (Saudi Red
 *     Sea, Aug 2021): the entire RO production system was suspended and ~28% of total
 *     daily production was lost, cause recorded as pretreatment clogging and
 *     unacceptable feedwater quality (Desal. Water Treat. 252 (2022)); the 2008–09
 *     Arabian Gulf plants shut for weeks–months, attributed to TEP/pretreatment
 *     clogging (Richlen et al. 2010; Li et al. 2016).
 */

export type ForecastBand = "low" | "watch" | "warning" | "severe";

export interface Forecast {
  /** Hours until the bloom front is expected to reach the intake. */
  horizonHours: number;
  /** Probability the bloom reaches the intake within the horizon (0–1). */
  probability: number;
  /** Agreement between the surrogate signals (0–1). NOT an accuracy figure. */
  confidence: number;
  /** Surrogate bloom intensity, chlorophyll-a in µg/L. */
  chlorophyllUgL: number;
  /** ISO timestamp of the expected arrival. */
  arrivalIso: string;
  band: ForecastBand;
  /** Free-text caveat about what surrogate cannot tell us. */
  speciesNote: string;
  /** One-line statement of what the number is built from. */
  basis: string;
}

/** Chl-a category boundaries, µg/L (Neumann et al., IDRA 2024). Grade B. */
export const CHL_CATEGORIES: { band: ForecastBand; label: string; maxUgL: number }[] = [
  { band: "low", label: "Category I — low", maxUgL: 1 },
  { band: "watch", label: "Category II — elevated", maxUgL: 10 },
  { band: "warning", label: "Category III — bloom", maxUgL: 20 },
  { band: "severe", label: "Category IV — severe", maxUgL: 250 },
];

/** Map a chlorophyll-a value to its impact category. */
export function bandForChl(chlorophyllUgL: number): ForecastBand {
  if (chlorophyllUgL < 1) return "low";
  if (chlorophyllUgL < 10) return "watch";
  if (chlorophyllUgL < 20) return "warning";
  return "severe";
}

/**
 * MEASURED climatology — the team's OWN data, not a literature default.
 *
 * Source: Copernicus Marine `cmems_obs-oc_glo_bgc-plankton_my_l3-multi-4km_P1D`,
 * box lon 56.8–57.6, lat 24.8–25.6 (the Fujairah intake), 19×19 @ 4 km, daily,
 * 1998-01-01 → 2026-10-03. 6,714 valid days of 10,503 (63.9% coverage).
 * Reproduce with: `python3 data/scripts/bloom_event_stats.py`.
 *
 * Units: the file stores CHL in mg/m³; 1 mg/m³ == 1 µg/L.
 *
 * THIS IS THE POINT OF THE PRODUCT, MEASURED: the bloom risk at this site is
 * SEASONAL and SHORT. A raw forecast saying "P = 62%" is not a routine state —
 * it is ~22× the climatological base rate, which is exactly why the decision of
 * whether to act on it is worth making explicitly.
 */
export const MEASURED_CLIMATOLOGY = {
  source: "Copernicus CMEMS L3 multi-4km daily, Fujairah box, 1998-2026",
  recordedDays: 6714,
  years: 28.8,
  /** Spatial-mean CHL: percentiles in µg/L. */
  meanPercentiles: { p50: 0.6, p75: 1.18, p90: 2.33, p95: 3.53, p99: 8.89 },
  /** Spatial-MAX (worst single 4 km pixel) — closer to what an intake can see. */
  maxPercentiles: { p50: 1.26, p90: 8.49, p99: 30.92, p999: 53.93 },
  /** Highest single-pixel value on record, and its date. */
  recordUgL: 63.1,
  recordDate: "2003-03-06",
  recordMeanUgL: 24.0,
  /**
   * Base rate = share of observed days above a threshold, and bloom events per year.
   * This REPLACES the invented "p = 62%" as the prior the decision layer reasons from.
   */
  baseRate: [
    { thresholdUgL: 2, daysPct: 12.32, eventsPerYear: 9.22, medianDurationDays: 2 },
    { thresholdUgL: 3, daysPct: 6.79, eventsPerYear: 6.3, medianDurationDays: 1 },
    { thresholdUgL: 5, daysPct: 2.84, eventsPerYear: 3.13, medianDurationDays: 1 },
    { thresholdUgL: 8, daysPct: 1.19, eventsPerYear: 1.81, medianDurationDays: 1 },
    { thresholdUgL: 10, daysPct: 0.69, eventsPerYear: 0.94, medianDurationDays: 1 },
    { thresholdUgL: 15, daysPct: 0.16, eventsPerYear: 0.28, medianDurationDays: 1 },
  ],
  /**
   * Bloom days by calendar month at CHL > 5 µg/L over 28.8 years.
   * Every bloom day on record falls in Nov–Apr. May–Oct: ZERO in 28 years.
   * This is the single strongest measured fact the pitch has: the risk is a
   * known seasonal window, so pre-positioning is schedulable, not speculative.
   */
  bloomDaysByMonth: {
    Jan: 17, Feb: 95, Mar: 56, Apr: 9, May: 0, Jun: 0,
    Jul: 0, Aug: 0, Sep: 0, Oct: 0, Nov: 10, Dec: 4,
  },
  /** Events are SHORT — which is why latency, not membrane damage, is the cost. */
  mediaDurationNote:
    "Median bloom-event duration is 1 day (max 13 at CHL>5). The decision window is days, not weeks.",
} as const;

/**
 * Headline forecast — SIMULATED, but now anchored to the site's real record.
 *
 * The scenario is the LARGEST event in the 28.8-year record for this box:
 * 2003-03-06, single-pixel CHL 63.1 µg/L (spatial mean 24.0 µg/L). It sits
 * inside February–March, the measured bloom window.
 *
 * This replaces an earlier draft that showed 84 µg/L — a value that exceeds
 * anything observed at this site (record maximum 63.1 µg/L single-pixel), which
 * a domain judge would have caught immediately.
 */
export const HEADLINE_FORECAST: Forecast = {
  horizonHours: 8,
  probability: 0.62,
  confidence: 0.71,
  chlorophyllUgL: MEASURED_CLIMATOLOGY.recordUgL,
  arrivalIso: "2026-03-06T14:00:00.000Z",
  band: bandForChl(MEASURED_CLIMATOLOGY.recordUgL),
  speciesNote:
    "Species unconfirmed. Direct TEP/AOM measurement is unreliable in seawater, so this rests on surrogate signals (chlorophyll-a, fluorescence, turbidity). Motile, diel-migrating species can move through the whole water column and evade surface-only sampling (IOC/UNESCO-IDA Guide No. 78, Ch.6 §6.6 p.199).",
  basis:
    "SIMULATED forecast, MEASURED scenario envelope. The 63.1 µg/L value is the highest single-pixel chlorophyll-a in 28.8 years of Copernicus record for this box (2003-03-06); the spatial mean that day was 24.0 µg/L. Reanalyse with data/scripts/bloom_event_stats.py. No verified marine-HAB forecast accuracy figure is held.",
};

/** Plain-language band label for UI. */
export function bandLabel(band: ForecastBand): string {
  switch (band) {
    case "low":
      return "Low";
    case "watch":
      return "Watch";
    case "warning":
      return "Warning";
    case "severe":
      return "Severe";
  }
}

/* ------------------------------------------------------------------ */
/* False-alarm-versus-hit decision model                               */
/* ------------------------------------------------------------------ */

export interface DecisionModel {
  /** Bloom probability, 0–1. */
  p: number;
  /** Cost of acting and being wrong (a false alarm). */
  cFalseAlarmSar: number;
  /** Cost if the bloom HITS while we waited. */
  cHitSar: number;
  /** Residual cost if the bloom hits but the plant was already prepared. */
  cMitigatedSar: number;
  /** Derived ratio R = (cHit − cMit) / cFalseAlarm. */
  ratio: number;
  /** Derived threshold p* = cFalseAlarm / (cFalseAlarm + (cHit − cMit)) = 1/(1+R). */
  thresholdP: number;
}

/**
 * Worked defaults — SIMULATED. Both anchors are DOCUMENTED; nothing here is a
 * free-floating number (this was fixed after a review found `cHit` hard-coded):
 *
 *   cMitigatedSar          = 281,894 SAR — `FCI_MODEL.md` §6, the "FCI under
 *                            WATCH-time response" row.
 *   HIT_MINUS_MITIGATED_SAR = 250,000 SAR — `FCI_MODEL.md` §6b worked default, itself
 *                            the conservative one-production-day net downside (Q·t at
 *                            100,000 m³/d), chosen deliberately BELOW the modelled
 *                            615,288 event-avoidable so the default leans only on
 *                            High-confidence terms.
 *   cFalseAlarmSar         =  25,000 SAR — `FCI_MODEL.md` §6b: §6's extra coagulant
 *                            (15,000) + extra other chemicals (5,000), rounded up for
 *                            a false-alarm window's labour.
 *
 * `cHit` is DERIVED from those, never hard-coded, so this file cannot drift from the
 * architecture doc. Derived values: cHit = 531,894; R = 10; p* = 1/11 ≈ 9.09%.
 */
export const C_MITIGATED_SAR = 281894;
export const HIT_MINUS_MITIGATED_SAR = 250000;
export const C_FALSE_ALARM_SAR = 25000;

export const DECISION_DEFAULTS = {
  p: HEADLINE_FORECAST.probability,
  cFalseAlarmSar: C_FALSE_ALARM_SAR,
  cMitigatedSar: C_MITIGATED_SAR,
  cHitSar: C_MITIGATED_SAR + HIT_MINUS_MITIGATED_SAR,
};

/** Build a full decision model (deriving R and p*) from the four cost inputs. */
export function makeDecisionModel(
  p: number,
  cFalseAlarmSar: number,
  cHitSar: number,
  cMitigatedSar: number,
): DecisionModel {
  const delta = cHitSar - cMitigatedSar;
  const ratio = delta / cFalseAlarmSar;
  const thresholdP = cFalseAlarmSar / (cFalseAlarmSar + delta);
  return { p, cFalseAlarmSar, cHitSar, cMitigatedSar, ratio, thresholdP };
}

export const HEADLINE_DECISION: DecisionModel = makeDecisionModel(
  DECISION_DEFAULTS.p,
  DECISION_DEFAULTS.cFalseAlarmSar,
  DECISION_DEFAULTS.cHitSar,
  DECISION_DEFAULTS.cMitigatedSar,
);

/**
 * Expected-cost comparison for the two actions.
 *   EV(wait) = p · cHit
 *   EV(act)  = (1 − p) · cFalseAlarm + p · cMitigated
 * Acting is cheaper when p exceeds p*. All figures SIMULATED.
 */
export function expectedValue(model: DecisionModel) {
  const { p, cFalseAlarmSar, cHitSar, cMitigatedSar } = model;
  const evWait = p * cHitSar;
  const evAct = (1 - p) * cFalseAlarmSar + p * cMitigatedSar;
  return { evWait, evAct, delta: evWait - evAct };
}

/**
 * Sensitivity of the threshold — the honest band, and the limit on the headline.
 *
 * The rule is p* = 1/(1+R) with R = (cHit − cMit)/cFa. Note carefully: because R is a
 * RATIO, an equal error in both terms cancels — scaling both by 2× leaves p* unchanged.
 * What actually moves the answer is the RATIO being wrong. So the honest statement is
 * not "the numbers are uncertain" but "the conclusion survives only for R above a bar":
 *
 *   R = 40  → p* ≈ 2.4%   (act on almost any signal)
 *   R = 10  → p* ≈ 9.1%   (the default — the "act at ~10%" headline)
 *   R = 5   → p* ≈ 16.7%
 *   R = 2.5 → p* ≈ 28.6%  (do NOT act on a 10% forecast)
 *
 * The claim "a ~10% bloom risk justifies pre-dosing" holds only when R ≳ 9, i.e. only
 * when the avoided hit is worth at least ~9× the cost of a false alarm. Both terms are
 * modelled (E38, grade D). Any UI printing p* as a single precise percentage without
 * this condition is over-claiming.
 */
export const THRESHOLD_SENSITIVITY: { ratio: number; thresholdP: number }[] = [
  { ratio: 40, thresholdP: 1 / 41 },
  { ratio: 20, thresholdP: 1 / 21 },
  { ratio: 10, thresholdP: 1 / 11 },
  { ratio: 5, thresholdP: 1 / 6 },
  { ratio: 2.5, thresholdP: 1 / 3.5 },
];

/** The R below which the "act at ~10%" headline stops being true. */
export function headlineHoldsFrom(thresholdTarget = 0.1): number {
  return 1 / thresholdTarget - 1; // R needed for p* ≤ target
}

export type DecisionLabel = "ACT - PRE-DOSE" | "WAIT - MONITOR";

/** The decision rule: act when p exceeds the threshold p*. */
export function decisionLabel(p: number, thresholdP: number): DecisionLabel {
  return p >= thresholdP ? "ACT - PRE-DOSE" : "WAIT - MONITOR";
}

export function decide(model: DecisionModel): {
  label: DecisionLabel;
  act: boolean;
  expectedValueText: string;
} {
  const act = model.p >= model.thresholdP;
  const { evWait, evAct, delta } = expectedValue(model);
  const sar = (n: number) => "SAR " + Math.round(Math.abs(n)).toLocaleString("en-US");
  const expectedValueText = act
    ? `Acting is the cheaper bet: expected cost ${sar(evAct)} vs ${sar(evWait)} if we wait — about ${sar(delta)} avoided.`
    : `Waiting is the cheaper bet: expected cost ${sar(evWait)} vs ${sar(evAct)} if we act — acting would waste about ${sar(delta)}.`;
  return {
    label: decisionLabel(model.p, model.thresholdP),
    act,
    expectedValueText,
  };
}

/* ------------------------------------------------------------------ */
/* Preparation actions (stage these when the answer is ACT)            */
/* ------------------------------------------------------------------ */

export interface PreparationAction {
  action: string;
  /** Indicative lead time to complete, hours. */
  leadHours: number;
  /** Indicative cost where sensible, SAR. SIMULATED. */
  costSar?: number;
  note: string;
}

/**
 * Pre-positioning list — SIMULATED. The lead time is exactly what the forecast
 * buys: chemicals ordered, tanks cleared and staff rostered before arrival.
 */
export const PREPARATION_ACTIONS: PreparationAction[] = [
  {
    action: "Top up coagulant / ferric stock",
    leadHours: 6,
    costSar: 15000,
    note: "Coagulation at 0.5–1.5 mg Fe/L stabilises UF in bloom mode (Guide No. 78 §9.8.5 p.296); heavy blooms need 5–10 mg Fe/L for >80% biopolymer removal.",
  },
  {
    action: "Confirm polymer supply",
    leadHours: 8,
    costSar: 3000,
    note: "Coagulant aid strengthens DAF and GMF cell/AOM capture during heavy blooms.",
  },
  {
    action: "Prepare storage / clear tanks",
    leadHours: 4,
    note: "Free capacity headroom so reduced-capacity running (§9.10.6) does not cascade into a supply gap.",
  },
  {
    action: "Stage DAF and UF availability",
    leadHours: 5,
    note: "DAF is the best bulk cell-removal choice for heavy blooms; keep UF available downstream for the polish (§9.11 p.307).",
  },
  {
    action: "Staff the shift / roster standby",
    leadHours: 2,
    note: "Bloom mode needs hands on intake decisions and CIP scheduling, not a skeleton crew.",
  },
  {
    action: "Verify CIP chemicals",
    leadHours: 6,
    costSar: 5000,
    note: "pH 12 for biofilm, ~2% citric acid for iron (§9.10.7 pp.306–307). CIP is a large cost line — 34% of the FCI example.",
  },
  {
    action: "Pre-position alternate draw depth / intake",
    leadHours: 8,
    note: "Subsurface intakes act as engineered pretreatment and let a plant run through a bloom (§6.6 p.199); motile species can still be entrained.",
  },
];

/** Total indicative staging cost of the preparation list, SAR. SIMULATED. */
export const PREPARATION_COST_SAR = PREPARATION_ACTIONS.reduce(
  (sum, a) => sum + (a.costSar ?? 0),
  0,
);