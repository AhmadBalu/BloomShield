import { NextResponse } from "next/server";
import { fetchStation, fetchSST, fetchSatellite, fetchHarm, fetchSatelliteMap } from "@/lib/sources";
import { buildDriftPaths } from "@/lib/drift";
import bloomHistory from "../../../../public/bloom_history.json";
import fallback from "../../../../public/fallback_station.json";
import { predict } from "@/lib/predict";
import { MODEL } from "@/lib/model";
import type { Day } from "@/lib/features";

export const dynamic = "force-dynamic";
export const revalidate = 0;

export async function GET(req: Request) {
  const url = new URL(req.url);
  const days = Math.min(Math.max(Number(url.searchParams.get("days") ?? 400), 200), 900);
  const errors: string[] = [];

  let station: Day[] = [];
  let dataMode: "live" | "fallback" = "live";
  try { station = await fetchStation(days); } catch (e: any) { errors.push(`station: ${e.message}`); }

  if (!station.length || station.filter((d) => d.chl !== null).length < 30) {
    // graceful degradation: bundled snapshot of the same series (never a blank dashboard)
    station = (fallback as { days: Day[] }).days.slice(-Math.max(days, 300));
    dataMode = "fallback";
    errors.push("station: served bundled snapshot instead of the live feed");
  }

  // fill temperature gaps with satellite SST (documented substitution: SST autocorr 0.999)
  let sst: Record<string, number> = {};
  try { sst = await fetchSST(33.61, -117.93, Math.min(days, 180)); } catch (e: any) { errors.push(`sst: ${e.message}`); }
  const stationFilled: Day[] = station.map((d) => ({
    date: d.date,
    chl: d.chl,
    temp: d.temp ?? sst[d.date] ?? null,
  }));

  const prediction = predict(stationFilled);

  let satellite: Awaited<ReturnType<typeof fetchSatellite>> = [];
  try { satellite = await fetchSatellite(45); } catch (e: any) { errors.push(`satellite: ${e.message}`); }

  let harm: Awaited<ReturnType<typeof fetchHarm>> = { value: null, date: null };
  try { harm = await fetchHarm(); } catch (e: any) { errors.push(`harm: ${e.message}`); }

  let map: Awaited<ReturnType<typeof fetchSatelliteMap>> = { hotspots: [], passes: [], blooms: [], spikes: [], region: { latMin: 32.85, latMax: 33.75, lonMin: -118.15, lonMax: -116.95 }, detection: null };
  const mapDays = Math.min(Math.max(Number(url.searchParams.get("mapdays") ?? 90), 14), 180);
  try { map = await fetchSatelliteMap(mapDays); } catch (e: any) { errors.push(`map: ${e.message}`); }

  // ---- drift projections: where every bloom patch on the most recent passes is heading ----
  let drift: Awaited<ReturnType<typeof buildDriftPaths>> = [];
  try {
    const latest = [...new Set(map.blooms.map((b) => b.date))].sort().slice(-3);   // latest 3 passes
    const targets = map.blooms.filter((b) => latest.includes(b.date)).slice(0, 24);
    drift = await buildDriftPaths(targets.map((b) => ({ id: b.id, lat: b.lat, lon: b.lon, date: b.date })));
  } catch (e: any) { errors.push(`drift: ${e.message}`); }

  const last30 = stationFilled.slice(-30).map((d) => ({ date: d.date, chl: d.chl, temp: d.temp }));

  return NextResponse.json({
    ok: true,
    generatedAt: new Date().toISOString(),
    site: {
      name: "Newport Beach Pier → Carlsbad SWRO corridor",
      station: "SCCOOS/CALOOS newport-pier-automated-shore-sta (live)",
      distanceToPlantKm: 35,
      lat: 33.1, lon: -117.3,
    },
    prediction,
    dataMode,
    stationDays: stationFilled.length,
    stationCoverage: stationFilled.filter((d) => d.chl !== null).length / stationFilled.length,
    stationLast: last30,
    satellite,
    harm,
    map,
    windowDays: mapDays,
    drift,
    history: bloomHistory,
    model: MODEL.metrics,
    thresholds: MODEL.thresholds,
    errors,
  });
}