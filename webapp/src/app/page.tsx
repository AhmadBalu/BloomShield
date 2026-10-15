"use client";

import { useCallback, useEffect, useState } from "react";
import { LineChart } from "./components/LineChart";

type Api = any;

export default function Home() {
  const [data, setData] = useState<Api | null>(null);
  const [loading, setLoading] = useState(true);
  const [err, setErr] = useState<string | null>(null);

  const load = useCallback(async () => {
    setLoading(true); setErr(null);
    try {
      const r = await fetch("/api/predict?days=400", { cache: "no-store" });
      const j = await r.json();
      if (!j.ok) throw new Error(j.errors?.join("; ") || `HTTP ${r.status}`);
      setData(j);
    } catch (e: any) { setErr(e.message); } finally { setLoading(false); }
  }, []);

  useEffect(() => { load(); }, [load]);

  if (loading && !data) return <div className="wrap"><p className="small">Fetching live station + satellite data…</p></div>;
  if (err && !data) return (
    <div className="wrap">
      <div className="card err"><h3>Live data unavailable</h3><p className="small">{err}</p>
      <button className="refresh" onClick={load}>Retry</button></div>
    </div>
  );

  const p = data.prediction;
  const tier = p.tier as "QUIET" | "WATCH" | "PREPARE" | "ACT";
  const tierColor = { QUIET: "#27ae60", WATCH: "#f1c40f", PREPARE: "#e67e22", ACT: "#c0392b" }[tier];
  const tierHeadline = {
    QUIET: "NORMAL", WATCH: "WATCH — conditions building", PREPARE: "PREPARE — elevated severity profile", ACT: "ACT NOW",
  }[tier];

  const hist = data.prediction.history as { date: string; chl: number | null; prob: number }[];
  const chlSeries = hist.map((h) => ({ x: h.date, y: h.chl }));
  const probSeries = hist.map((h) => ({ x: h.date, y: h.prob }));
  const sat = (data.satellite ?? []) as { date: string; mean: number | null; max: number | null; n: number }[];

  return (
    <div className="wrap">
      <div className="header">
        <div>
          <h1 className="title">BloomShield</h1>
          <div className="sub">
            Harmful algal bloom onset forecast · Newport Beach Pier (live SCCOOS/CALOOS) → Carlsbad SWRO corridor (35 km)
          </div>
        </div>
        <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
          <span className="badge">research prototype</span>
          {data.dataMode === "fallback" && (
            <span className="badge" style={{ color: "#e67e22", borderColor: "#e67e22" }}>snapshot data</span>
          )}
          <span className="badge" style={{ color: tierColor, borderColor: tierColor }}>{tier}</span>
          <button className="refresh" onClick={load}>{loading ? "Refreshing…" : "Refresh"}</button>
        </div>
      </div>

      {/* status banner */}
      <div className="banner" style={{ background: `linear-gradient(90deg, ${tierColor}22, transparent)`, borderColor: `${tierColor}66`, marginTop: 18 }}>
        <h2 style={{ color: tierColor }}>{tierHeadline}</h2>
        <p className="small" style={{ fontSize: 14, color: "#cfd9e8", maxWidth: 900 }}>
          {tier === "QUIET" && "No bloom signal inside the 7-day window. Routine monitoring."}
          {tier === "WATCH" && `Bloom conditions developing. Predicted peak ${p.severityPeak.toFixed(0)} µg/L — below the major-event profile. Monitor; no action yet.`}
          {tier === "PREPARE" && `Bloom building with a major-event profile. Predicted peak ${p.severityPeak.toFixed(0)} µg/L. In blind testing this profile became a major event 77% of the time — start pretreatment checks.`}
          {tier === "ACT" && `Action threshold crossed (CUSUM ${p.cusum.toFixed(2)}). Predicted peak ${p.severityPeak.toFixed(0)} µg/L. This signal was correct 3 of 4 times historically, 2–6 days ahead of the largest events.`}
        </p>
        <div className="pillrow">
          <span className="pill">model date {p.date}</span>
          {p.lastReading && (
            <span className="pill" style={p.staleDays && p.staleDays > 3 ? { color: "#e67e22", borderColor: "#e67e22" } : {}}>
              latest pier reading {p.lastReading.date}
              {p.staleDays !== null && p.staleDays > 3 ? ` · feed ${p.staleDays} days behind` : ""}
            </span>
          )}
          <span className="pill">station days {data.stationDays}</span>
          <span className="pill">station coverage {(data.stationCoverage * 100).toFixed(0)}%</span>
          <span className="pill">{p.watchDays}/7 days above watch</span>
          <span className="pill">generated {new Date(data.generatedAt).toUTCString().slice(17, 22)} UTC</span>
        </div>
      </div>

      {/* KPIs */}
      <div className="grid g4" style={{ marginTop: 16 }}>
        <div className="card">
          <h3>Onset probability (7-day)</h3>
          <div className="big" style={{ color: p.probability > 0.09 ? "#f1c40f" : "#e8eef7" }}>
            {(p.probability * 100).toFixed(1)}%
          </div>
          <div className="small">watch threshold {(data.thresholds.watch * 100).toFixed(0)}% · base rate ~17%</div>
        </div>
        <div className="card">
          <h3>Predicted peak (10 days)</h3>
          <div className="big">{p.severityPeak.toFixed(0)} <span style={{ fontSize: 15, color: "#93a4bd" }}>µg/L</span></div>
          <div className="small">major ≥35 · medium 15–35 · prepare tier ≥20</div>
        </div>
        <div className="card">
          <h3>Latest pier reading</h3>
          <div className="big">
            {p.lastReading?.chl !== null && p.lastReading?.chl !== undefined ? `${Number(p.lastReading.chl).toFixed(2)}` : "—"}{" "}
            <span style={{ fontSize: 15, color: "#93a4bd" }}>µg/L chl</span>
          </div>
          <div className="small">
            {p.lastReading ? `${p.lastReading.date} · ` : ""}seasonal p90 {p.p90Today.toFixed(1)} · water{" "}
            {p.lastReading?.temp !== null && p.lastReading?.temp !== undefined ? `${Number(p.lastReading.temp).toFixed(1)}°C` : "—"}
          </div>
        </div>
        <div className="card">
          <h3>Action statistic (CUSUM)</h3>
          <div className="big" style={{ color: p.cusum > data.thresholds.act_cusum_h ? "#c0392b" : "#e8eef7" }}>
            {p.cusum.toFixed(2)}
          </div>
          <div className="small">fires above {data.thresholds.act_cusum_h} (drift {data.thresholds.act_cusum_drift})</div>
        </div>
      </div>

      {/* charts */}
      <div className="grid g2" style={{ marginTop: 16 }}>
        <div className="card">
          <h3>Chlorophyll at the pier — with the bloom threshold</h3>
          <LineChart series={chlSeries} threshold={p.p90Today} thresholdLabel={`seasonal p90 = ${p.p90Today.toFixed(1)}`} color="#4dd4ac" logScale />
          <div className="small">log scale · daily median fluorometer readings (≥12 samples/day), live from CALOOS ERDDAP</div>
        </div>
        <div className="card">
          <h3>Onset probability (model output)</h3>
          <LineChart series={probSeries} threshold={data.thresholds.watch} thresholdLabel={`watch ${(data.thresholds.watch * 100).toFixed(0)}%`} color="#4da3ff" />
          <div className="small">same model as the documented POC · GBM exported to JSON, running in this app (JS)</div>
        </div>
      </div>

      {/* satellite + toxicity */}
      <div className="grid g3" style={{ marginTop: 16 }}>
        <div className="card">
          <h3>Satellite (Sentinel-3A OLCI) — monitoring layer</h3>
          {sat.length === 0 ? <div className="small">no recent passes (cloud/coverage)</div> : (
            <table>
              <thead><tr><th>date</th><th>mean</th><th>max</th><th>px</th></tr></thead>
              <tbody>
                {sat.slice(-6).reverse().map((s) => (
                  <tr key={s.date}><td className="mono">{s.date}</td><td>{s.mean?.toFixed(2)}</td><td>{s.max?.toFixed(2)}</td><td>{s.n}</td></tr>
                ))}
              </tbody>
            </table>
          )}
          <div className="small" style={{ marginTop: 8 }}>
            Display + climatology only — we measured that satellite-only data cannot carry the daily onset forecast.
          </div>
        </div>
        <div className="card">
          <h3>NOAA C-HARM — toxicity context</h3>
          <div className="big">
            {data.harm?.value !== null && data.harm?.value !== undefined
              ? `${(Number(data.harm.value) * 100).toFixed(0)}%`
              : "—"}
          </div>
          <div className="small">
            Pseudo-nitzschia probability (NOAA C-HARM nowcast{data.harm?.date ? `, ${data.harm.date}` : ""}).
            Magnitude ≠ harm: toxicity is the layer that converts a size forecast into a shutdown forecast.
          </div>
        </div>
        <div className="card">
          <h3>Model quality (blind holdout)</h3>
          <table>
            <tbody>
              <tr><td>onset AUC</td><td className="mono">{data.model.onset_auc}</td></tr>
              <tr><td>precision @ watch</td><td className="mono">{data.model.onset_precision_at_9}</td></tr>
              <tr><td>recall @ watch</td><td className="mono">{data.model.onset_recall_at_9}</td></tr>
              <tr><td>severity R² (log)</td><td className="mono">{data.model.severity_r2_log}</td></tr>
              <tr><td>severity rank corr</td><td className="mono">{data.model.severity_spearman}</td></tr>
            </tbody>
          </table>
          <div className="small" style={{ marginTop: 8 }}>
            Trained on 2013–2024 pier history; holdout never touched. Full champion model (HistGB) scores AUC 0.887 —
            this app runs an equivalent GBM exported to JSON for in-app inference.
          </div>
        </div>
      </div>

      {data.errors?.length > 0 && (
        <div className="card err" style={{ marginTop: 16 }}>
          <h3>Partial data</h3>
          <div className="small">{data.errors.join(" · ")}</div>
        </div>
      )}

      <div className="foot">
        <b>What this is.</b> A live research prototype of the plant-facing dashboard: it pulls the real SCCOOS/CALOOS pier
        fluorometer, satellite chlorophyll (Sentinel-3A OLCI) and CMEMS-based sea-surface temperature, computes the same
        features the documented California model uses, and runs the exported model <i>inside this app</i> (no Python service).
        <br /><br />
        <b>Honest limits.</b> Research prototype, not a control system. The model predicts bloom <i>onset</i>, not toxicity;
        satellite data is a monitoring layer only (we falsified its use for daily onset); the pier is 35 km from the plant
        intake; local pilot data will shift these numbers. Every figure on this page traces to a measured holdout.
        <br /><br />
        Sources: CALOOS/SCCOOS ERDDAP · NOAA CoastWatch (S3A OLCI, C-HARM v3.1) · Open-Meteo marine (CMEMS SST).
      </div>
    </div>
  );
}