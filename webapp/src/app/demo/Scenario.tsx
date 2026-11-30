"use client";

import { useEffect, useRef, useState } from "react";
import { DAYS, META } from "./data";

const fmtDate = (iso: string) =>
  new Date(iso + "T12:00:00Z").toLocaleDateString("en-GB", {
    day: "numeric",
    month: "short",
  });

const pct = (p: number) => (p * 100 < 0.1 ? "<0.1" : (p * 100).toFixed(p < 0.1 ? 1 : 0));

export default function Scenario() {
  const [i, setI] = useState(8); // 2025-11-07, the alert day
  const [playing, setPlaying] = useState(false);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const day = DAYS[i];
  const alerted = day.p >= META.operatingPoint;

  useEffect(() => {
    if (!playing) {
      if (timer.current) clearInterval(timer.current);
      return;
    }
    timer.current = setInterval(() => {
      setI((v) => {
        if (v >= DAYS.length - 1) {
          setPlaying(false);
          return v;
        }
        return v + 1;
      });
    }, 900);
    return () => {
      if (timer.current) clearInterval(timer.current);
    };
  }, [playing]);

  const maxChl = Math.max(...DAYS.map((d) => d.chl));
  const pts = DAYS.map((d, k) => {
    const x = (k / (DAYS.length - 1)) * 100;
    const y = 100 - (d.chl / (maxChl * 1.05)) * 100;
    return `${x.toFixed(2)},${y.toFixed(2)}`;
  }).join(" ");

  return (
    <section className="sc">
      <div className="sc-controls">
        <button
          className="sc-play"
          onClick={() => setPlaying((v) => !v)}
          aria-label={playing ? "Pause" : "Play the episode"}
        >
          {playing ? "❙❙ Pause" : "▶ Play the six days"}
        </button>
        <input
          className="sc-range"
          type="range"
          min={0}
          max={DAYS.length - 1}
          value={i}
          onChange={(e) => {
            setPlaying(false);
            setI(Number(e.target.value));
          }}
          aria-label="Day"
        />
        <span className="sc-count">
          {fmtDate(DAYS[0].d)} — {fmtDate(DAYS[DAYS.length - 1].d)}
        </span>
      </div>

      <div className="sc-grid">
        <div className="sc-panel">
          <div className="sc-date">
            <span className="sc-when">{fmtDate(day.d)} 2025</span>
            <span className={`sc-chip ${day.bloom ? "bloom" : alerted ? "alert" : "quiet"}`}>
              {day.bloom ? "Bloom day" : alerted ? "Alert open" : "Quiet"}
            </span>
          </div>

          <div className="sc-readings">
            <div>
              <div className="sc-num">{(day.p * 100).toFixed(day.p < 0.01 ? 2 : 0)}<span>%</span></div>
              <div className="sc-cap">probability of a bloom day within 7 days</div>
            </div>
            <div>
              <div className={`sc-num ${day.chl >= day.thr ? "over" : ""}`}>
                {day.chl.toFixed(1)}<span> µg/L</span>
              </div>
              <div className="sc-cap">chlorophyll · seasonal threshold {day.thr.toFixed(1)}</div>
            </div>
          </div>

          <p className="sc-note">{day.note}</p>
          {day.action && <p className="sc-action">{day.action}</p>}
        </div>

        <div className="sc-chart">
          <div className="sc-chart-head">
            <span>Probability, day by day</span>
            <span className="sc-legend">
              <i className="k-alert" /> operating point 9%
            </span>
          </div>
          <div className="sc-bars">
            <div className="sc-thresh" style={{ bottom: `${META.operatingPoint * 100}%` }} />
            {DAYS.map((d, k) => (
              <button
                key={d.d}
                className={`sc-bar ${d.bloom ? "is-bloom" : d.p >= META.operatingPoint ? "is-alert" : ""} ${k === i ? "is-now" : ""}`}
                style={{ height: `${Math.max(d.p * 100, 1.2)}%` }}
                onClick={() => {
                  setPlaying(false);
                  setI(k);
                }}
                title={`${d.d} · ${pct(d.p)}%`}
                aria-label={`${d.d}: ${pct(d.p)} percent`}
              />
            ))}
          </div>
          <div className="sc-axis">
            {DAYS.map((d, k) =>
              k % 3 === 0 || k === DAYS.length - 1 ? (
                <span key={d.d} style={{ left: `${(k / (DAYS.length - 1)) * 100}%` }}>
                  {fmtDate(d.d)}
                </span>
              ) : null
            )}
          </div>

          <div className="sc-chart-head sc-second">
            <span>Chlorophyll at the pier</span>
            <span className="sc-legend">threshold {day.thr.toFixed(1)} µg/L</span>
          </div>
          <svg viewBox="0 0 100 42" className="sc-spark" preserveAspectRatio="none">
            <line x1="0" y1={100 - (day.thr / (maxChl * 1.05)) * 100} x2="100"
                  y2={100 - (day.thr / (maxChl * 1.05)) * 100}
                  stroke="#c96442" strokeWidth="0.5" strokeDasharray="2 2" opacity="0.7" />
            <polyline points={pts} fill="none" stroke="#1f1e1d" strokeWidth="1.1"
                      vectorEffect="non-scaling-stroke" />
            <circle cx={(i / (DAYS.length - 1)) * 100}
                    cy={100 - (day.chl / (maxChl * 1.05)) * 100}
                    r="1.6" fill="#c96442" vectorEffect="non-scaling-stroke" />
          </svg>
        </div>
      </div>

      <ol className="sc-log">
        {DAYS.map((d, k) => (
          <li key={d.d} className={`${k === i ? "on" : ""} ${d.bloom ? "bloom" : d.p >= META.operatingPoint ? "alert" : ""}`}>
            <button onClick={() => { setPlaying(false); setI(k); }}>
              <span className="sc-log-date">{fmtDate(d.d)}</span>
              <span className="sc-log-p">{(d.p * 100).toFixed(d.p < 0.01 ? 2 : 0)}%</span>
              <span className="sc-log-bar">
                <i style={{ width: `${Math.min(100, d.p * 100)}%` }} />
              </span>
              <span className="sc-log-chl">{d.chl.toFixed(1)}</span>
            </button>
          </li>
        ))}
      </ol>
    </section>
  );
}
