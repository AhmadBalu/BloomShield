import modelJson from "../../public/model.json";

export type TreeEnsemble = { trees: Tree[]; lr: number; init: number; n_estimators?: number };
export type Tree = { f: number[]; th: number[]; l: number[]; r: number[]; v: number[] };
export type WebModel = typeof modelJson;

export const MODEL: WebModel = modelJson as WebModel;

function traverse(t: Tree, x: number[]): number {
  let i = 0;
  while (t.l[i] !== -1) {
    const fv = x[t.f[i]];
    i = (fv === fv ? fv : -1e9) <= t.th[i] ? t.l[i] : t.r[i];
  }
  return t.v[i];
}

function rawPredict(ens: TreeEnsemble, x: number[]): number {
  let s = ens.init;
  for (const t of ens.trees) s += ens.lr * traverse(t, x);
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
  return x.map((v, i) =>
    v === null || v === undefined || Number.isNaN(v) ? MODEL.imputer_median[i] : (v as number)
  );
}
