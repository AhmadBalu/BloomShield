"use client";

import { useState } from "react";

export type Hotspot = { lat: number; lon: number; chl: number; date: string };
export type BloomPatch = {
  id: string; date: string; lat: number; lon: number; peak: number; mean: number;
  pixels: number; radiusKm: number; distanceToIntakeKm: number; trend: "closing" | "opening" | "steady";
};
export type Region = { latMin: number; latMax: number; lonMin: number; lonMax: number };
export type Waypoint = { hours: number; lat: number; lon: number; distanceToIntakeKm: number };
export type DriftPath = {
  patchId: string; startLat: number; startLon: number; bearingDeg: number; speedKmDay: number;
  path: Waypoint[]; envelope: { hours: number; low: [number, number]; high: [number, number] }[];
  distanceNowKm: number; distance24Km: number; distance72Km: number;
  approaching: boolean; etaHours: number | null; note: string;
};

const COAST: [number, number][] = [
  [34.55, -120.65], [34.45, -120.30], [34.42, -119.90], [34.38, -119.60], [34.35, -119.45],
  [34.22, -119.20], [34.05, -118.85], [33.98, -118.60], [33.95, -118.45], [33.85, -118.35],
  [33.75, -118.25], [33.70, -118.10], [33.66, -118.02], [33.62, -117.95], [33.55, -117.84],
  [33.46, -117.72], [33.38, -117.60], [33.28, -117.46], [33.19, -117.40], [33.14, -117.34],
  [33.05, -117.30], [32.95, -117.28], [32.85, -117.27], [32.75, -117.23], [32.60, -117.13],
];

const P = { lonMin: -120.9, lonMax: -116.9, latMin: 32.4, latMax: 34.75, w: 1000, h: 620 };

function xy(lat: number, lon: number): [number, number] {
  const x = ((lon - P.lonMin) / (P.lonMax - P.lonMin)) * P.w;
  const y = P.h - ((lat - P.latMin) / (P.latMax - P.latMin)) * P.h;
  return [x, y];
}

const SITES = [
  { key: "stearns", name: "Stearns Wharf", role: "station", lat: 34.410, lon: -119.685 },
  { key: "santamonica", name: "Santa Monica Pier", role: "station", lat: 34.008, lon: -118.499 },
  { key: "newport", name: "Newport Beach Pier", role: "primary", lat: 33.606, lon: -117.929 },
  { key: "scripps", name: "Scripps Pier", role: "station", lat: 32.866, lon: -117.254 },
  { key: "carlsbad", name: "Carlsbad SWRO intake", role: "plant", lat: 33.140, lon: -117.340 },
];

function shownBloomsSafe(id: string, blooms: BloomPatch[], highlightDate?: string | null): boolean {
  const b = blooms.find((x) => x.id === id);
  if (!b) return false;
  return highlightDate ? b.date === highlightDate : true;
}

export function CoastMap({
  hotspots = [], blooms = [], drift = [], region, highlightDate,
}: {
  hotspots?: Hotspot[]; blooms?: BloomPatch[]; drift?: DriftPath[]; region?: Region; highlightDate?: string | null;
}) {
  const [hover, setHover] = useState<{ x: number; y: number; text: string } | null>(null);
  const [layer, setLayer] = useState<"patches" | "pixels">("patches");
  const [showPaths, setShowPaths] = useState(true);

  const shownDrift = (highlightDate ? drift.filter((d) => blooms.find((b) => b.id === d.patchId)?.date === highlightDate) : drift)
    .filter((d) => shownBloomsSafe(d.patchId, blooms, highlightDate));

  const shownPixels = highlightDate ? hotspots.filter((h) => h.date === highlightDate) : hotspots;
  const shownBlooms = highlightDate ? blooms.filter((b) => b.date === highlightDate) : blooms;
  const maxChl = Math.max(1, ...shownPixels.map((p) => p.chl));
  const land = COAST.map(([la, lo]) => xy(la, lo).join(",")).join(" ");
  const landClose = `${land} ${xy(P.latMax, P.lonMax).join(",")} ${xy(P.latMax, P.lonMin).join(",")}`;
  const r = region ?? { latMin: 32.85, latMax: 33.75, lonMin: -118.15, lonMax: -116.95 };
  const [rx1, ry1] = xy(r.latMax, r.lonMin);
  const [rx2, ry2] = xy(r.latMin, r.lonMax);
  const pierXY = xy(SITES[2].lat, SITES[2].lon);
  const intakeXY = xy(SITES[4].lat, SITES[4].lon);
  const kmPerPxY = (P.latMax - P.latMin) / P.h;

  return (
    <div>
      <div style={{ display: "flex", gap: 6, alignItems: "center", marginBottom: 12, flexWrap: "wrap" }}>
        <span className="small" style={{ marginRight: 4 }}>Layer:</span>
        <button className="tab"
                style={{ borderBottomColor: layer === "patches" ? "var(--accent)" : "transparent", color: layer === "patches" ? "var(--text)" : "var(--muted)" }}
                onClick={() => setLayer("patches")}>Detected bloom patches</button>
        <button className="tab"
                style={{ borderBottomColor: layer === "pixels" ? "var(--accent)" : "transparent", color: layer === "pixels" ? "var(--text)" : "var(--muted)" }}
                onClick={() => setLayer("pixels")}>Raw chlorophyll pixels</button>
        <button className="tab"
                style={{ borderBottomColor: showPaths ? "var(--accent)" : "transparent", color: showPaths ? "var(--text)" : "var(--muted)" }}
                onClick={() => setShowPaths(!showPaths)}>{showPaths ? "✓" : ""} 72 h projected paths</button>
      </div>

      <div className="mapwrap">
        <svg viewBox={`0 0 ${P.w} ${P.h}`} style={{ width: "100%", height: "auto", display: "block" }}
             onMouseLeave={() => setHover(null)}>
          <rect x="0" y="0" width={P.w} height={P.h} fill="#eef3f6" />
          {[33, 34].map((la) => (
            <g key={la}>
              <line x1="0" x2={P.w} y1={xy(la, P.lonMin)[1]} y2={xy(la, P.lonMin)[1]} stroke="#dfe6ea" strokeWidth="1" />
              <text x="8" y={xy(la, P.lonMin)[1] - 5} fontSize="11" fill="#8a99a3">{la}°N</text>
            </g>
          ))}
          <polygon points={landClose} fill="#e8e2d3" stroke="#c9bfa8" strokeWidth="1.2" />

          {/* monitored region = the satellite box actually requested */}
          <rect x={Math.min(rx1, rx2)} y={Math.min(ry1, ry2)} width={Math.abs(rx2 - rx1)} height={Math.abs(ry2 - ry1)}
                fill="rgba(63,109,158,0.05)" stroke="#3f6d9e" strokeDasharray="6 5" strokeWidth="1.3" />
          <text x={Math.min(rx1, rx2) + 6} y={Math.min(ry1, ry2) - 7} fontSize="11.5" fill="#3f6d9e">
            monitored region · Sentinel-3A {r.latMin}–{r.latMax}°N, {Math.abs(r.lonMin)}–{Math.abs(r.lonMax)}°W
          </text>

          {layer === "pixels" && shownPixels.map((h, i) => {
            const [x, y] = xy(h.lat, h.lon);
            const t = Math.min(1, h.chl / maxChl);
            return (
              <circle key={i} cx={x} cy={y} r={2.5 + 8 * t}
                fill={`rgba(${Math.round(205 + 50 * t)}, ${Math.round(165 - 85 * t)}, ${Math.round(115 - 55 * t)}, ${0.3 + 0.45 * t})`}
                stroke="rgba(140,110,80,0.3)" strokeWidth="0.5"
                onMouseEnter={() => setHover({ x, y, text: `pixel · ${h.date} · ${h.chl.toFixed(2)} µg/L` })} />
            );
          })}

          {layer === "patches" && shownBlooms.map((b) => {
            const [x, y] = xy(b.lat, b.lon);
            const rr = Math.max(6, (b.radiusKm / 111) / kmPerPxY);
            const strong = b.peak >= 10;
            const col = strong ? "#b3472f" : "#d98a4f";
            return (
              <g key={b.id} onMouseEnter={() => setHover({
                x, y,
                text: `bloom patch · ${b.date} · peak ${b.peak} µg/L · ${b.pixels} px · r≈${b.radiusKm} km · ${b.distanceToIntakeKm} km from intake · ${b.trend}`,
              })}>
                <circle cx={x} cy={y} r={rr} fill={`${col}33`} stroke={col} strokeWidth="1.4" />
                {b.trend === "closing" && (
                  <line x1={x} y1={y} x2={intakeXY[0]} y2={intakeXY[1]} stroke="#a8443a" strokeWidth="1.2" strokeDasharray="3 3" opacity="0.7" />
                )}
              </g>
            );
          })}

          {/* projected drift paths for the shown patches */}
          {showPaths && shownDrift.map((d) => {
            const pts = d.path.map((w) => xy(w.lat, w.lon));
            const line = pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
            const env = d.envelope.map((e) => xy(e.high[0], e.high[1]));
            const envBack = [...d.envelope].reverse().map((e) => xy(e.low[0], e.low[1]));
            const conePts = [...env, ...envBack].map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
            const end = pts[pts.length - 1];
            const col = d.approaching ? "#a8443a" : "#6b6a63";
            return (
              <g key={`drift-${d.patchId}`} opacity="0.95"
                 onMouseEnter={() => setHover({
                   x: end[0], y: end[1],
                   text: `projected path · bearing ${d.bearingDeg}° · ${d.speedKmDay} km/day · intake ${d.distanceNowKm} → ${d.distance24Km} km (24 h) → ${d.distance72Km} km (72 h)${d.etaHours ? ` · ETA ≈ ${d.etaHours} h` : ""}`,
                 })}>
                <polygon points={conePts} fill={`${col}18`} stroke="none" />
                <polyline points={line} fill="none" stroke={col} strokeWidth="1.6" strokeDasharray="4 3" />
                {pts.filter((_, i) => i > 0 && i % 4 === 0).map(([x, y], i) => (
                  <circle key={i} cx={x} cy={y} r="2" fill={col} />
                ))}
                <circle cx={end[0]} cy={end[1]} r="4.5" fill="none" stroke={col} strokeWidth="1.6" />
              </g>
            );
          })}

          {SITES.map((s) => {
            const [x, y] = xy(s.lat, s.lon);
            const isPlant = s.role === "plant";
            const isPrimary = s.role === "primary";
            const color = isPlant ? "#a8443a" : isPrimary ? "#3f6d9e" : "#6f6d66";
            return (
              <g key={s.key} onMouseEnter={() => setHover({ x, y, text: `${s.name} — ${isPlant ? "desalination intake" : "live station"}` })}>
                {isPlant
                  ? <rect x={x - 6} y={y - 6} width="12" height="12" fill={color} stroke="#fff" strokeWidth="1.5" rx="2" />
                  : <circle cx={x} cy={y} r={isPrimary ? 7 : 5} fill={color} stroke="#fff" strokeWidth="1.5" />}
                <text x={x + 11} y={y + 4} fontSize="12.5" fill="#3d3b38" fontWeight={isPlant || isPrimary ? 600 : 400}>
                  {s.name}
                </text>
              </g>
            );
          })}

          <line x1={pierXY[0]} y1={pierXY[1]} x2={intakeXY[0]} y2={intakeXY[1]} stroke="#a8443a" strokeWidth="1.3" strokeDasharray="5 4" opacity="0.6" />

          {hover && (
            <g pointerEvents="none">
              <rect x={Math.min(hover.x + 10, P.w - 440)} y={hover.y - 32} width="430" height="24" rx="6" fill="#1f1e1d" opacity="0.92" />
              <text x={Math.min(hover.x + 20, P.w - 430)} y={hover.y - 15} fontSize="11.5" fill="#fff">{hover.text}</text>
            </g>
          )}
        </svg>
      </div>

      <div className="legend">
        <span><i style={{ background: "#3f6d9e" }} />pier station (live feed)</span>
        <span><i style={{ background: "#a8443a" }} />desalination intake</span>
        <span><i style={{ background: "rgba(217,138,79,0.8)" }} />detected bloom patch (circle ≈ extent)</span>
        <span><i style={{ background: "#b3472f" }} />strong patch (peak ≥ 10 µg/L)</span>
        <span>dashed = monitored region · 5–10 km coastal land-mask applies</span>
        <span><i style={{ background: "#6b6a63" }} />72 h projected drift path (shaded = spread between current-only and 2% windage)</span>
      </div>
    </div>
  );
}