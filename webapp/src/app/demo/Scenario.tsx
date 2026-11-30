"use client";

import { useEffect, useRef, useState } from "react";
import { DAYS, META } from "./data";
import MapPanel from "./MapPanel";

const fmtDate = (iso: string) =>
  new Date(iso + "T12:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "short" });

export default function Scenario() {
  const [i, setI] = useState(8); // 7 Nov, the alert day
  const [playing, setPlaying] = useState(false);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const day = DAYS[i];
  const alerted = day.p >= META.operatingPoint;
  const level: "quiet" | "alert" | "bloom" = day.bloom ? "bloom" : alerted ? "alert" : "quiet";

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

  const W = 640, Hh = 210, padX = 8, padY = 10;
  const top = 0.55;
  const x = (k: number) => padX + (k / (DAYS.length - 1)) * (W - padX * 2);
  const y = (p: number) => Hh - padY - (Math.min(p, top) / top) * (Hh - padY * 2);
  const line = DAYS.map((d, k) => `${k === 0 ? "M" : "L"}${x(k).toFixed(1)},${y(d.p).toFixed(1)}`).join(" ");
  const area = `${line} L${x(DAYS.length - 1).toFixed(1)},${Hh - padY} L${x(0).toFixed(1)},${Hh - padY} Z`;

  return (
    <section className="sc">
      <div className="sc-mapwrap">
        <MapPanel level={level} />
        <div className={`sc-overlay ${level}`}>
          <div className="sc-odate">{fmtDate(day.d)} 2025</div>
          <div className="sc-op">
            {(day.p * 100).toFixed(day.p < 0.01 ? 2 : 0)}
            <span>%</span>
          </div>
          <div className="sc-ocap">probability of a bloom day within 7 days</div>
          <div className={`sc-chip ${level}`}>
            {day.bloom ? "Bloom day" : alerted ? "Alert open" : "Quiet"}
          </div>
        </div>
        <div className="sc-placard">Newport Beach pier · California</div>
      </div>

      <div className="sc-controls">
        <button className="sc-play" onClick={() => setPlaying((v) => !v)}>
          {playing ? "❙❙ Pause" : "▶ Play 30 Oct — 17 Nov"}
        </button>
        <button className="sc-step" aria-label="Previous day"
                onClick={() => { setPlaying(false); setI((v) => Math.max(0, v - 1)); }}>‹</button>
        <button className="sc-step" aria-label="Next day"
                onClick={() => { setPlaying(false); setI((v) => Math.min(DAYS.length - 1, v + 1)); }}>›</button>
        <input
          className="sc-range"
          type="range"
          min={0}
          max={DAYS.length - 1}
          value={i}
          onChange={(e) => { setPlaying(false); setI(Number(e.target.value)); }}
          aria-label="Day"
        />
        <span className="sc-count">{i + 1} / {DAYS.length}</span>
      </div>

      <div className="sc-row">
        <div className="sc-chart">
          <div className="sc-chart-head">
            <span>Probability of onset, day by day</span>
            <span className="sc-legend"><i className="k-alert" /> 9% operating point</span>
          </div>
          <svg viewBox={`0 0 ${W} ${Hh}`} className="sc-area" preserveAspectRatio="none">
            <line x1={padX} x2={W - padX} y1={y(META.operatingPoint)} y2={y(META.operatingPoint)}
                  stroke="#c96442" strokeWidth="1" strokeDasharray="5 4" vectorEffect="non-scaling-stroke" />
            <path d={area} fill="rgba(201,100,66,0.12)" />
            <path d={line} fill="none" stroke="#c96442" strokeWidth="2" vectorEffect="non-scaling-stroke" />
            <circle cx={x(i)} cy={y(day.p)} r="4.5" fill="#c96442" stroke="#fff" strokeWidth="1.5" />
            <text x={x(8)} y={Hh - 4} textAnchor="middle" className="sc-svgtext">7 Nov · alert</text>
            <text x={x(15)} y={y(0.35)} textAnchor="middle" className="sc-svgtext">13 Nov · onset</text>
          </svg>
          <div className="sc-xaxis">
            <span>{fmtDate(DAYS[0].d)}</span>
            <span>{fmtDate(DAYS[6].d)}</span>
            <span>{fmtDate(DAYS[12].d)}</span>
            <span>{fmtDate(DAYS[18].d)}</span>
          </div>
          <p className="sc-note">{day.note}</p>
          {day.action && <p className="sc-action">{day.action}</p>}
        </div>

        <figure className="sc-orbit">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src="/demo/bloom-loop.gif" alt="Daily ocean-colour satellite frames, 7 to 17 November 2025, off Newport Beach" />
          <figcaption>
            <b>From orbit.</b> A looping PACE ocean-colour sequence, 7–17 November, date burned
            in. The coloured field offshore is the water the pier samples. Pixels are 4 km, so it
            resolves the field, not the intake.
          </figcaption>
        </figure>
      </div>

      <ol className="sc-log">
        {DAYS.map((d, k) => (
          <li key={d.d} className={`${k === i ? "on" : ""} ${d.bloom ? "bloom" : d.p >= META.operatingPoint ? "alert" : ""}`}>
            <button onClick={() => { setPlaying(false); setI(k); }}>
              <span className="sc-log-date">{fmtDate(d.d)}</span>
              <span className="sc-log-p">{(d.p * 100).toFixed(d.p < 0.01 ? 2 : 0)}%</span>
              <span className="sc-log-bar"><i style={{ width: `${Math.min(100, d.p * 100)}%` }} /></span>
              <span className="sc-log-chl">{d.chl.toFixed(1)} µg/L</span>
            </button>
          </li>
        ))}
      </ol>
    </section>
  );
}
