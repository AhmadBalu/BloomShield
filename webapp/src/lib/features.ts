import { MODEL } from "./model";

export type Day = { date: string; chl: number | null; temp: number | null };

/* Feature builder — MUST mirror machine learning/bloom-onset-poc/train_champion.py.
   Feature order is the one stored in model.json (`features`), and the semantics are:

     lags 1..60                  value k days ago
     mean/max 7,30,90            rolling window LAGGED by one day (only information up to
                                 yesterday may be used), and NaN until the window is full
                                 — pandas rolling() defaults to min_periods=window
     ratio7                      lag1 / (30-day lagged mean + 0.1)
     slope7 / slope14            difference over 7 / 14 days, not a per-day rate
     temp, temp_drop7            lagged temperature and its 7-day drop
     doy_sin / doy_cos           day-of-year over 365.25
     bloom_margin                today's chl minus this month's pooled seasonal p90

   The previous version of this file drifted from the research recipe (windows included
   the current day, slopes were rates, and it built chol_z/ratio_p90, which the model
   never used), which is why the panel's numbers disagreed with the documented ones. */

const LABELS = MODEL.labels as { p90_by_month: Record<string, number> };
const LAGS = [1, 2, 3, 5, 7, 14, 30, 60];
const WINDOWS = [7, 30, 90];

function monthOf(dateISO: string) {
  return String(new Date(dateISO + "T00:00:00Z").getUTCMonth() + 1);
}
function p90For(dateISO: string) {
  const v = LABELS.p90_by_month[monthOf(dateISO)];
  return v === undefined ? NaN : Number(v);
}

function shift(series: number[], k: number): number[] {
  return series.map((_, i) => (i - k >= 0 ? series[i - k] : NaN));
}

/** Rolling mean/max over the window (i-w+1 .. i), then shifted back by `lag` days. */
function rollLagged(series: number[], w: number, agg: "mean" | "max", lag = 1): number[] {
  return series.map((_, i) => {
    const end = i - lag;
    if (end - w + 1 < 0) return NaN;
    const win: number[] = [];
    for (let k = end - w + 1; k <= end; k++) {
      const v = series[k];
      if (v === v) win.push(v);
    }
    if (win.length < w) return NaN; // pandas min_periods = window
    return agg === "mean" ? win.reduce((a, b) => a + b, 0) / win.length : Math.max(...win);
  });
}

/** Build the feature matrix for the whole series (the last row is used for live scoring). */
export function featuresForLastDay(days: Day[]): { x: number[]; date: string; rows: number[][]; dates: string[] } {
  const chl = days.map((d) => (d.chl === null ? NaN : d.chl));
  const temp = days.map((d) => (d.temp === null ? NaN : d.temp));
  const N = days.length;

  const lagK: Record<number, number[]> = {};
  for (const k of LAGS) lagK[k] = shift(chl, k);

  const meanW: Record<number, number[]> = {};
  const maxW: Record<number, number[]> = {};
  for (const w of WINDOWS) {
    meanW[w] = rollLagged(chl, w, "mean");
    maxW[w] = rollLagged(chl, w, "max");
  }
  const mean30Lagged = meanW[30];

  const rows: number[][] = [];
  const dates: string[] = [];
  for (let i = 0; i < N; i++) {
    const d = days[i].date;
    const prev = i - 1 >= 0 ? chl[i - 1] : NaN;
    const ratio7 = prev === prev && mean30Lagged[i] === mean30Lagged[i] ? prev / (mean30Lagged[i] + 0.1) : NaN;
    const slope7 = i - 8 >= 0 ? chl[i - 1] - chl[i - 8] : NaN;
    const slope14 = i - 15 >= 0 ? chl[i - 1] - chl[i - 15] : NaN;
    const tempLag1 = i - 1 >= 0 ? temp[i - 1] : NaN;
    const tempDrop7 = i - 8 >= 0 ? temp[i - 1] - temp[i - 8] : NaN;

    const dt = new Date(d + "T00:00:00Z");
    const doy = Math.floor((dt.getTime() - Date.UTC(dt.getUTCFullYear(), 0, 1)) / 86400000) + 1;

    rows.push([
      lagK[1][i], lagK[2][i], lagK[3][i], lagK[5][i], lagK[7][i], lagK[14][i], lagK[30][i], lagK[60][i],
      meanW[7][i], meanW[30][i], meanW[90][i],
      maxW[7][i], maxW[30][i], maxW[90][i],
      ratio7, slope7, slope14,
      tempLag1, tempDrop7,
      Math.sin((2 * Math.PI * doy) / 365.25),
      Math.cos((2 * Math.PI * doy) / 365.25),
      chl[i] - p90For(d),
    ]);
    dates.push(d);
  }
  return { x: rows[N - 1], date: days[N - 1].date, rows, dates };
}

export function p90ForDate(dateISO: string) { return p90For(dateISO); }
