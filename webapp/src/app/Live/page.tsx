"use client";

import { useCallback, useEffect, useState } from "react";
import { LineChart } from "../components/LineChart";
import { CoastMap } from "../components/CoastMap";
import { BloomHistory, type SiteHistory } from "../components/BloomHistory";
import climatology from "../../../public/box_climatology.json";
import { HistorySlider, SLIDER_STOPS, LIVE_INDEX } from "../components/HistorySlider";

type Api = any;
type TabKey = "overview" | "map" | "history" | "plant";

const TIER_COLOR: Record<string, string> = {
  QUIET: "#4a7a5c", WATCH: "#b07d2b", PREPARE: "#c96442", ACT: "#a8443a",
};

export default function Home() {
  const [data, setData] = useState<Api | null>(null);
  const [loading, setLoading] = useState(true);
  const [err, setErr] = useState<string | null>(null);
  const [tab, setTab] = useState<TabKey>("overview");
  const [mapDate, setMapDate] = useState<string | null>(null);
  const [histIdx, setHistIdx] = useState<number>(LIVE_INDEX);      // LIVE_INDEX = "past 90 d"
  const [yearBundle, setYearBundle] = useState<any | null>(null);
  const [yearDay, setYearDay] = useState<string | null>(null);
  const [yearLoading, setYearLoading] = useState(false);

  const load = useCallback(async () => {
    setLoading(true); setErr(null);
    try {
      const r = await fetch("/api/predict?days=300&mapdays=90", { cache: "no-store" });
      const j = await r.json();
      if (!j.ok) throw new Error(j.errors?.join("; ") || `HTTP ${r.status}`);
      setData(j);
    } catch (e: any) { setErr(e.message); } finally { setLoading(false); }
  }, []);

  useEffect(() => { load(); }, [load]);

  useEffect(() => {
    if (histIdx === LIVE_INDEX) { setYearBundle(null); setYearDay(null); return; }
    const year = SLIDER_STOPS[histIdx];
    setYearLoading(true);
    fetch(`/sat_years/${year}.json`, { cache: "force-cache" })
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`no bundle for ${year}`))))
      .then((j) => { setYearBundle(j); setYearDay(null); })
      .catch(() => setYearBundle(null))
      .finally(() => setYearLoading(false));
  }, [histIdx]);

  if (loading && !data) {
    return (
      <div className="wrap">
        <div className="card">
          <h4>Loading</h4>
          <p className="small">Fetching the live pier series (SCCOOS/CALOOS), satellite passes, sea-surface temperature and the NOAA C-HARM toxicity nowcast…</p>
        </div>
      </div>
    );
  }
  if (err && !data) {
    return (
      <div className="wrap">
        <div className="card err"><h4>Live data unavailable</h4>
          <p className="small">{err}</p>
          <button className="refresh" onClick={load}>Retry</button>
        </div>
      </div>
    );
  }

  const p = data.prediction;
  const tier = p.tier as string;
  const color = TIER_COLOR[tier] ?? "#4a7a5c";
  const headline: Record<string, string> = {
    QUIET: "Normal", WATCH: "Watch — conditions building",
    PREPARE: "Prepare — major-bloom profile", ACT: "Act now",
  };
  const narr: Record<string, string> = {
    QUIET: "No bloom signal inside the 7-day forecast window. Routine monitoring.",
    WATCH: `Bloom conditions are developing. Predicted peak ${p.severityPeak.toFixed(0)} µg/L — below the major-event profile. Monitor; no action yet.`,
    PREPARE: `A bloom is building with the profile that preceded major events. Predicted peak ${p.severityPeak.toFixed(0)} µg/L. Begin pretreatment checks.`,
    ACT: `The action threshold has been crossed. Predicted peak ${p.severityPeak.toFixed(0)} µg/L. 73% of past dispatch episodes preceded a bloom (8 of 11), with 2–6 days of lead on the largest events.`,
  };

  const hist = p.history as { date: string; chl: number | null; prob: number }[];
  const chlSeries = hist.map((h) => ({ x: h.date, y: h.chl }));
  const probSeries = hist.map((h) => ({ x: h.date, y: h.prob }));
  const sat = (data.satellite ?? []) as { date: string; mean: number | null; max: number | null; n: number }[];
  const passes = (data.map?.passes ?? []) as { date: string; n: number; mean: number; max: number }[];
  const hotspots = (data.map?.hotspots ?? []) as { lat: number; lon: number; chl: number; date: string }[];
  const blooms = (data.map?.blooms ?? []) as { id: string; date: string; lat: number; lon: number; peak: number; mean: number; pixels: number; radiusKm: number; distanceToIntakeKm: number; trend: "closing" | "opening" | "steady"; seasonalRatio: number }[];
  // ---------- satellite history slider: live 90-day window OR an archived year ----------
  const liveView = histIdx === LIVE_INDEX;
  const km = (a: number, b: number, c: number, d: number) => {
    const R = 6371, dLat = ((c - a) * Math.PI) / 180, dLon = ((d - b) * Math.PI) / 180;
    const la1 = (a * Math.PI) / 180, la2 = (c * Math.PI) / 180;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(la1) * Math.cos(la2) * Math.sin(dLon / 2) ** 2;
    return 2 * R * Math.asin(Math.sqrt(h));
  };
  const INTAKE = { lat: 33.14, lon: -117.34 };
  const yb = yearBundle as any | null;
  const busyDays: any[] = yb ? [...yb.days].sort((a, b) => b.max - a.max).slice(0, 12) : [];
  const selDay: any = yb ? (yearDay ? yb.days.find((d: any) => d.d === yearDay) ?? busyDays[0] : busyDays[0]) : null;
  const yRegion = yb?.region ?? (data.map?.region as any);
  const yHotspots = selDay
    ? (selDay.hot ?? []).map((h: number[]) => ({ lat: h[0], lon: h[1], chl: h[2], date: selDay.d }))
    : [];
  const yBlooms = selDay
    ? (selDay.patches ?? []).map((pt: any, i: number) => ({
        id: `${selDay.d}-${i}`, date: selDay.d, lat: pt.lat, lon: pt.lon, peak: pt.peak, mean: pt.mean,
        pixels: pt.pixels, radiusKm: pt.radiusKm, trend: "steady" as const,
        distanceToIntakeKm: Number(km(pt.lat, pt.lon, INTAKE.lat, INTAKE.lon).toFixed(1)),
      }))
    : [];
  const yearPatches: any[] = yb
    ? yb.days.flatMap((d: any) => (d.patches ?? []).map((pt: any) => ({ ...pt, date: d.d })))
        .sort((a: any, b: any) => b.peak - a.peak)
    : [];
  const yearMonthMeans: Record<string, number> = yb?.monthMean ?? {};
  const monthBars = liveView
    ? Object.entries(climatology.monthly as Record<string, { mean: number; max: number; n: number }>)
        .sort((a, b) => a[0].localeCompare(b[0]))
        .map(([m, v]) => ({ m, mean: v.mean, title: `${m}: mean ${v.mean} µg/L · max ${v.max} · ${v.n} pixels` }))
    : Object.keys(yearMonthMeans).sort().map((m) => ({ m, mean: yearMonthMeans[m], title: `${m}: mean ${yearMonthMeans[m]} µg/L` }));

  const spikes = (data.map?.spikes ?? []) as { date: string; lat: number; lon: number; chl: number; seasonalRatio: number; distanceToIntakeKm: number }[];
  const region = data.map?.region as { latMin: number; latMax: number; lonMin: number; lonMax: number } | undefined;
  const drift = (data.drift ?? []) as {
    patchId: string; startLat: number; startLon: number; bearingDeg: number; speedKmDay: number;
    path: { hours: number; lat: number; lon: number; distanceToIntakeKm: number }[];
    envelope: { hours: number; low: [number, number]; high: [number, number] }[];
    distanceNowKm: number; distance24Km: number; distance72Km: number;
    approaching: boolean; etaHours: number | null; note: string;
  }[];
  const patchById = Object.fromEntries(blooms.map((b) => [b.id, b]));
  const detection = data.map?.detection as { threshold: number; oceanP95: number; oceanPixels: number } | null;
  const windowDays = (data.windowDays as number) ?? 90;
  const sites = (data.history?.sites ?? {}) as Record<string, SiteHistory>;

  const kpis = [
    { label: "Onset probability (7-day)", value: `${(p.probability * 100).toFixed(1)}%`, note: `watch threshold ${(data.thresholds.watch * 100).toFixed(0)}% · base rate ≈17%`, hot: p.probability > data.thresholds.watch },
    { label: "Predicted peak (10 days)", value: `${p.severityPeak.toFixed(0)} µg/L`, note: "major ≥35 · medium 15–35 · prepare ≥20", hot: p.severityPeak >= data.thresholds.prepare_severity_peak },
    { label: "Latest pier reading", value: p.lastReading?.chl != null ? `${Number(p.lastReading.chl).toFixed(2)} µg/L` : "—", note: `${p.lastReading?.date ?? ""} · seasonal p90 ${p.p90Today.toFixed(1)} · water ${p.lastReading?.temp != null ? `${Number(p.lastReading.temp).toFixed(1)}°C` : "—"}` },
    { label: "Action statistic (CUSUM)", value: p.cusum.toFixed(2), note: `fires above ${data.thresholds.act_cusum_h} · drift ${data.thresholds.act_cusum_drift}`, hot: p.cusum > data.thresholds.act_cusum_h },
  ];

  return (
    <div className="wrap">
      <div className="top">
        <div>
          <div className="brand">
            <h1 className="title">BloomShield</h1>
            <span className="tag">{data.dataMode === "fallback" ? "snapshot data" : "live feed"}</span>
          </div>
          <p className="sub">
            Bloom onset forecast <b>issued at Newport Beach Pier</b> — the measurement point — for the Carlsbad SWRO
            corridor. The intake itself has no sensor: this is a pier-level prediction, and transfer to the intake is
            partial (see limits). Live SCCOOS/CALOOS fluorometer, Sentinel-3A satellite chlorophyll, CMEMS sea-surface
            temperature and NOAA C-HARM toxicity nowcast — model inferred in-app.
          </p>
        </div>
        <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
          <span className="tag" style={{ color, borderColor: color }}>{tier}</span>
          <button className="refresh" onClick={load} disabled={loading}>{loading ? "Refreshing…" : "Refresh"}</button>
        </div>
      </div>

      <div className="tabs">
        {([["overview", "Overview"], ["map", "Map"], ["history", "Bloom history"], ["plant", "Plant view"]] as [TabKey, string][]).map(([k, label]) => (
          <button key={k} className={`tab ${tab === k ? "on" : ""}`} onClick={() => setTab(k)}>{label}</button>
        ))}
      </div>

      {tab === "overview" && (
        <>
          <div className="banner" style={{ borderLeft: `4px solid ${color}` }}>
            <h2 style={{ color }}><span className="dot" style={{ background: color }} />{headline[tier]}</h2>
            <p>{narr[tier]}</p>
            <div className="pills">
              <span className="pill">model date {p.date}</span>
              <span className="pill" style={{ borderColor: "var(--warn, #b8860b)" }}>prediction point: Newport Beach Pier (35 km from intake)</span>
              {p.lastReading && (
                <span className={`pill ${p.staleDays > 3 ? "warn" : ""}`}>
                  latest pier reading {p.lastReading.date}{p.staleDays > 3 ? ` · feed ${p.staleDays} days behind` : ""}
                </span>
              )}
              <span className="pill">{data.stationDays} station-days · {(data.stationCoverage * 100).toFixed(0)}% coverage</span>
              <span className="pill">{p.watchDays}/7 days above watch</span>
              <span className="pill">generated {new Date(data.generatedAt).toISOString().slice(11, 16)} UTC</span>
            </div>
          </div>

          <div className="grid g4" style={{ marginTop: 18 }}>
            {kpis.map((k) => (
              <div className="card" key={k.label}>
                <h3>{k.label}</h3>
                <div className="big" style={k.hot ? { color: "var(--accent)" } : undefined}>{k.value}</div>
                <div className="small" style={{ marginTop: 6 }}>{k.note}</div>
              </div>
            ))}
          </div>

          <div className="grid g2" style={{ marginTop: 18 }}>
            <div className="card">
              <h3>Chlorophyll at the pier</h3>
              <LineChart series={chlSeries} threshold={p.p90Today} thresholdLabel={`seasonal p90 = ${p.p90Today.toFixed(1)} µg/L`} color="#4a7a5c" logScale />
              <div className="small">Log scale. Daily medians from the live fluorometer (QC ≤ 2, ≥ 12 samples/day).</div>
            </div>
            <div className="card">
              <h3>Onset probability</h3>
              <LineChart series={probSeries} threshold={data.thresholds.watch} thresholdLabel={`watch ${(data.thresholds.watch * 100).toFixed(0)}%`} color="#3f6d9e" />
              <div className="small">Model output — in-app inference from the exported tree ensemble.</div>
            </div>
          </div>

          <div className="grid g3" style={{ marginTop: 18 }}>
            <div className="card">
              <h3>NOAA C-HARM — toxicity context</h3>
              <div className="big">{data.harm?.value != null ? `${(Number(data.harm.value) * 100).toFixed(0)}%` : "—"}</div>
              <div className="small" style={{ marginTop: 6 }}>
                Pseudo-nitzschia probability{data.harm?.date ? `, ${data.harm.date}` : ""} (NOAA C-HARM v3.1 nowcast).
                Size ≠ harm: this is the layer that turns a magnitude forecast into a shutdown forecast.
              </div>
            </div>
            <div className="card">
              <h3>Model quality (blind holdout)</h3>
              <div className="tablewrap">
<table><tbody>
                <tr><td>onset AUC</td><td className="mono">{data.model.onset_auc}</td></tr>
                <tr><td>precision @ watch</td><td className="mono">{data.model.onset_precision_at_9}</td></tr>
                <tr><td>recall @ watch</td><td className="mono">{data.model.onset_recall_at_9}</td></tr>
                <tr><td>severity R² (log)</td><td className="mono">{data.model.severity_r2_log}</td></tr>
                <tr><td>severity rank corr.</td><td className="mono">{data.model.severity_spearman}</td></tr>
              </tbody></table>
              </div>
              <div className="small" style={{ marginTop: 8 }}>This panel runs the champion model itself, exported to the browser — verified identical to the training run (max |diff| 3.5e-18 on the frozen holdout).</div>
            </div>
            <div className="card">
              <h3>Recent satellite passes</h3>
              {sat.length === 0 ? <div className="small">No recent passes (cloud or coverage).</div> : (
                <div className="tablewrap">
<table>
                  <thead><tr><th>date</th><th>mean</th><th>max</th><th>px</th></tr></thead>
                  <tbody>{sat.slice(-5).reverse().map((s) => (
                    <tr key={s.date}><td className="mono">{s.date}</td><td>{s.mean?.toFixed(2)}</td><td>{s.max?.toFixed(2)}</td><td>{s.n}</td></tr>
                  ))}</tbody>
                </table>
                </div>
              )}
              <div className="small" style={{ marginTop: 8 }}>Monitoring layer only — satellite-only data cannot carry the daily onset forecast (measured).</div>
            </div>
          </div>
        </>
      )}

      {tab === "map" && (
        <>
          <div className="card">
            <h3>Carlsbad corridor — satellite chlorophyll and the station network</h3>
            <HistorySlider value={histIdx} onChange={setHistIdx} busy={yearLoading} />

            {liveView ? (
              <div style={{ display: "flex", gap: 6, alignItems: "center", flexWrap: "wrap", marginBottom: 14 }}>
                <span className="small" style={{ marginRight: 6 }}>Pass:</span>
                <button className="tab" style={{ borderBottomColor: mapDate === null ? "var(--accent)" : "transparent", color: mapDate === null ? "var(--text)" : "var(--muted)" }}
                        onClick={() => setMapDate(null)}>past 90 d — all passes</button>
                {passes.slice(-6).map((ps) => (
                  <button key={ps.date} className="tab"
                          style={{ borderBottomColor: mapDate === ps.date ? "var(--accent)" : "transparent", color: mapDate === ps.date ? "var(--text)" : "var(--muted)" }}
                          onClick={() => setMapDate(ps.date)}>{ps.date.slice(5)}</button>
                ))}
              </div>
            ) : yb ? (
              <div style={{ marginBottom: 14 }}>
                <div style={{ display: "flex", gap: 6, alignItems: "center", flexWrap: "wrap" }}>
                  <span className="small" style={{ marginRight: 6 }}>Busiest days of {yb.year}:</span>
                  {busyDays.map((d: any) => (
                    <button key={d.d} className="tab"
                            style={{ borderBottomColor: selDay?.d === d.d ? "var(--accent)" : "transparent", color: selDay?.d === d.d ? "var(--text)" : "var(--muted)" }}
                            onClick={() => setYearDay(d.d)}>{d.d.slice(5)}</button>
                  ))}
                </div>
                <p className="small" style={{ marginTop: 8 }}>
                  {yb.days.length} passes in {yb.year} · {yearPatches.length} patches detected · detection
                  threshold {yb.detection.threshold} µg/L (3× that year&apos;s box p95 of {yb.detection.oceanP95}, floored at 2).
                  {selDay ? ` Showing ${selDay.d}: ${selDay.n} seaward pixels, mean ${selDay.mean} µg/L, max ${selDay.max}.` : ""}
                </p>
              </div>
            ) : (
              <p className="small" style={{ marginBottom: 14 }}>No archive bundle for this year.</p>
            )}

            {liveView ? (
              <CoastMap hotspots={hotspots} blooms={blooms} drift={drift} region={region} highlightDate={mapDate} />
            ) : (
              <CoastMap hotspots={yHotspots} blooms={yBlooms} drift={[]} region={yRegion} highlightDate={selDay?.d ?? null} />
            )}

            <div style={{ marginTop: 18, borderTop: "1px solid var(--line)", paddingTop: 14 }}>
              <h3 style={{ marginBottom: 10 }}>
                {liveView ? "Seasonal context — mean chlorophyll in this box, by month"
                          : `Seasonal context — mean chlorophyll in ${yb?.year ?? ""}, by month`}
              </h3>
              <div className="bars">
                {monthBars.map((b) => {
                  const peak = Math.max(...monthBars.map((x) => x.mean));
                  const now = String(new Date().getUTCMonth() + 1).padStart(2, "0");
                  return (
                    <div key={b.m} style={{ height: `${Math.max(3, (b.mean / (peak || 1)) * 100)}%`, background: liveView && b.m === now ? "var(--accent)" : undefined }}
                         title={b.title}>
                      <span>{b.m}</span>
                    </div>
                  );
                })}
              </div>
              <div style={{ height: 20 }} />
              <p className="small">
                {liveView ? <>Measured from the same masked satellite box over {climatology.period} — <b>March–April is the bloom season</b>
                (mean 1.1–1.4 µg/L, individual pixels to ~20), while <b>September–October is the annual minimum</b>
                (mean 0.25–0.29). The current month is highlighted. So an empty detection map in October is the season,
                not a broken pipeline: switch the pass buttons to a spring date to see real events, or check the bloom
                history tab for the pier record, which runs all year on the in-situ sensor.</> : <>Measured from the frozen {yb?.year} bundle for this box, same land mask and same detector. Compare it with the multi-year strip (push the slider forward to <b>past 90 d</b>) to see where the year sat inside the longer record.</>}
              </p>
            </div>
            <p className="small" style={{ marginTop: 12 }}>
              Sentinel-3A OLCI chlorophyll (300 m – 1 km), restricted to seaward pixels by our own coastline mask — the raw
              product leaves inland and land-adjacent pixels carrying valid-looking chlorophyll (measured in this box: land
              pixels averaged 21.9 µg/L against 0.21 µg/L for genuine ocean pixels), which previously produced phantom
              &ldquo;bloom patches&rdquo; over land. Detection threshold is adaptive:{" "}
              {detection ? <>3 × the local ocean p95 = <b>{detection.threshold} µg/L</b> (ocean p95 {detection.oceanP95} µg/L across {detection.oceanPixels} masked pixels)</> : "3 × local ocean p95"}.
              Patches need ≥ 4 contiguous pixels on the 0.0375° grid (≈ 4 km), and circle radius is the patch&apos;s effective extent.
              The monitored region is {region ? `${region.latMin}–${region.latMax}°N, ${Math.abs(region.lonMin)}–${Math.abs(region.lonMax)}°W (~100 × 110 km)` : "the coastal box shown"}.
              <br /><br />
              <b>What the satellite can and cannot say.</b> It is a monitoring layer: the last 5–10 km of coast stays
              invisible under the land mask, and in an oligotrophic window like the current one the whole offshore box can
              sit near 0.2 µg/L with nothing to detect. Bloom onset prediction comes from the in-situ pier series alone —
              no satellite value feeds the model.
            </p>
          </div>
          {liveView && (
          <div className="card" style={{ marginTop: 18 }}>
            <h3>Where each bloom is heading — projected paths (latest passes)</h3>
            {drift.length === 0 ? (
              <p className="small">No patch in the latest passes to project.</p>
            ) : (
              <div className="tablewrap">
<table>
                <thead>
                  <tr>
                    <th>detected</th><th>position</th><th>peak</th><th>bearing</th><th>speed</th>
                    <th>intake now</th><th>+24 h</th><th>+72 h</th><th>ETA</th><th>verdict</th>
                  </tr>
                </thead>
                <tbody>
                  {[...drift].sort((a, b) => a.distance72Km - b.distance72Km).map((d) => {
                    const b = patchById[d.patchId];
                    return (
                      <tr key={d.patchId}>
                        <td className="mono">{b?.date ?? "—"}</td>
                        <td className="mono">{d.startLat.toFixed(2)}N {Math.abs(d.startLon).toFixed(2)}W</td>
                        <td>{b ? b.peak.toFixed(1) : "—"}</td>
                        <td>{d.bearingDeg}°</td>
                        <td>{d.speedKmDay} km/day</td>
                        <td>{d.distanceNowKm} km</td>
                        <td>{d.distance24Km} km</td>
                        <td><b>{d.distance72Km} km</b></td>
                        <td>{d.etaHours ? `${d.etaHours} h` : "—"}</td>
                        <td style={{ color: d.approaching ? "var(--red)" : "var(--muted)", fontWeight: d.approaching ? 600 : 400 }}>
                          {d.approaching ? "approaching intake" : d.distance72Km > d.distanceNowKm + 2 ? "diverging" : "holding"}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
              </div>
            )}
            <p className="small" style={{ marginTop: 10 }}>
              Paths integrate the CMEMS surface current with windage at 1% of the 10 m wind rotated 25° right (northern-hemisphere
              Ekman deflection), 1-hour steps over 72 h. The shaded band on the map spans current-only to 2% / 30° — the honest
              spread, roughly ±15–20 km at 24 h, with directional skill expected around 70–75%.
              <br /><br />
              <b>Validation status:</b> we tested the paths against real pass-to-pass movement on this record. Only 6 patch pairs
              matched across consecutive passes, and observed displacement ranged 0.9–43 km/day with bearings scattered across all
              quadrants — at this patch density the matching is ambiguous and the sample is too small to certify the model. Treat
              the projected path as a planning aid (where the water is going), not as a validated forecast of this specific patch.
              The transport→pier correlation was also tested and found null, so no path output feeds the onset model.
            </p>
          </div>
          )}
          {liveView && (
          <div className="card" style={{ marginTop: 18 }}>
            <h3>Detected bloom patches (last {windowDays} days)</h3>
            {blooms.length === 0 ? (
              <p className="small">
                No patch crossed the detection threshold{detection ? ` (${detection.threshold} µg/L)` : ""} with at least
                4 contiguous seaward pixels in this window. In an oligotrophic stretch that is the correct answer — an
                empty map here is information, not a failure.
              </p>
            ) : (
              <div className="tablewrap">
<table>
                <thead>
                  <tr><th>date</th><th>peak µg/L</th><th>× seasonal mean</th><th>mean</th><th>pixels</th><th>≈radius</th><th>distance to intake</th><th>trend</th></tr>
                </thead>
                <tbody>
                  {[...blooms].sort((a, b) => b.date.localeCompare(a.date) || b.peak - a.peak).slice(0, 25).map((b) => (
                    <tr key={b.id}>
                      <td className="mono">{b.date}</td>
                      <td style={{ fontWeight: 600 }}>{b.peak.toFixed(2)}</td>
                      <td>{b.seasonalRatio}×</td>
                      <td>{b.mean.toFixed(2)}</td>
                      <td>{b.pixels}</td>
                      <td>{b.radiusKm} km</td>
                      <td>{b.distanceToIntakeKm} km</td>
                      <td style={{ color: b.trend === "closing" ? "var(--red)" : b.trend === "opening" ? "var(--green)" : "var(--muted)" }}>{b.trend}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              </div>
            )}
            <p className="small" style={{ marginTop: 10 }}>
              &ldquo;Trend&rdquo; compares each patch&apos;s distance to the intake with the nearest patch on the previous
              pass (40 km matching radius). It is a display heuristic — the transport linkage to the pier was tested and
              found null, so this is never used as a model feature.
            </p>
          </div>
          )}
          {liveView && (
          <div className="card" style={{ marginTop: 18 }}>
            <h3>Isolated spikes — high pixels that did not form a patch ({spikes.length})</h3>
            {spikes.length === 0 ? (
              <p className="small">No isolated spikes in this window.</p>
            ) : (
              <div className="tablewrap">
<table>
                <thead><tr><th>date</th><th>µg/L</th><th>× seasonal mean</th><th>position</th><th>distance to intake</th><th>reading</th></tr></thead>
                <tbody>
                  {spikes.slice(0, 12).map((s2, i) => (
                    <tr key={`${s2.date}-${i}`}>
                      <td className="mono">{s2.date}</td>
                      <td style={{ fontWeight: 600 }}>{s2.chl.toFixed(2)}</td>
                      <td>{s2.seasonalRatio}×</td>
                      <td className="mono">{s2.lat.toFixed(2)}N {Math.abs(s2.lon).toFixed(2)}W</td>
                      <td>{s2.distanceToIntakeKm} km</td>
                      <td style={{ color: "var(--muted)" }}>single pixel{s2.seasonalRatio >= 8 ? " · seasonally extreme" : ""}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              </div>
            )}
            <p className="small" style={{ marginTop: 10 }}>
              These are individually high pixels that never reached 4 contiguous neighbours. In ocean colour a lone bright
              pixel is more often adjacency, glint or cloud-edge contamination than a bloom, so they are listed but not
              counted as detections — which is why the patch count stays low. They are worth knowing about: one of them
              (2026-10-07, {spikes.find((x) => x.date === "2026-10-07")?.distanceToIntakeKm ?? "≈10"} km from the intake,
              rail 2.9 µg/L) sat at ~10× the October box mean — the kind of signal that is invisible to an absolute
              threshold in a quiet month but obvious as a seasonal anomaly.
            </p>
          </div>
          )}
          {!liveView && yb && (
            <div className="card" style={{ marginTop: 18 }}>
              <h3>Patches detected in {yb.year} ({yearPatches.length})</h3>
              {yearPatches.length === 0 ? (
                <p className="small">No cluster reached 4 contiguous pixels above that year&apos;s threshold.</p>
              ) : (
                <div className="tablewrap">
<table>
                  <thead><tr><th>date</th><th>peak µg/L</th><th>mean</th><th>pixels</th><th>≈radius</th><th>position</th></tr></thead>
                  <tbody>
                    {yearPatches.slice(0, 25).map((pt: any, i: number) => (
                      <tr key={`${pt.date}-${i}`}>
                        <td className="mono">{pt.date}</td>
                        <td style={{ fontWeight: 600 }}>{pt.peak.toFixed(2)}</td>
                        <td>{pt.mean.toFixed(2)}</td>
                        <td>{pt.pixels}</td>
                        <td>{pt.radiusKm} km</td>
                        <td className="mono">{pt.lat.toFixed(2)}N {Math.abs(pt.lon).toFixed(2)}W</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
                </div>
              )}
              <p className="small" style={{ marginTop: 10 }}>
                Same detector as the live panel: land-masked seaward pixels only, 8-connected clustering on the
                0.0375° product grid, clusters of ≥4 pixels, threshold = 3× that year&apos;s box p95 (floored at 2 µg/L).
                These come from a frozen per-year bundle, so this view works with no network.
              </p>
            </div>
          )}
          {liveView && passes.length > 0 && (
          <div className="card" style={{ marginTop: 18 }}>
              <h3>Pass log (last {windowDays} days)</h3>
              <div className="tablewrap">
<table>
                <thead><tr><th>date</th><th>pixels</th><th>mean µg/L</th><th>max µg/L</th></tr></thead>
                <tbody>{[...passes].reverse().map((ps) => (
                  <tr key={ps.date}><td className="mono">{ps.date}</td><td>{ps.n}</td><td>{ps.mean.toFixed(2)}</td><td>{ps.max.toFixed(2)}</td></tr>
                ))}</tbody>
              </table>
              </div>
            </div>
          )}
        </>
      )}

      {tab === "history" && Object.keys(sites).length > 0 && <BloomHistory sites={sites} />}

      {tab === "plant" && (
        <>
          <div className="banner" style={{ borderLeft: `4px solid ${color}` }}>
            <h2 style={{ color }}><span className="dot" style={{ background: color }} />{headline[tier]}</h2>
            <p style={{ fontSize: 16 }}>
              {tier === "QUIET" && "Intake conditions are normal. No bloom is expected in the coming week."}
              {tier === "WATCH" && "A bloom is developing offshore but is not on a major-event track. Keep routine monitoring."}
              {tier === "PREPARE" && "A bloom with a major-event profile is building. We recommend confirming chemical stock and reviewing pretreatment settings."}
              {tier === "ACT" && "Bloom conditions have crossed the action threshold. We recommend starting pretreatment adjustments and intake monitoring now."}
            </p>
            <div className="pills">
              <span className="pill">forecast window 7 days</span>
              <span className="pill">expected peak {p.severityPeak.toFixed(0)} µg/L</span>
              <span className="pill">
                confidence: {tier === "ACT" ? "73% of past dispatches preceded a bloom" : tier === "PREPARE" ? "major-event profile building" : "10 of 10 majors (peak ≥35 µg/L) had a 7-12 day warning lead"}
              </span>
            </div>
          </div>
          <div className="grid g3" style={{ marginTop: 18 }}>
            <div className="card">
              <h3>What the watch tier means</h3>
              <p className="small">Across two years of blind testing every major bloom (peak ≥35 µg/L) was flagged before onset — 10 of 10 majors, plus 2 of 2 medium — with a median first warning of about 12 days. The tier is deliberately sensitive, so expect quiet alarms.</p>
            </div>
            <div className="card">
              <h3>What the act tier means</h3>
              <p className="small">The action signal fires only once the evidence accumulates. 73% of past dispatch episodes preceded a bloom (8 of 11), with 2–6 days of lead on the largest events. The cost of a false alarm is roughly a day of mild precaution.</p>
            </div>
            <div className="card">
              <h3>What we still need</h3>
              <p className="small">Your intake instrument and your operating log (SDI, filter run-times, coagulant dose). That converts the forecast from “chlorophyll rose” into “the plant was affected” — the single largest accuracy gain available.</p>
            </div>
          </div>
        </>
      )}

      {data.errors?.length > 0 && (
        <div className="card err" style={{ marginTop: 18 }}>
          <h4>Partial data</h4>
          <div className="small">{data.errors.join(" · ")}</div>
        </div>
      )}

      <div className="foot">
        <b>What this is.</b> A live research prototype of the plant-facing dashboard. It pulls the real SCCOOS/CALOOS pier
        fluorometer, Sentinel-3A satellite chlorophyll, CMEMS-based sea-surface temperature and the NOAA C-HARM
        Pseudo-nitzschia nowcast, computes the documented feature set and runs the exported model inside this app.
        <br /><br />
        <b>Honest limits.</b> Research prototype, not a control system. The model forecasts bloom <i>onset</i>, not toxicity.
        Satellite is a monitoring layer only (falsified for daily onset).
        <br /><br />
        <b>Where this prediction applies.</b> It is a <b>pier-level</b> forecast: labels and features come from the Newport
        Beach Pier fluorometer, and the quoted scores (AUC 0.899, 73.9% precision) are <b>same-site</b> figures. The Carlsbad
        SWRO intake has <b>no public sensor and therefore no ground truth</b>, so no intake-level accuracy is claimed here.
        A Newport-trained model transferred to another pier scores 0.80 at Scripps but 0.45 where events are rare; with
        climatology + quantile-mapping recalibration (zero labels) transfer precision is ~58% against 73.9% same-site.
        One to three months of unlabeled intake data restores full skill; two to three seasons of labelled history makes it
        a same-site model outright. Bloom history uses a chlorophyll-threshold definition, not plant impact.
        <br /><br />
        Sources: CALOOS/SCCOOS ERDDAP · NOAA CoastWatch (S3A OLCI, C-HARM v3.1) · Open-Meteo marine (CMEMS SST).
      </div>
    </div>
  );
}