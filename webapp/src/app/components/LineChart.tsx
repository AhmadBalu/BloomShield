"use client";

export type Pt = { x: string; y: number | null };

/** Dependency-free SVG line chart with optional threshold + bars */
export function LineChart({
  series, height = 210, color = "#4da3ff", threshold, thresholdLabel, yLabel, logScale = false,
}: {
  series: Pt[]; height?: number; color?: string; threshold?: number; thresholdLabel?: string;
  yLabel?: string; logScale?: boolean;
}) {
  const W = 1000, H = height, P = { l: 46, r: 14, t: 12, b: 26 };
  const ys = series.map((p) => p.y).filter((v): v is number => v !== null && Number.isFinite(v));
  const lo = logScale ? Math.max(0.05, Math.min(...ys) * 0.8) : Math.min(0, ...ys);
  const hi = Math.max(...ys, threshold ?? 0) * 1.08;
  const tx = (i: number) => P.l + (i / Math.max(1, series.length - 1)) * (W - P.l - P.r);
  const ty = (v: number) => {
    const f = logScale
      ? (Math.log(Math.max(v, lo)) - Math.log(lo)) / (Math.log(hi) - Math.log(lo))
      : (v - lo) / (hi - lo || 1);
    return H - P.b - f * (H - P.t - P.b);
  };
  let d = "";
  series.forEach((p, i) => {
    if (p.y === null || !Number.isFinite(p.y as number)) return;
    d += `${d ? "L" : "M"}${tx(i).toFixed(1)},${ty(p.y as number).toFixed(1)}`;
  });
  const ticks = 4;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} style={{ width: "100%", height: "auto", display: "block" }} role="img">
      {Array.from({ length: ticks + 1 }).map((_, k) => {
        const v = lo + (k / ticks) * (hi - lo);
        const y = ty(logScale ? Math.exp(Math.log(lo) + (k / ticks) * (Math.log(hi) - Math.log(lo))) : v);
        const label = logScale
          ? Math.exp(Math.log(lo) + (k / ticks) * (Math.log(hi) - Math.log(lo))).toFixed(2)
          : v.toFixed(0);
        return (
          <g key={k}>
            <line x1={P.l} x2={W - P.r} y1={y} y2={y} stroke="#22304a" strokeWidth="1" />
            <text x={8} y={y + 4} fill="#93a4bd" fontSize="11">{label}</text>
          </g>
        );
      })}
      {threshold !== undefined && (
        <g>
          <line x1={P.l} x2={W - P.r} y1={ty(threshold)} y2={ty(threshold)} stroke="#e67e22" strokeDasharray="6 5" strokeWidth="1.4" />
          <text x={P.l + 8} y={Math.max(12, ty(threshold) - 6)} fill="#e67e22" fontSize="11">{thresholdLabel}</text>
        </g>
      )}
      <path d={d} fill="none" stroke={color} strokeWidth="1.9" />
      {series.length > 1 && (
        <>
          <text x={P.l} y={H - 8} fill="#93a4bd" fontSize="11">{series[0].x}</text>
          <text x={W - P.r - 74} y={H - 8} fill="#93a4bd" fontSize="11">{series[series.length - 1].x}</text>
        </>
      )}
      {yLabel && <text x={P.l} y={P.t - 1} fill="#93a4bd" fontSize="11">{yLabel}</text>}
    </svg>
  );
}