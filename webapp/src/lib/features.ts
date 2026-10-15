import { MODEL } from "./model";

export type Day = { date: string; chl: number | null; temp: number | null };

const M = MODEL.labels as {
  p90_by_month: Record<string, number>;
  mean_by_month: Record<string, number>;
  std_by_month: Record<string, number>;
};

function monthOf(dateISO: string) {
  return String(new Date(dateISO + "T00:00:00Z").getUTCMonth() + 1);
}
function p90For(dateISO: string) { return Number(M.p90_by_month[monthOf(dateISO)] ?? 3.3); }
function meanFor(dateISO: string) { return Number(M.mean_by_month[monthOf(dateISO)] ?? 1.2); }
function stdFor(dateISO: string) { return Number(M.std_by_month[monthOf(dateISO)] ?? 1.5); }

function shift(series: number[], k: number): number[] {
  return series.map((_, i) => (i - k >= 0 ? series[i - k] : NaN));
}
function rollMean(series: number[], w: number): number[] {
  return series.map((_, i) => {
    const win = series.slice(Math.max(0, i - w + 1), i + 1).filter((v) => !Number.isNaN(v));
    return win.length ? win.reduce((a, b) => a + b, 0) / win.length : NaN;
  });
}
function rollMax(series: number[], w: number): number[] {
  return series.map((_, i) => {
    const win = series.slice(Math.max(0, i - w + 1), i + 1).filter((v) => !Number.isNaN(v));
    return win.length ? Math.max(...win) : NaN;
  });
}
function diff(series: number[], k: number): number[] {
  return series.map((v, i) => (i - k >= 0 ? v - series[i - k] : NaN));
}

/** Build the model feature vector for the LAST day of the series (mirrors the Python pipeline exactly). */
export function featuresForLastDay(days: Day[]): { x: number[]; date: string; rows: number[][] ; dates: string[] } {
  const chl = days.map((d) => (d.chl === null ? NaN : d.chl));
  const temp = days.map((d) => (d.temp === null ? NaN : d.temp));
  const N = days.length;

  const lagK: Record<number, number[]> = {};
  for (const k of [1, 2, 3, 5, 7, 14, 30, 60]) lagK[k] = shift(chl, k);
  const rm: Record<number, number[]> = {}, rx: Record<number, number[]> = {};
  for (const w of [7, 30, 90]) { rm[w] = rollMean(chl, w); rx[w] = rollMax(chl, w); }
  const ratio7 = chl.map((v, i) => v / rm[30][i]);
  const slope7 = diff(chl, 7).map((v) => v / 7);
  const slope14 = diff(chl, 14).map((v) => v / 14);
  const tempLag1 = shift(temp, 1);
  const tempDrop7 = diff(temp, 7);

  const rows: number[][] = [];
  const dates: string[] = [];
  for (let i = 0; i < N; i++) {
    const d = days[i].date;
    const p90 = p90For(d), mu = meanFor(d), sd = stdFor(d);
    const dt = new Date(d + "T00:00:00Z");
    const doy = Math.floor((dt.getTime() - Date.UTC(dt.getUTCFullYear(), 0, 1)) / 86400000) + 1;
    const mu_num = mu;
    const row = [
      lagK[1][i], lagK[2][i], lagK[3][i], lagK[5][i], lagK[7][i], lagK[14][i], lagK[30][i], lagK[60][i],
      rm[7][i], rm[30][i], rm[90][i],
      rx[7][i], rx[30][i], rx[90][i],
      ratio7[i], slope7[i], slope14[i],
      tempLag1[i], tempDrop7[i],
      (chl[i] - mu_num) / sd,
      Math.sin((2 * Math.PI * (doy % 365)) / 365),
      Math.cos((2 * Math.PI * (doy % 365)) / 365),
      chl[i] - p90,
      chl[i] / p90,
    ];
    rows.push(row);
    dates.push(d);
  }
  return { x: rows[N - 1], date: days[N - 1].date, rows, dates };
}

export function p90ForDate(dateISO: string) { return p90For(dateISO); }