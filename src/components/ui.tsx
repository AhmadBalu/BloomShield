"use client";
import { useId } from "react";
import type { DataStatus } from "@/types/operations";
export function SourceBadge({ status = "DEMO" }: { status?: DataStatus }) {
  return (
    <span className={`source-badge source-${status.toLowerCase()}`}>
      {status === "DEMO" ? "SIMULATED" : status}
    </span>
  );
}
export function Tag({
  children,
  tone = "normal",
}: {
  children: React.ReactNode;
  tone?: string;
}) {
  return (
    <span className={`tag tone-${tone.toLowerCase()}`}>
      <i />
      {children}
    </span>
  );
}
export function PanelHeading({
  title,
  subtitle,
  children,
}: {
  title: string;
  subtitle?: string;
  children?: React.ReactNode;
}) {
  return (
    <div className="panel-heading">
      <div>
        <h2>{title}</h2>
        {subtitle && <p>{subtitle}</p>}
      </div>
      {children}
    </div>
  );
}
export function Sparkline({
  values,
  color = "#5fd5c6",
  large = false,
  label = "Trend",
  domain,
}: {
  values: number[];
  color?: string;
  large?: boolean;
  label?: string;
  domain?: [number, number];
}) {
  const id = useId().replaceAll(":", "");
  if (!values.length)
    return (
      <div className={`empty-chart ${large ? "large" : ""}`}>
        No observations
      </div>
    );
  const w = 320,
    h = large ? 110 : 45,
    min = domain?.[0] ?? Math.min(...values) * 0.97,
    max = domain?.[1] ?? Math.max(...values) * 1.03;
  const points = values
    .map(
      (v, i) =>
        `${(i / Math.max(values.length - 1, 1)) * w},${h - 5 - ((v - min) / (max - min || 1)) * (h - 10)}`,
    )
    .join(" ");
  return (
    <svg
      className={`sparkline ${large ? "large" : ""}`}
      viewBox={`0 0 ${w} ${h}`}
      preserveAspectRatio="none"
      role="img"
      aria-label={`${label}: ${values.map((v) => v.toFixed(1)).join(", ")}`}
    >
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={color} stopOpacity=".18" />
          <stop offset="100%" stopColor={color} stopOpacity="0" />
        </linearGradient>
      </defs>
      {large &&
        [25, 55, 85].map((y) => (
          <line
            key={y}
            x1="0"
            x2={w}
            y1={y}
            y2={y}
            stroke="#203039"
            strokeDasharray="3 5"
          />
        ))}
      <polygon points={`0,${h} ${points} ${w},${h}`} fill={`url(#${id})`} />
      <polyline
        points={points}
        fill="none"
        stroke={color}
        strokeWidth="2"
        vectorEffect="non-scaling-stroke"
        strokeLinejoin="round"
      />
    </svg>
  );
}
export function formatTime(iso: string | null) {
  return iso ? `${iso.slice(11, 19)} UTC` : "No observation";
}
export function DataRow({
  label,
  children,
}: {
  label: string;
  children: React.ReactNode;
}) {
  return (
    <div className="data-row">
      <span>{label}</span>
      <strong>{children}</strong>
    </div>
  );
}
