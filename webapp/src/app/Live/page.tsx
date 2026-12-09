"use client";

import { useI18n } from "@/lib/i18n";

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
  const { t, lang } = useI18n();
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
          <h4>{t("workspace.loading")}</h4>
          <p className="small">{t("workspace.fetching")}</p>
        </div>
      </div>
    );
  }
  if (err && !data) {
    return (
      <div className="wrap">
        <div className="card err"><h4>{t("workspace.unavailable")}</h4>
          <p className="small">{err}</p>
          <button className="refresh" onClick={load}>{t("workspace.retry")}</button>
        </div>
      </div>
    );
  }

  const p = data.prediction;
  const tier = p.tier as string;
  const tierLabel = ({ QUIET: t("workspace.quietBadge"), WATCH: t("workspace.watchBadge"), PREPARE: t("workspace.prepareBadge"), ACT: t("workspace.actBadge") } as Record<string, string>)[tier] ?? tier;
  const color = TIER_COLOR[tier] ?? "#4a7a5c";
  const headline: Record<string, string> = {
    QUIET: t("workspace.quiet"), WATCH: t("workspace.watch"),
    PREPARE: t("workspace.prepare"), ACT: t("workspace.act"),
  };
  const narr: Record<string, string> = {
    QUIET: t("workspace.normalDescription"),
    WATCH: t("workspace.watchNarr", { value: p.severityPeak.toFixed(0) }),
    PREPARE: t("workspace.prepareNarr", { value: p.severityPeak.toFixed(0) }),
    ACT: t("workspace.actNarr", { value: p.severityPeak.toFixed(0) }),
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
    { label: t("workspace.riskKpi"), value: `${(p.probability * 100).toFixed(1)}%`, note: t("workspace.watchThreshold", { value: (data.thresholds.watch * 100).toFixed(0) }), hot: p.probability > data.thresholds.watch },
    { label: t("workspace.peakKpi"), value: `${p.severityPeak.toFixed(0)} µg/L`, note: t("workspace.levels"), hot: p.severityPeak >= data.thresholds.prepare_severity_peak },
    { label: t("workspace.readingKpi"), value: p.lastReading?.chl != null ? `${Number(p.lastReading.chl).toFixed(2)} µg/L` : "—", note: t("workspace.waterKpi", { date: p.lastReading?.date ?? "", p90: p.p90Today.toFixed(1), water: p.lastReading?.temp != null ? `${Number(p.lastReading.temp).toFixed(1)}°C` : "—" }) },
    { label: t("workspace.cusumKpi"), value: p.cusum.toFixed(2), note: t("workspace.cusumThreshold", { trigger: data.thresholds.act_cusum_h, drift: data.thresholds.act_cusum_drift }), hot: p.cusum > data.thresholds.act_cusum_h },
  ];

  return (
    <div className="wrap">
      <div className="top">
        <div>
          <div className="brand">
            <h1 className="title">{t("workspace.newport")}</h1>
            <span className="tag">{data.dataMode === "fallback" ? t("workspace.snapshot") : t("workspace.live")}</span>
          </div>
          <details className="source-details">
            <summary>{t("workspace.sourcesToggle")}</summary>
            <p className="sub">
              {t("workspace.stationScope")}
            </p>
          </details>
        </div>
        <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
          <span className="tag" style={{ color, borderColor: color }}>{tierLabel}</span>
          <button className="refresh" onClick={load} disabled={loading}>{loading ? t("workspace.refreshing") : t("workspace.refresh")}</button>
        </div>
      </div>

      <div className="tabs">
        {([["overview", t("workspace.overview")], ["map", t("workspace.map")], ["history", t("workspace.history")], ["plant", t("workspace.plant")]] as [TabKey, string][]).map(([k, label]) => (
          <button key={k} className={`tab ${tab === k ? "on" : ""}`} aria-pressed={tab === k} onClick={() => setTab(k)}>{label}</button>
        ))}
      </div>

      {tab === "overview" && (
        <>
          <div className="banner" style={{ borderInlineStart: `4px solid ${color}` }}>
            <h2 style={{ color }}><span className="dot" style={{ background: color }} />{headline[tier]}</h2>
            <p>{narr[tier]}</p>
            <div className="pills">
              <span className="pill">{t("workspace.modelDate")} {p.date}</span>
              <span className="pill" style={{ borderColor: "var(--warn, #b8860b)" }}>{t("workspace.predictionPoint")}</span>
              {p.lastReading && (
                <span className={`pill ${p.staleDays > 3 ? "warn" : ""}`}>
                  {t("workspace.latestReading")} {p.lastReading.date}{p.staleDays > 3 ? t("workspace.delay", { days: p.staleDays }) : ""}
                </span>
              )}
              <span className="pill">{data.stationDays} {t("workspace.stationDays")} {(data.stationCoverage * 100).toFixed(0)}{t("workspace.coverage")}</span>
              <span className="pill">{t("workspace.aboveWatch", { days: p.watchDays })}</span>
              <span className="pill">{t("workspace.generated")} {new Date(data.generatedAt).toISOString().slice(11, 16)} UTC</span>
            </div>
          </div>

          <div className="grid g4" style={{ marginTop: 18 }}>
            {kpis.map((k) => (
              <div className="card" key={k.label}>
                <h3>{k.label}</h3>
                <div className="big" dir="ltr" style={k.hot ? { color: "var(--accent)" } : undefined}>{k.value}</div>
                <div className="small" style={{ marginTop: 6 }}>{k.note}</div>
              </div>
            ))}
          </div>

          <div className="grid g2" style={{ marginTop: 18 }}>
            <div className="card">
              <h3>{t("workspace.chlorophyll")}</h3>
              <LineChart series={chlSeries} threshold={p.p90Today} thresholdLabel={t("workspace.chartP90", { value: p.p90Today.toFixed(1) })} color="#4a7a5c" logScale />
              <div className="small">{t("workspace.chlorophyllScale")}</div>
            </div>
            <div className="card">
              <h3>{t("workspace.onsetProbability")}</h3>
              <LineChart series={probSeries} threshold={data.thresholds.watch} thresholdLabel={t("workspace.chartWatch", { value: (data.thresholds.watch * 100).toFixed(0) })} color="#3f6d9e" />
              <div className="small">{t("workspace.modelOutput")}</div>
            </div>
          </div>

          <div className="grid g3" style={{ marginTop: 18 }}>
            <div className="card">
              <h3>{t("workspace.toxicity")}</h3>
              <div className="big">{data.harm?.value != null ? `${(Number(data.harm.value) * 100).toFixed(0)}%` : "—"}</div>
              <div className="small" style={{ marginTop: 6 }}>
                {t("workspace.pseudoProbability")}{data.harm?.date ? `, ${data.harm.date}` : ""} {t("workspace.nowcast")}
              </div>
            </div>
            <div className="card">
              <h3>{t("workspace.modelQuality")}</h3>
              <div className="tablewrap">
<table><tbody>
                <tr><td>{t("workspace.onsetAuc")}</td><td className="mono">{data.model.onset_auc}</td></tr>
                <tr><td>{t("workspace.precision")}</td><td className="mono">{data.model.onset_precision_at_9}</td></tr>
                <tr><td>{t("workspace.recall")}</td><td className="mono">{data.model.onset_recall_at_9}</td></tr>
                <tr><td>{t("workspace.severityR2")}</td><td className="mono">{data.model.severity_r2_log}</td></tr>
                <tr><td>{t("workspace.severityRank")}</td><td className="mono">{data.model.severity_spearman}</td></tr>
              </tbody></table>
              </div>
              <div className="small" style={{ marginTop: 8 }}>{t("workspace.modelEquivalence")}</div>
            </div>
            <div className="card">
              <h3>{t("workspace.recentPasses")}</h3>
              {sat.length === 0 ? <div className="small">{data.errors?.some((error: string) => error.startsWith("satellite:")) ? t("workspace.satelliteUnavailable") : t("workspace.noRecentPasses")}</div> : (
                <div className="tablewrap">
<table>
                  <thead><tr><th>{t("workspace.date")}</th><th>{t("workspace.mean")}</th><th>{t("workspace.max")}</th><th>{t("workspace.pixelsShort")}</th></tr></thead>
                  <tbody>{sat.slice(-5).reverse().map((s) => (
                    <tr key={s.date}><td className="mono">{s.date}</td><td>{s.mean?.toFixed(2)}</td><td>{s.max?.toFixed(2)}</td><td>{s.n}</td></tr>
                  ))}</tbody>
                </table>
                </div>
              )}
              <div className="small" style={{ marginTop: 8 }}>{t("workspace.satelliteOnly")}</div>
            </div>
          </div>
        </>
      )}

      {tab === "map" && (
        <>
          <div className="card">
            <h3>{t("workspace.mapTitle")}</h3>
            <HistorySlider value={histIdx} onChange={setHistIdx} busy={yearLoading} />
            {liveView && !detection && (
              <p className="pill warn" role="status">{t("workspace.noMapData")}</p>
            )}

            {liveView ? (
              <div style={{ display: "flex", gap: 6, alignItems: "center", flexWrap: "wrap", marginBottom: 14 }}>
                <span className="small" style={{ marginRight: 6 }}>{t("workspace.pass")}</span>
                <button className="tab" style={{ borderBottomColor: mapDate === null ? "var(--accent)" : "transparent", color: mapDate === null ? "var(--text)" : "var(--muted)" }}
                        onClick={() => setMapDate(null)}>{t("workspace.allPasses")}</button>
                {passes.slice(-6).map((ps) => (
                  <button key={ps.date} className="tab"
                          style={{ borderBottomColor: mapDate === ps.date ? "var(--accent)" : "transparent", color: mapDate === ps.date ? "var(--text)" : "var(--muted)" }}
                          onClick={() => setMapDate(ps.date)}>{ps.date.slice(5)}</button>
                ))}
              </div>
            ) : yb ? (
              <div style={{ marginBottom: 14 }}>
                <div style={{ display: "flex", gap: 6, alignItems: "center", flexWrap: "wrap" }}>
                  <span className="small" style={{ marginRight: 6 }}>{t("workspace.busiestDays")} {yb.year}:</span>
                  {busyDays.map((d: any) => (
                    <button key={d.d} className="tab"
                            style={{ borderBottomColor: selDay?.d === d.d ? "var(--accent)" : "transparent", color: selDay?.d === d.d ? "var(--text)" : "var(--muted)" }}
                            onClick={() => setYearDay(d.d)}>{d.d.slice(5)}</button>
                  ))}
                </div>
                <p className="small" style={{ marginTop: 8 }}>
                  {yb.days.length} {t("workspace.passesIn")} {yb.year} · {yearPatches.length} {t("workspace.patchesThreshold")} {yb.detection.threshold} {t("workspace.annualP95")} {yb.detection.oceanP95}{t("workspace.thresholdFloor")}
                  {selDay ? t("workspace.selectedDay", { day: selDay.d, count: selDay.n, mean: selDay.mean, max: selDay.max }) : ""}
                </p>
              </div>
            ) : (
              <p className="small" style={{ marginBottom: 14 }}>{t("workspace.noArchive")}</p>
            )}

            {liveView ? (
              <CoastMap hotspots={hotspots} blooms={blooms} drift={drift} region={region} highlightDate={mapDate} />
            ) : (
              <CoastMap hotspots={yHotspots} blooms={yBlooms} drift={[]} region={yRegion} highlightDate={selDay?.d ?? null} />
            )}

            <div style={{ marginTop: 18, borderTop: "1px solid var(--line)", paddingTop: 14 }}>
              <h3 style={{ marginBottom: 10 }}>
                {liveView ? t("workspace.seasonalContext")
                          : t("workspace.seasonalYear", { year: yb?.year ?? "" })}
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
                {liveView ? <>{t("workspace.measuredPeriod")} {climatology.period} — <b>{t("workspace.springSeason")}</b>{" "}
                {t("workspace.springLevels")} <b>{t("workspace.autumnMinimum")}</b>{" "}
                {t("workspace.autumnLevels")}</> : <>{t("workspace.archivedFrom")} {yb?.year} {t("workspace.archivedComparison")} <b>{t("workspace.recentWindow")}</b>{t("workspace.archivedEnd")}</>}
              </p>
            </div>
            <p className="small" style={{ marginTop: 12 }}>
              {t("workspace.satelliteMethod")}{" "}
              {detection ? <>{t("workspace.thresholdFormula")} <b>{detection.threshold} {t("workspace.concentration")}</b> {t("workspace.oceanP95")} {detection.oceanP95} {t("workspace.concentrationAcross")} {detection.oceanPixels} {t("workspace.maskedPixels")}</> : t("workspace.localP95")}{t("workspace.patchExtent")} {region ? `${region.latMin}–${region.latMax}°N, ${Math.abs(region.lonMin)}–${Math.abs(region.lonMax)}°W (~100 × 110 km)` : t("workspace.coastalBox")}.
              <br /><br />
              <b>{t("workspace.satelliteLimits")}</b> {t("workspace.satelliteLimitsBody")}
            </p>
          </div>
          {liveView && detection && (
          <div className="card" style={{ marginTop: 18 }}>
            <h3>{t("workspace.driftTitle")}</h3>
            {drift.length === 0 ? (
              <p className="small">{t("workspace.noDrift")}</p>
            ) : (
              <div className="tablewrap">
<table>
                <thead>
                  <tr>
                    <th>{t("workspace.detected")}</th><th>{t("workspace.position")}</th><th>{t("workspace.peak")}</th><th>{t("workspace.bearing")}</th><th>{t("workspace.speed")}</th>
                    <th>{t("workspace.intakeNow")}</th><th>{t("workspace.after24")}</th><th>{t("workspace.after72")}</th><th>{t("workspace.eta")}</th><th>{t("workspace.verdict")}</th>
                  </tr>
                </thead>
                <tbody>
                  {[...drift].sort((a, b) => a.distance72Km - b.distance72Km).map((d) => {
                    const b = patchById[d.patchId];
                    return (
                      <tr key={d.patchId}>
                        <td className="mono">{b?.date ?? "—"}</td>
                        <td className="mono">{d.startLat.toFixed(2)}{t("workspace.north")} {Math.abs(d.startLon).toFixed(2)}{t("workspace.west")}</td>
                        <td>{b ? b.peak.toFixed(1) : "—"}</td>
                        <td>{d.bearingDeg}°</td>
                        <td>{d.speedKmDay} {t("workspace.kmPerDay")}</td>
                        <td>{d.distanceNowKm} {t("workspace.km")}</td>
                        <td>{d.distance24Km} {t("workspace.km")}</td>
                        <td><b>{d.distance72Km} {t("workspace.km")}</b></td>
                        <td>{d.etaHours ? `${d.etaHours} h` : "—"}</td>
                        <td style={{ color: d.approaching ? "var(--red)" : "var(--muted)", fontWeight: d.approaching ? 600 : 400 }}>
                          {d.approaching ? t("workspace.approaching") : d.distance72Km > d.distanceNowKm + 2 ? t("workspace.diverging") : t("workspace.holding")}
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
              </div>
            )}
            <p className="small" style={{ marginTop: 10 }}>
              {t("workspace.driftMethod")}
              <br /><br />
              <b>{t("workspace.validation")}</b> {t("workspace.driftValidation")}
            </p>
          </div>
          )}
          {liveView && detection && (
          <div className="card" style={{ marginTop: 18 }}>
            <h3>{t("workspace.patchesLast")} {windowDays} {t("workspace.daysEnd")}</h3>
            {blooms.length === 0 ? (
              <p className="small">
                {t("workspace.noPatchAbove")}{detection ? ` (${detection.threshold} µg/L)` : ""} {t("workspace.noPatchBody")}
              </p>
            ) : (
              <div className="tablewrap">
<table>
                <thead>
                  <tr><th>{t("workspace.date")}</th><th>{t("workspace.peakUnit")}</th><th>{t("workspace.seasonalRatio")}</th><th>{t("workspace.mean")}</th><th>{t("workspace.pixels")}</th><th>{t("workspace.radius")}</th><th>{t("workspace.intakeDistance")}</th><th>{t("workspace.trend")}</th></tr>
                </thead>
                <tbody>
                  {[...blooms].sort((a, b) => b.date.localeCompare(a.date) || b.peak - a.peak).slice(0, 25).map((b) => (
                    <tr key={b.id}>
                      <td className="mono">{b.date}</td>
                      <td style={{ fontWeight: 600 }}>{b.peak.toFixed(2)}</td>
                      <td>{b.seasonalRatio}×</td>
                      <td>{b.mean.toFixed(2)}</td>
                      <td>{b.pixels}</td>
                      <td>{b.radiusKm} {t("workspace.km")}</td>
                      <td>{b.distanceToIntakeKm} {t("workspace.km")}</td>
                      <td style={{ color: b.trend === "closing" ? "var(--red)" : b.trend === "opening" ? "var(--green)" : "var(--muted)" }}>{lang === "ar" ? { closing: "تقترب", opening: "تبتعد", steady: "مستقرة" }[b.trend] : b.trend}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              </div>
            )}
            <p className="small" style={{ marginTop: 10 }}>
              {t("workspace.trendMethod")}
            </p>
          </div>
          )}
          {liveView && detection && (
          <div className="card" style={{ marginTop: 18 }}>
            <h3>{t("workspace.spikesTitle")}{spikes.length})</h3>
            {spikes.length === 0 ? (
              <p className="small">{t("workspace.noSpikes")}</p>
            ) : (
              <div className="tablewrap">
<table>
                <thead><tr><th>{t("workspace.date")}</th><th>{t("workspace.concentration")}</th><th>{t("workspace.seasonalRatio")}</th><th>{t("workspace.position")}</th><th>{t("workspace.intakeDistance")}</th><th>{t("workspace.reading")}</th></tr></thead>
                <tbody>
                  {spikes.slice(0, 12).map((s2, i) => (
                    <tr key={`${s2.date}-${i}`}>
                      <td className="mono">{s2.date}</td>
                      <td style={{ fontWeight: 600 }}>{s2.chl.toFixed(2)}</td>
                      <td>{s2.seasonalRatio}×</td>
                      <td className="mono">{s2.lat.toFixed(2)}{t("workspace.north")} {Math.abs(s2.lon).toFixed(2)}{t("workspace.west")}</td>
                      <td>{s2.distanceToIntakeKm} {t("workspace.km")}</td>
                      <td style={{ color: "var(--muted)" }}>{t("workspace.singlePixel")}{s2.seasonalRatio >= 8 ? t("workspace.extreme") : ""}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              </div>
            )}
            <p className="small" style={{ marginTop: 10 }}>
              {t("workspace.spikesBody")} {spikes.find((x) => x.date === "2026-10-07")?.distanceToIntakeKm ?? "≈10"} {t("workspace.spikesExample")}
            </p>
          </div>
          )}
          {!liveView && yb && (
            <div className="card" style={{ marginTop: 18 }}>
              <h3>{t("workspace.patchesIn")} {yb.year} ({yearPatches.length})</h3>
              {yearPatches.length === 0 ? (
                <p className="small">{t("workspace.noAnnualCluster")}</p>
              ) : (
                <div className="tablewrap">
<table>
                  <thead><tr><th>{t("workspace.date")}</th><th>{t("workspace.peakUnit")}</th><th>{t("workspace.mean")}</th><th>{t("workspace.pixels")}</th><th>{t("workspace.radius")}</th><th>{t("workspace.position")}</th></tr></thead>
                  <tbody>
                    {yearPatches.slice(0, 25).map((pt: any, i: number) => (
                      <tr key={`${pt.date}-${i}`}>
                        <td className="mono">{pt.date}</td>
                        <td style={{ fontWeight: 600 }}>{pt.peak.toFixed(2)}</td>
                        <td>{pt.mean.toFixed(2)}</td>
                        <td>{pt.pixels}</td>
                        <td>{pt.radiusKm} {t("workspace.km")}</td>
                        <td className="mono">{pt.lat.toFixed(2)}{t("workspace.north")} {Math.abs(pt.lon).toFixed(2)}{t("workspace.west")}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
                </div>
              )}
              <p className="small" style={{ marginTop: 10 }}>
                {t("workspace.archiveMethod")}
              </p>
            </div>
          )}
          {liveView && passes.length > 0 && (
          <div className="card" style={{ marginTop: 18 }}>
              <h3>{t("workspace.passLog")} {windowDays} {t("workspace.daysEnd")}</h3>
              <div className="tablewrap">
<table>
                <thead><tr><th>{t("workspace.date")}</th><th>{t("workspace.pixels")}</th><th>{t("workspace.meanUnit")}</th><th>{t("workspace.maxUnit")}</th></tr></thead>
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
          <div className="banner" style={{ borderInlineStart: `4px solid ${color}` }}>
            <h2 style={{ color }}><span className="dot" style={{ background: color }} />{headline[tier]}</h2>
            <p style={{ fontSize: 16 }}>
              {tier === "QUIET" && t("workspace.plantQuiet")}
              {tier === "WATCH" && t("workspace.plantWatch")}
              {tier === "PREPARE" && t("workspace.plantPrepare")}
              {tier === "ACT" && t("workspace.plantAct")}
            </p>
            <div className="pills">
              <span className="pill">{t("workspace.forecastWindow")}</span>
              <span className="pill">{t("workspace.expectedPeak")} {p.severityPeak.toFixed(0)} {t("workspace.concentration")}</span>
              <span className="pill">
                {t("workspace.confidence")} {tier === "ACT" ? t("workspace.dispatchShare") : tier === "PREPARE" ? t("workspace.majorProfile") : t("workspace.eventLead")}
              </span>
            </div>
          </div>
          <div className="grid g3" style={{ marginTop: 18 }}>
            <div className="card">
              <h3>{t("workspace.watchMeaning")}</h3>
              <p className="small">{t("workspace.watchBody")}</p>
            </div>
            <div className="card">
              <h3>{t("workspace.actMeaning")}</h3>
              <p className="small">{t("workspace.actBody")}</p>
            </div>
            <div className="card">
              <h3>{t("workspace.needs")}</h3>
              <p className="small">{t("workspace.needsBody")}</p>
            </div>
          </div>
        </>
      )}

      {data.errors?.length > 0 && (
        <div className="card err" style={{ marginTop: 18 }}>
          <h4>{t("workspace.partialData")}</h4>
          <details className="diagnostic-details">
            <summary>{t("workspace.sourceDiagnostics")}</summary>
            <p dir="auto" className="small">{data.errors.join(" · ")}</p>
          </details>
        </div>
      )}

      <div className="foot">
        <b>{t("workspace.about")}</b> {t("workspace.aboutBody")}
        <br /><br />
        <b>{t("workspace.limits")}</b> {t("workspace.advisoryScope")}
        <br /><br />
        <b>{t("workspace.forecastScope")}</b> {t("workspace.siteScope")}
        <br /><br />
        {t("workspace.sources")}
      </div>
    </div>
  );
}