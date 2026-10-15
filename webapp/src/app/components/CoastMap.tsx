"use client";

import { useState } from "react";

export type Hotspot = { lat: number; lon: number; chl: number; date: string };

const COAST: [number, number][] = [
  [34.55, -120.65], [34.45, -120.30], [34.42, -119.90], [34.38, -119.60], [34.35, -119.45],
  [34.22, -119.20], [34.05, -118.85], [33.98, -118.60], [33.95, -118.45], [33.85, -118.35],
  [33.75, -118.25], [33.70, -118.10], [33.66, -118.02], [33.62, -117.95], [33.55, -117.84],
  [33.46, -117.72], [33.38, -117.60], [33.28, -117.46], [33.19, -117.40], [33.14, -117.34],
  [33.05, -117.30], [32.95, -117.28], [32.85, -117.27], [32.75, -117.23], [32.60, -117.13],
];

const P = {
  lonMin: -120.8, lonMax: -116.9, latMin: 32.4, latMax: 34.75,
  w: 1000, h: 620, pad: 0,
};

function xy(lat: number, lon: number): [number, number] {
  const x = ((lon - P.lonMin) / (P.lonMax - P.lonMin)) * P.w;
  const y = P.h - ((lat - P.latMin) / (P.latMax - P.latMin)) * P.h;
  return [x, y];
}

const SITES = [
  { key: "stearns", name: "Stearns Wharf", role: "station", lat: 34.410, lon: -119.685 },
  { key: "santamonica", name: "Santa Monica Pier", role: "station", lat: 34.008, lon: -118.499 },
  { key: "newport", name: "Newport Beach Pier", role: "primary station", lat: 33.606, lon: -117.929 },
  { key: "scripps", name: "Scripps Pier", role: "station", lat: 32.866, lon: -117.254 },
  { key: "carlsbad", name: "Carlsbad SWRO intake", role: "plant", lat: 33.140, lon: -117.340 },
];

export function CoastMap({
  hotspots = [], passes = [], highlightDate, height = 420,
}: {
  hotspots?: Hotspot[]; passes?: { date: string; n: number; mean: number; max: number }[];
  highlightDate?: string | null; height?: number;
}) {
  const [hover, setHover] = useState<{ x: number; y: number; text: string } | null>(null);
  const pts = highlightDate ? hotspots.filter((h) => h.date === highlightDate) : hotspots;
  const maxChl = Math.max(1, ...pts.map((p) => p.chl));
  const land = COAST.map(([la, lo]) => xy(la, lo).join(",")).join(" ");
  const landClose = `${land} ${xy(P.latMax, P.lonMax).join(",")} ${xy(P.latMax, P.lonMin).join(",")}`;

  return (
    <div>
      <div className="mapwrap">
        <svg viewBox={`0 0 ${P.w} ${P.h}`} style={{ width: "100%", height: "auto", display: "block" }}
             onMouseLeave={() => setHover(null)}>
          <rect x="0" y="0" width={P.w} height={P.h} fill="#eef3f6" />
          {/* graticule */}
          {[33, 34].map((la) => (
            <g key={la}>
              <line x1="0" x2={P.w} y1={xy(la, P.lonMin)[1]} y2={xy(la, P.lonMin)[1]} stroke="#dfe6ea" strokeWidth="1" />
              <text x="8" y={xy(la, P.lonMin)[1] - 5} fontSize="11" fill="#8a99a3">{la}°N</text>
            </g>
          ))}
          {/* land */}
          <polygon points={landClose} fill="#e8e2d3" stroke="#c9bfa8" strokeWidth="1.2" />
          {/* satellite hotspots */}
          {pts.map((h, i) => {
            const [x, y] = xy(h.lat, h.lon);
            const r = 3 + 9 * Math.min(1, h.chl / maxChl);
            const t = Math.min(1, h.chl / maxChl);
            const col = `rgba(${Math.round(200 + 55 * t)}, ${Math.round(170 - 90 * t)}, ${Math.round(120 - 60 * t)}, ${0.28 + 0.5 * t})`;
            return (
              <circle key={i} cx={x} cy={y} r={r} fill={col} stroke="rgba(120,90,60,0.25)" strokeWidth="0.5"
                onMouseEnter={() => setHover({ x, y, text: `${h.date} · ${h.chl.toFixed(2)} µg/L · ${h.lat.toFixed(2)}N ${Math.abs(h.lon).toFixed(2)}W` })} />
            );
          })}
          {/* stations + plant */}
          {SITES.map((s) => {
            const [x, y] = xy(s.lat, s.lon);
            const isPlant = s.role === "plant";
            const isPrimary = s.role === "primary station";
            const color = isPlant ? "#a8443a" : isPrimary ? "#3f6d9e" : "#6f6d66";
            return (
              <g key={s.key} onMouseEnter={() => setHover({ x, y, text: `${s.name} — ${s.role}` })}>
                {isPlant ? (
                  <rect x={x - 6} y={y - 6} width="12" height="12" fill={color} stroke="#fff" strokeWidth="1.5" rx="2" />
                ) : (
                  <circle cx={x} cy={y} r={isPrimary ? 7 : 5} fill={color} stroke="#fff" strokeWidth="1.5" />
                )}
                <text x={x + 11} y={y + 4} fontSize="12.5" fill="#3d3b38" fontWeight={isPlant || isPrimary ? 600 : 400}>
                  {s.name}
                </text>
                {isPlant && (
                  <line x1={x} y1={y - 10} x2={xy(SITES[2].lat, SITES[2].lon)[0]} y2={xy(SITES[2].lat, SITES[2].lon)[1]}
                        stroke="#a8443a" strokeWidth="1.4" strokeDasharray="5 4" opacity="0.7" />
                )}
              </g>
            );
          })}
          {hover && (
            <g pointerEvents="none">
              <rect x={Math.min(hover.x + 10, P.w - 300)} y={hover.y - 30} width="290" height="24" rx="6" fill="#1f1e1d" opacity="0.9" />
              <text x={Math.min(hover.x + 20, P.w - 290)} y={hover.y - 13} fontSize="12" fill="#fff">
                {hover.text}
              </text>
            </g>
          )}
        </svg>
      </div>
      <div className="legend">
        <span><i style={{ background: "#3f6d9e" }} />pier station (live feed)</span>
        <span><i style={{ background: "#a8443a" }} />desalination intake</span>
        <span><i style={{ background: "rgba(220,150,110,0.8)" }} />satellite chlorophyll patch (size/colour = concentration)</span>
        <span>box = Sentinel-3A coastal coverage · 5–10 km land-mask applies</span>
      </div>
    </div>
  );
}