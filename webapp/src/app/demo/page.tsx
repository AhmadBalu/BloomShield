import Link from "next/link";
import Scenario from "./Scenario";

export const metadata = {
  title: "Scenario — November 2025, Newport Beach | BloomShield",
  description:
    "A held-out bloom event replayed day by day on the coast where it happened: when the alert fired, how the probability moved, and what six days of notice is worth.",
};

const STATS: [string, string][] = [
  ["6 days", "first alert to onset"],
  ["99%", "peak probability, 11 Nov"],
  ["44.1 µg/L", "peak chlorophyll"],
  ["9%", "operating point"],
];

export default function DemoPage() {
  return (
    <main className="wrap">
      <style>{`
        .sc { margin-top: 26px; }
        .sc-mapwrap { position:relative; height:430px; border:1px solid var(--line);
          border-radius:var(--radius); overflow:hidden; background:var(--panel-soft); }
        .sc-map { position:absolute; inset:0; z-index:0; background:#eceae3; }
        .pier-pin span { display:block; width:26px; height:26px; }
        .pier-pin span i { display:block; width:14px; height:14px; margin:6px; border-radius:50%;
          background:var(--c); box-shadow:0 0 0 5px rgba(201,100,66,.22), 0 0 0 1px rgba(0,0,0,.15); }
        .sc-overlay { position:absolute; top:18px; left:18px; z-index:500; min-width:196px;
          background:rgba(255,255,255,.95); backdrop-filter:blur(8px); border:1px solid var(--line);
          border-radius:12px; padding:16px 18px 15px; }
        .sc-odate { font-size:12px; letter-spacing:.09em; text-transform:uppercase; color:var(--muted); }
        .sc-op { font-size:46px; font-weight:600; letter-spacing:-1.6px; line-height:1.05;
          font-variant-numeric:tabular-nums; margin-top:4px; }
        .sc-op span { font-size:18px; font-weight:400; color:var(--muted); letter-spacing:0; margin-left:2px; }
        .sc-ocap { font-size:11.5px; color:var(--muted); line-height:1.4; max-width:170px; margin-bottom:10px; }
        .sc-overlay.alert .sc-op { color:var(--accent); }
        .sc-overlay.bloom .sc-op { color:var(--red); }
        .sc-chip { display:inline-block; font-size:10.5px; letter-spacing:.09em; text-transform:uppercase;
          padding:4px 9px; border-radius:999px; border:1px solid var(--line-strong); color:var(--muted); }
        .sc-chip.alert { border-color:var(--accent); color:var(--accent); background:var(--accent-soft); }
        .sc-chip.bloom { border-color:var(--red); color:var(--red); background:#f7e7e5; }
        .sc-placard { position:absolute; bottom:14px; left:18px; z-index:500; font-size:10.5px;
          letter-spacing:.1em; text-transform:uppercase; color:var(--text-soft);
          background:rgba(255,255,255,.92); padding:5px 10px; border-radius:6px; border:1px solid var(--line); }
        .sc-controls { display:flex; align-items:center; gap:16px; margin:16px 0 0; flex-wrap:wrap; }
        .sc-play { font:inherit; font-size:13px; padding:9px 16px; border-radius:999px;
          border:1px solid var(--line-strong); background:var(--panel); color:var(--text); cursor:pointer; }
        .sc-play:hover { border-color:var(--accent); color:var(--accent); }
        .sc-step { width:34px; height:34px; border-radius:50%; border:1px solid var(--line-strong);
          background:var(--panel); color:var(--text-soft); font-size:17px; line-height:1; cursor:pointer;
          display:grid; place-items:center; }
        .sc-step:hover { border-color:var(--accent); color:var(--accent); }
        .sc-range { flex:1; min-width:200px; accent-color:var(--accent); }
        .sc-count { font-size:12px; color:var(--muted); font-variant-numeric:tabular-nums; }
        .sc-row { display:grid; grid-template-columns:1fr; gap:18px; margin-top:20px; }
        @media (max-width:980px){ .sc-row{ grid-template-columns:1fr; } .sc-mapwrap{ height:360px; } }
        .sc-chart { background:var(--panel); border:1px solid var(--line); border-radius:var(--radius); padding:20px 22px; }
        .sc-chart-head { display:flex; justify-content:space-between; align-items:center; gap:10px;
          font-size:11px; letter-spacing:.09em; text-transform:uppercase; color:var(--muted); }
        .sc-legend { display:flex; align-items:center; gap:6px; text-transform:none; letter-spacing:0; font-size:11.5px; }
        .k-alert { width:14px; height:0; border-top:2px dashed var(--accent); display:inline-block; }
        .sc-area { width:100%; height:196px; margin-top:10px; display:block; }
        .sc-svgtext { font-size:10px; fill:var(--muted); }
        .sc-xaxis { display:flex; justify-content:space-between; font-size:10.5px; color:var(--muted); margin-top:2px; }
        .sc-note { font-size:14px; color:var(--text-soft); margin:14px 0 0; }
        .sc-action { font-size:13px; margin:12px 0 0; padding:11px 13px; border-left:2px solid var(--accent);
          background:var(--accent-soft); border-radius:0 8px 8px 0; color:var(--text-soft); }
        .sc-maplegend { position:absolute; top:18px; right:18px; z-index:500; display:flex; align-items:center; gap:7px;
          font-size:10.5px; letter-spacing:.04em; color:var(--text-soft); background:rgba(255,255,255,.92);
          border:1px solid var(--line); border-radius:999px; padding:5px 11px; max-width:230px; line-height:1.3; }
        .sc-maplegend i { width:9px; height:9px; border-radius:50%; background:var(--accent); opacity:.55; flex:none; }
        .sc-log { list-style:none; padding:0; margin:22px 0 0; border-top:1px solid var(--line); }
        .sc-log li { border-bottom:1px solid var(--line); }
        .sc-log button { width:100%; display:grid; grid-template-columns:70px 62px 1fr 84px; gap:14px;
          align-items:center; padding:8px 4px; background:none; border:0; font:inherit; cursor:pointer;
          color:var(--muted); font-variant-numeric:tabular-nums; text-align:left; }
        .sc-log li.on button { background:var(--panel-soft); color:var(--text); }
        .sc-log li.alert button .sc-log-p { color:var(--accent); font-weight:600; }
        .sc-log li.bloom button .sc-log-p { color:var(--red); font-weight:600; }
        .sc-log-date { font-size:12.5px; }
        .sc-log-p { font-size:13px; }
        .sc-log-bar { height:4px; background:var(--panel-soft); border-radius:3px; overflow:hidden; }
        .sc-log-bar i { display:block; height:100%; background:var(--line-strong); }
        .sc-log li.alert .sc-log-bar i { background:var(--accent); }
        .sc-log li.bloom .sc-log-bar i { background:#8c4b42; }
        .sc-log-chl { font-size:12px; text-align:right; }
        .note-box { border:1px solid var(--line-strong); background:var(--panel-soft);
          border-radius:var(--radius); padding:18px 22px; font-size:12.5px; color:var(--muted); line-height:1.65; }
        @media (max-width:640px){ .sc-overlay{ min-width:0; right:18px; } .sc-op{ font-size:38px; } }
      `}</style>

      <div className="top">
        <div>
          <div className="brand">
            <h1 className="title">BloomShield</h1>
            <span className="tag">Scenario</span>
          </div>
          <p className="sub">
            A real event from the held-out record, replayed one day at a time on the coast
            where it happened.
          </p>
        </div>
        <Link href="/" className="tag">← Back</Link>
      </div>

      <h2 style={{ fontFamily: '"Iowan Old Style", Palatino, Georgia, serif', fontSize: 40,
                   fontWeight: 600, letterSpacing: "-1px", margin: "30px 0 12px", maxWidth: 720 }}>
        Six days before the bloom
      </h2>
      <p style={{ fontSize: 16, color: "var(--text-soft)", maxWidth: 720, margin: 0 }}>
        In November 2025 chlorophyll at the Newport Beach pier went from 0.5 to 44 µg/L in two
        weeks. The model crossed its operating point on 7 November — six days before the first
        bloom day — and stayed above it through the rise.
      </p>

      <div style={{ display: "flex", gap: 40, flexWrap: "wrap", margin: "22px 0 0" }}>
        {STATS.map(([v, l]) => (
          <div key={l}>
            <div style={{ fontSize: 22, fontWeight: 600, letterSpacing: "-0.4px",
                          fontVariantNumeric: "tabular-nums" }}>{v}</div>
            <div style={{ fontSize: 11.5, color: "var(--muted)" }}>{l}</div>
          </div>
        ))}
      </div>

      <Scenario />

      <div className="grid g3" style={{ marginTop: 26 }}>
        <div className="card">
          <h3>What the six days bought</h3>
          <h4>Pretreatment</h4>
          <p className="small">
            Coagulant and filter runs are set by shift, not by the hour. Knowing on the 7th
            means the ramp is in place before the cells arrive, not after the first
            membrane-pressure excursion.
          </p>
        </div>
        <div className="card">
          <h3>&nbsp;</h3>
          <h4>Water</h4>
          <p className="small">
            A plant can draw from storage or a second intake for a few days. It cannot do it
            for a few hours — which is the notice a turbidity alarm gives.
          </p>
        </div>
        <div className="card">
          <h3>&nbsp;</h3>
          <h4>The decision itself</h4>
          <p className="small">
            The value is not the number on the screen. It is that the number arrives while the
            choice is still open, and that it is written down with the data behind it.
          </p>
        </div>
      </div>

      <div className="note-box" style={{ marginTop: 26 }}>
        <strong style={{ color: "var(--text-soft)" }}>What this is, and is not.</strong>{" "}
        The event falls inside the 572-day holdout, so the model never saw it during training.
        Probabilities are the shipped model's output for that day, not back-fitted for the demo.
        The station is a pier, not an intake; chlorophyll is a proxy for algal load, not a
        toxicity measurement, so this is a chlorophyll event rather than a confirmed
        harmful-species event. The 9% point corresponds to an illustrative cost pair — a real
        plant supplies its own and the point moves with it.
      </div>

      <p className="small" style={{ marginTop: 22 }}>
        Source: SCCOOS/CALOOS Newport Beach pier record, daily means. Model: gradient-boosted
        trees trained through 11 August 2024, evaluated on the following 572 days.
      </p>
    </main>
  );
}
