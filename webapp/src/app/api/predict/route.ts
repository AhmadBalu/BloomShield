import { NextResponse } from "next/server";
import { fetchStation, fetchSST, fetchSatellite, fetchHarm, fetchSatelliteMap, REGION } from "@/lib/sources";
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

  // Keep slow providers running in the shared cache: a later refresh can use
  // their completed results while this response can show the available data.
  async function readFeed<T>(name: string, request: Promise<T>, fallbackValue: T, optional = true): Promise<T> {
    let timer: ReturnType<typeof setTimeout> | undefined;
    try {
      if (!optional) return await request;
      const deadline = new Promise<never>((_, reject) => {
        timer = setTimeout(() => reject(new Error("source still loading; refresh to retry")), 20_000);
      });
      return await Promise.race([request, deadline]);
    } catch (error) {
      errors.push(`${name}: ${error instanceof Error ? error.message : String(error)}`);
      return fallbackValue;
    } finally {
      clearTimeout(timer);
    }
  }

  const mapDays = Math.min(Math.max(Number(url.searchParams.get("mapdays") ?? 90), 14), 180);
  const [observations, sst, satellite, harm, map] = await Promise.all([
    // Preserve the original wait and fallback rules for inputs used in inference.
    readFeed("station", fetchStation(days), [], false),
    readFeed("sst", fetchSST(33.61, -117.93, Math.min(days, 180)), {}, false),
    readFeed("satellite", fetchSatellite(45), []),
    readFeed("harm", fetchHarm(), { value: null, date: null }),
    readFeed("map", fetchSatelliteMap(mapDays), {
      hotspots: [], passes: [], blooms: [], spikes: [], region: REGION, detection: null,
    }),
  ]);
  let station = observations;
  let dataMode: "live" | "fallback" = "live";

  if (!station.length || station.filter((d) => d.chl !== null).length < 30) {
    // graceful degradation: bundled snapshot of the same series (never a blank dashboard)
    station = (fallback as { days: Day[] }).days.slice(-Math.max(days, 300));
    dataMode = "fallback";
    errors.push("station: served bundled snapshot instead of the live feed");
  }

  // fill temperature gaps with satellite SST (documented substitution: SST autocorr 0.999)
  const stationFilled: Day[] = station.map((d) => ({
    date: d.date,
    chl: d.chl,
    temp: d.temp ?? sst[d.date] ?? null,
  }));

  const prediction = predict(stationFilled);

  // ---- drift projections: where every bloom patch on the most recent passes is heading ----
  const latest = [...new Set(map.blooms.map((b) => b.date))].sort().slice(-3);
  const targets = map.blooms.filter((b) => latest.includes(b.date)).slice(0, 24);
  const drift = await readFeed("drift", buildDriftPaths(targets.map((b) => ({
    id: b.id, lat: b.lat, lon: b.lon, date: b.date,
  }))), []);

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