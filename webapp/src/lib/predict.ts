import { MODEL } from "./model";
import { featuresForLastDay, p90ForDate, type Day } from "./features";
import { impute, onsetProbability, severityPeak } from "./model";

export type Tier = "QUIET" | "WATCH" | "PREPARE" | "ACT";

export type Prediction = {
  date: string;
  probability: number;
  severityPeak: number;          // predicted max chl next 10 d (ug/L)
  tier: Tier;
  cusum: number;
  p90Today: number;
  chlToday: number | null;
  tempToday: number | null;
  lastReading: { date: string; chl: number | null; temp: number | null } | null;
  history: { date: string; chl: number | null; prob: number }[];
  watchDays: number;             // how many of last 7 days above watch
  staleDays: number | null;      // days since the most recent pier reading (feed freshness)
};

const TH = MODEL.thresholds;

/** CUSUM over the probability stream (drift 0.5, h 1.75, reset at 0) */
function cusum(probs: number[]): number[] {
  const pNull = Math.max(TH.p_null, 1e-4);
  let s = 0;
  return probs.map((p) => {
    const llr = Math.log(Math.max(Math.min(p, 0.999), 1e-4)) - Math.log(pNull);
    s = Math.max(0, s + llr - TH.act_cusum_drift);
    return s;
  });
}

export function predict(days: Day[]): Prediction {
  const { rows, dates } = featuresForLastDay(days);
  const probs: number[] = [];
  const sevs: number[] = [];
  for (const row of rows) {
    const x = impute(row);
    probs.push(onsetProbability(x));
    sevs.push(severityPeak(x));
  }
  const S = cusum(probs);
  const last = days.length - 1;
  const prob = probs[last];
  const sev = sevs[last];
  const c = S[last];

  let tier: Tier = "QUIET";
  if (prob > TH.watch) {
    tier = sev >= TH.prepare_severity_peak ? "PREPARE" : "WATCH";
  }
  if (c > TH.act_cusum_h) tier = "ACT";

  const history = dates.map((d, i) => ({ date: d, chl: days[i].chl, prob: probs[i] })).slice(-90);

  // most recent day with an actual chlorophyll reading (today's file is often incomplete)
  let lastReading: { date: string; chl: number | null; temp: number | null } | null = null;
  for (let i = days.length - 1; i >= 0; i--) {
    if (days[i].chl !== null) { lastReading = days[i]; break; }
  }

  return {
    date: dates[last],
    lastReading,
    probability: prob,
    severityPeak: sev,
    tier,
    cusum: c,
    p90Today: p90ForDate(dates[last]),
    chlToday: days[last].chl,
    tempToday: days[last].temp,
    history,
    watchDays: probs.slice(-7).filter((p) => p > TH.watch).length,
    staleDays: lastReading
      ? Math.round((Date.parse(days[last].date) - Date.parse(lastReading.date)) / 86400000)
      : null,
  };
}

export function tierMessage(tier: Tier, sev: number): { headline: string; body: string; color: string } {
  switch (tier) {
    case "ACT":
      return {
        headline: "ACT NOW",
        body: `Conditions have crossed the action threshold. Predicted peak ${sev.toFixed(0)} µg/L within ~10 days. In blind testing 73% of dispatch episodes preceded a bloom (8 of 11) and gave 2–6 days of lead on the largest events.`,
        color: "#c0392b",
      };
    case "PREPARE":
      return {
        headline: "PREPARE — elevated severity profile",
        body: `A bloom is building and this profile has historically developed into a major event. Predicted peak ${sev.toFixed(0)} µg/L. Begin pretreatment checks and confirm chemical stock.`,
        color: "#e67e22",
      };
    case "WATCH":
      return {
        headline: "WATCH — conditions building",
        body: `Bloom conditions are developing within the 7-day window. Predicted peak ${sev.toFixed(0)} µg/L — not a major profile. Monitor; no action needed yet. In two years of blind testing the watch tier covered every bloom period (11/11); 6 of the 8 majors had a 7–12-day warning lead (7 of 8 with the ramp tier), and one sudden-onset event had no lead.`,
        color: "#f1c40f",
      };
    default:
      return {
        headline: "NORMAL",
        body: "No bloom signal in the forecast window. Routine monitoring.",
        color: "#27ae60",
      };
  }
}