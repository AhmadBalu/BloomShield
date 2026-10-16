import modelJson from "../../public/model.json";

/* The exported champion — parity with the Python model
   (machine learning/bloom-onset-poc/train_champion.py) is verified to machine
   precision on the frozen holdout (max |diff| 3.5e-18). Two things are easy to
   get wrong here and both were wrong before:

   1. HistGradientBoosting compares BINNED feature indices, not raw values. We bin
      with the exported edges using the sklearn rule
      np.searchsorted(edges, value, side="left"); missing values get the model's
      own missing bin. Comparing raw values against a raw threshold is only
      approximately equivalent and diverges whenever two values share a bin.
   2. Missing values are routed per node (`m` = missing_go_to_left), not always left.
*/

export type Tree = { f: number[]; bt: number[]; l: number[]; r: number[]; v: number[]; m: number[] };
export type TreeEnsemble = { trees: Tree[]; lr: number; init: number; n_estimators?: number };
export type WebModel = typeof modelJson;

export const MODEL: WebModel = modelJson as WebModel;

const MISSING_BIN: number = (MODEL as unknown as { missing_bin?: number }).missing_bin ?? 255;
const BINS: number[][] = (MODEL as unknown as { bins: number[][] }).bins;

function binIndex(j: number, value: number): number {
  if (value !== value) return MISSING_BIN;
  const edges = BINS[j];
  let lo = 0, hi = edges.length;            // searchsorted(edges, value, side="left")
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (edges[mid] < value) lo = mid + 1; else hi = mid;
  }
  return lo;
}

function binRow(x: number[]): number[] {
  const b = new Array<number>(x.length);
  for (let j = 0; j < x.length; j++) b[j] = binIndex(j, x[j]);
  return b;
}

function traverse(t: Tree, b: number[]): number {
  let i = 0;
  while (t.l[i] !== -1) {
    const bv = b[t.f[i]];
    i = bv === MISSING_BIN ? (t.m[i] ? t.l[i] : t.r[i]) : (bv <= t.bt[i] ? t.l[i] : t.r[i]);
  }
  return t.v[i];
}

function rawPredict(ens: TreeEnsemble, x: number[]): number {
  const b = binRow(x);
  let s = ens.init;
  for (const t of ens.trees) s += ens.lr * traverse(t, b);
  return s;
}

export function onsetProbability(x: number[]): number {
  const raw = rawPredict(MODEL.onset as TreeEnsemble, x);
  return 1 / (1 + Math.exp(-raw));
}

/** predicted peak chlorophyll (ug/L) over the next 10 days */
export function severityPeak(x: number[]): number {
  const raw = rawPredict(MODEL.severity as TreeEnsemble, x);
  return Math.expm1(raw);
}

export function impute(x: (number | null | undefined)[]): number[] {
  const med = MODEL.imputer_median as number[];
  return x.map((v, i) =>
    v === null || v === undefined || Number.isNaN(v) ? med[i] : (v as number)
  );
}
