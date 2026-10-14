"use client";

import { useMemo, useState } from "react";
import timeline from "@/data/poc_timeline.json";
import "./poc-timeline.css";

type Row = {
  date: string;
  chl: number;
  prob: number;
  alert: number;
  actual_onset: number;
  actual_bloom: number;
};

const ROWS = timeline as Row[];
const THRESHOLD = 0.065;
const HORIZON = 7;

function pct(p: number) {
  return `${(p * 100).toFixed(1)}%`;
}
function fmtDate(d: string) {
  return new Date(d).toLocaleDateString("en-GB", {
    weekday: "short",
    day: "numeric",
    month: "short",
    year: "numeric",
  });
}

export default function PocTimeline() {
  const [sel, setSel] = useState(() => {
    const i = ROWS.findIndex((r) => r.alert === 1);
    return Math.max(0, i);
  });
  const row = ROWS[sel];

  const months = useMemo(() => {
    const m = new Map<string, Row[]>();
    for (const r of ROWS) {
      const key = r.date.slice(0, 7);
      if (!m.has(key)) m.set(key, []);
      m.get(key)!.push(r);
    }
    return [...m.entries()];
  }, []);

  const stats = useMemo(() => {
    const alerts = ROWS.filter((r) => r.alert === 1).length;
    const onsets = ROWS.filter((r) => r.actual_onset === 1).length;
    const hits = ROWS.filter((r) => r.alert === 1 && r.actual_onset === 1).length;
    return { alerts, onsets, hits, precision: hits / alerts, recall: hits / onsets };
  }, []);

  // outcome of this day's alert: did an actual onset occur within the next 7 days?
  const outcome = useMemo(() => {
    const idx = ROWS.findIndex((r) => r.date === row.date);
    const window = ROWS.slice(idx + 1, idx + 1 + HORIZON);
    const firstBloom = window.find((r) => r.actual_bloom === 1);
    return {
      bloomAhead: !!firstBloom,
      daysAhead: firstBloom ? ROWS.indexOf(firstBloom) - idx : null,
      firstBloomDate: firstBloom?.date ?? null,
      maxChlAhead: Math.max(...window.map((r) => r.chl), 0),
    };
  }, [row]);

  const status =
    row.alert === 1
      ? outcome.bloomAhead
        ? "HIT — bloom arrived in window"
        : "FALSE ALARM"
      : row.actual_onset === 1
        ? "MISSED — no alert was raised"
        : "QUIET — correctly no alert";

  return (
    <main className="poc-tl">
      <header className="poc-tl-head">
        <div>
          <p className="poc-tl-kicker">BloomShield POC · Newport Beach Pier (Carlsbad, CA)</p>
          <h1>Bloom-Onset Prediction Timeline</h1>
          <p className="poc-tl-sub">
            Hold-out period · alert fires when predicted probability ≥{" "}
            {(THRESHOLD * 100).toFixed(1)}% · horizon {HORIZON} days · the model never saw
            these days during training
          </p>
        </div>
        <div className="poc-tl-stats">
          <div><b>{(stats.precision * 100).toFixed(0)}%</b><span>precision</span></div>
          <div><b>{(stats.recall * 100).toFixed(0)}%</b><span>recall</span></div>
          <div><b>{stats.alerts}</b><span>alert days</span></div>
          <div><b>{stats.onsets}</b><span>real onsets</span></div>
          <div><b>{stats.hits}</b><span>caught</span></div>
        </div>
      </header>

      {/* ---- selected-day detail slide ---- */}
      <section className={`poc-tl-card ${row.alert ? "is-alert" : ""} ${row.actual_onset ? "is-onset" : ""}`}>
        <div className="poc-tl-date">
          <h2>{fmtDate(row.date)}</h2>
          <span className={`poc-tl-badge ${row.alert ? "badge-alert" : "badge-ok"}`}>
            {row.alert ? "● ALERT FIRED" : "○ no alert"}
          </span>
        </div>
        <div className="poc-tl-gauge">
          <svg viewBox="0 0 120 70">
            <path d="M10,60 A50,50 0 0,1 110,60" fill="none" stroke="var(--border)" strokeWidth="10" />
            <path
              d="M10,60 A50,50 0 0,1 110,60"
              fill="none"
              stroke="var(--accent)"
              strokeWidth="10"
              strokeDasharray={`${Math.min(row.prob / 0.5, 1) * 157} 999`}
            />
          </svg>
          <div className="poc-tl-prob">
            <b>{pct(row.prob)}</b>
            <span>predicted onset probability<br />within 7 days</span>
          </div>
        </div>
        <dl className="poc-tl-facts">
          <div><dt>observed chl-a</dt><dd>{row.chl.toFixed(2)} µg/L</dd></div>
          <div><dt>state</dt><dd className={`poc-tl-status st-${status.split(" ")[0].toLowerCase()}`}>{status}</dd></div>
          {row.alert === 1 && (
            <div>
              <dt>what actually happened</dt>
              <dd>
                {outcome.bloomAhead
                  ? `bloom ${outcome.daysAhead === 0 ? "started the next day" : `arrived ${outcome.daysAhead} days later`} (${fmtDate(outcome.firstBloomDate!)})`
                  : `no bloom in the window — peak chl ${outcome.maxChlAhead.toFixed(2)} µg/L`}
              </dd>
            </div>
          )}
        </dl>
        <input
          className="poc-tl-slider"
          type="range"
          min={0}
          max={ROWS.length - 1}
          value={sel}
          onChange={(e) => setSel(Number(e.target.value))}
          aria-label="scrub timeline"
        />
        <p className="poc-tl-hint">drag to scrub through every hold-out day</p>
      </section>

      {/* ---- full month grid ---- */}
      <section className="poc-tl-grid">
        {months.map(([month, days]) => (
          <div key={month} className="poc-tl-month">
            <h3>
              {new Date(`${month}-15`).toLocaleDateString("en-GB", { month: "long", year: "numeric" })}
            </h3>
            <div className="poc-tl-days">
              {days.map((r) => {
                const i = ROWS.indexOf(r);
                const cls =
                  r.alert === 1 && r.actual_onset === 1
                    ? "d-hit"
                    : r.alert === 1
                      ? "d-false"
                      : r.actual_onset === 1
                        ? "d-missed"
                        : r.actual_bloom === 1
                          ? "d-bloom"
                          : "d-quiet";
                return (
                  <button
                    key={r.date}
                    className={`poc-tl-day ${cls} ${i === sel ? "d-sel" : ""}`}
                    style={{ opacity: 0.35 + Math.min(r.prob / 0.5, 1) * 0.65 }}
                    onClick={() => setSel(i)}
                    title={`${r.date} · chl ${r.chl.toFixed(2)} · p ${pct(r.prob)}${r.alert ? " · ALERT" : ""}`}
                  >
                    {Number(r.date.slice(8, 10))}
                  </button>
                );
              })}
            </div>
          </div>
        ))}
      </section>

      <footer className="poc-tl-legend">
        <span className="lg lg-hit">alert & bloom arrived</span>
        <span className="lg lg-false">alert · no bloom</span>
        <span className="lg lg-missed">bloom onset · no alert</span>
        <span className="lg lg-bloom">bloom day</span>
        <span className="lg lg-quiet">quiet day</span>
        <em>opacity = predicted probability · proof of skill on free public data, not a transferable accuracy claim</em>
      </footer>
    </main>
  );
}