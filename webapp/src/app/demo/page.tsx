import Link from "next/link";
import Scenario from "./Scenario";
import { META } from "./data";

export const metadata = {
  title: "Scenario — November 2025, Newport Beach | BloomShield",
  description:
    "A held-out bloom event replayed day by day: when the alert fired, how the probability moved, and what a plant would have done with six days of notice.",
};

export default function DemoPage() {
  return (
    <main className="wrap">
      <style>{`
        .sc { margin-top: 8px; }
        .sc-controls { display:flex; align-items:center; gap:16px; margin:22px 0 18px; flex-wrap:wrap; }
        .sc-play { font:inherit; font-size:13px; padding:8px 14px; border-radius:999px;
          border:1px solid var(--line-strong); background:var(--panel); color:var(--text); cursor:pointer; }
        .sc-play:hover { border-color: var(--accent); color: var(--accent); }
        .sc-range { flex:1; min-width:180px; accent-color: var(--accent); }
        .sc-count { font-size:12px; color:var(--muted); font-variant-numeric: tabular-nums; }
        .sc-grid { display:grid; grid-template-columns: 1fr 1fr; gap:18px; }
        @media (max-width: 980px){ .sc-grid{ grid-template-columns:1fr; } }
        .sc-panel { background:var(--panel); border:1px solid var(--line); border-radius:var(--radius); padding:24px; }
        .sc-date { display:flex; align-items:center; justify-content:space-between; gap:12px; }
        .sc-when { font-family:"Iowan Old Style",Palatino,Georgia,serif; font-size:26px; }
        .sc-chip { font-size:11px; letter-spacing:.08em; text-transform:uppercase; padding:5px 10px;
          border-radius:999px; border:1px solid var(--line-strong); color:var(--muted); }
        .sc-chip.alert { border-color:var(--accent); color:var(--accent); background:var(--accent-soft); }
        .sc-chip.bloom { border-color:var(--red); color:var(--red); background:#f7e7e5; }
        .sc-readings { display:grid; grid-template-columns:1fr 1fr; gap:18px; margin:22px 0 4px; }
        .sc-num { font-size:38px; font-weight:600; letter-spacing:-1px; font-variant-numeric:tabular-nums; }
        .sc-num span { font-size:15px; font-weight:400; color:var(--muted); letter-spacing:0; }
        .sc-num.over { color:var(--red); }
        .sc-cap { font-size:11.5px; color:var(--muted); line-height:1.45; margin-top:2px; }
        .sc-note { font-size:14.5px; color:var(--text-soft); margin:14px 0 0; }
        .sc-action { font-size:13.5px; margin:14px 0 0; padding:12px 14px; border-left:2px solid var(--accent);
          background:var(--accent-soft); border-radius:0 8px 8px 0; color:var(--text-soft); }
        .sc-chart { background:var(--panel); border:1px solid var(--line); border-radius:var(--radius); padding:22px 24px; }
        .sc-chart-head { display:flex; justify-content:space-between; font-size:11px; letter-spacing:.09em;
          text-transform:uppercase; color:var(--muted); }
        .sc-second { margin-top:26px; }
        .sc-legend { display:flex; align-items:center; gap:6px; text-transform:none; letter-spacing:0; font-size:11.5px; }
        .k-alert { width:14px; height:0; border-top:2px dashed var(--accent); display:inline-block; }
        .sc-bars { position:relative; height:132px; display:flex; align-items:flex-end; gap:3px; margin:16px 0 0;
          border-bottom:1px solid var(--line-strong); }
        .sc-thresh { position:absolute; left:0; right:0; border-top:1px dashed var(--accent); opacity:.8; }
        .sc-bar { flex:1; background:var(--line-strong); border:0; border-radius:2px 2px 0 0; padding:0;
          cursor:pointer; transition:background .15s, opacity .15s; min-height:2px; }
        .sc-bar:hover { background:var(--muted); }
        .sc-bar.is-alert { background:var(--accent); }
        .sc-bar.is-bloom { background:#8c4b42; }
        .sc-bar.is-now { outline:2px solid var(--text); outline-offset:1px; }
        .sc-axis { position:relative; height:20px; margin-top:6px; }
        .sc-axis span { position:absolute; transform:translateX(-50%); font-size:10.5px; color:var(--muted);
          white-space:nowrap; }
        .sc-spark { width:100%; height:74px; margin-top:12px; display:block; overflow:visible; }
        .sc-log { list-style:none; padding:0; margin:22px 0 0; border-top:1px solid var(--line); }
        .sc-log li { border-bottom:1px solid var(--line); }
        .sc-log button { width:100%; display:grid; grid-template-columns:64px 58px 1fr 62px; gap:14px;
          align-items:center; padding:9px 4px; background:none; border:0; font:inherit; cursor:pointer;
          color:var(--muted); font-variant-numeric:tabular-nums; }
        .sc-log li.on button { background:var(--panel-soft); color:var(--text); }
        .sc-log li.alert button .sc-log-p { color:var(--accent); font-weight:600; }
        .sc-log li.bloom button .sc-log-p { color:var(--red); }
        .sc-log-date { font-size:12.5px; }
        .sc-log-p { font-size:13px; }
        .sc-log-bar { height:5px; background:var(--panel-soft); border-radius:3px; overflow:hidden; }
        .sc-log-bar i { display:block; height:100%; background:var(--line-strong); }
        .sc-log li.alert .sc-log-bar i { background:var(--accent); }
        .sc-log li.bloom .sc-log-bar i { background:#8c4b42; }
        .sc-log-chl { font-size:12.5px; text-align:right; }
        .stat-row { display:grid; grid-template-columns:repeat(4,1fr); gap:18px; margin:30px 0 6px; }
        @media (max-width: 820px){ .stat-row{ grid-template-columns:repeat(2,1fr);} }
        .note-box { border:1px solid var(--line-strong); background:var(--panel-soft);
          border-radius:var(--radius); padding:18px 22px; font-size:12.5px; color:var(--muted); line-height:1.65; }
      `}</style>

      <div className="top">
        <div>
          <div className="brand">
            <h1 className="title">BloomShield</h1>
            <span className="tag">Scenario</span>
          </div>
          <p className="sub">
            A real event from the held-out record, replayed the way the plant would have
            seen it: one reading a day, and a decision that gets easier to make as the
            water changes.
          </p>
        </div>
        <Link href="/" className="tag">← Back to the dashboard</Link>
      </div>

      <h2 style={{ fontFamily: '"Iowan Old Style", Palatino, Georgia, serif', fontSize: 34,
                   fontWeight: 600, letterSpacing: "-0.6px", margin: "34px 0 10px" }}>
        Six days before the bloom
      </h2>
      <p style={{ fontSize: 15.5, color: "var(--text-soft)", maxWidth: 760, margin: 0 }}>
        In November 2025 chlorophyll at the Newport Beach pier rose from 0.5 to 44 µg/L in
        two weeks. The model had crossed its operating point on 7 November — six days
        before the first bloom day — and stayed above it through the rise.
      </p>

      <div className="stat-row">
        <div className="card">
          <h3>Lead time</h3>
          <div className="big">6 <span className="unit">days</span></div>
          <div className="small">First alert to first bloom day</div>
        </div>
        <div className="card">
          <h3>Peak probability</h3>
          <div className="big">99<span className="unit">%</span></div>
          <div className="small">On 11 November, two days before onset</div>
        </div>
        <div className="card">
          <h3>Peak chlorophyll</h3>
          <div className="big">44.1 <span className="unit">µg/L</span></div>
          <div className="small">Against a seasonal threshold of 22.3</div>
        </div>
        <div className="card">
          <h3>Operating point</h3>
          <div className="big">9<span className="unit">%</span></div>
          <div className="small">From an illustrative cost pair; see the note below</div>
        </div>
      </div>

      <Scenario />

      <div className="grid g3" style={{ marginTop: 26 }}>
        <div className="card">
          <h3>What the six days bought</h3>
          <h4>Pretreatment</h4>
          <p className="small">
            Coagulant and filter runs are set by shift, not by the hour. Knowing on the 7th
            means the ramp is in place before the cells arrive, instead of after the first
            membrane-pressure excursion.
          </p>
        </div>
        <div className="card">
          <h3>&nbsp;</h3>
          <h4>Water</h4>
          <p className="small">
            A plant can pull from storage or from a second intake for a few days. It cannot
            do it for a few hours, which is the notice a turbidity alarm gives.
          </p>
        </div>
        <div className="card">
          <h3>&nbsp;</h3>
          <h4>The decision itself</h4>
          <p className="small">
            The value is not the number on the screen. It is that the number arrives while
            the choice is still open, and that it is written down with the data behind it.
          </p>
        </div>
      </div>

      <div className="note-box" style={{ marginTop: 26 }}>
        <strong style={{ color: "var(--text-soft)" }}>What this is, and is not.</strong>{" "}
        The event falls inside the 572-day holdout, so the model never saw it during
        training. Probabilities are the shipped model's output for that day; they are not
        back-fitted for the demo. The station is a pier, not an intake, and chlorophyll is
        a proxy for algal load, not a toxicity measurement — the bloom is a chlorophyll
        event, not a confirmed harmful-species event. The 9% operating point corresponds to
        an illustrative cost pair; a real plant supplies its own, and the operating point
        moves with it. Read the full method, the baselines and the failures in the paper.
      </div>

      <p className="small" style={{ marginTop: 22 }}>
        Source: SCCOOS/CALOOS Newport Beach pier record, aggregated to daily means. Model:
        gradient-boosted trees trained through 11 August 2024, evaluated on the following
        572 days.
      </p>
    </main>
  );
}
