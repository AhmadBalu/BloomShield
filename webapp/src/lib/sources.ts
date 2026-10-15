import type { Day } from "./features";

const UA = { "User-Agent": "BloomShield/1.0 (research; contact: ahmd@effat.edu.sa)" };

/** tiny in-process TTL cache — the station CSV is ~10 MB, don't refetch on every page load */
const CACHE = new Map<string, { at: number; val: unknown }>();
function cached<T>(key: string, ttlMs: number, fn: () => Promise<T>): Promise<T> {
  const hit = CACHE.get(key);
  if (hit && Date.now() - hit.at < ttlMs) return Promise.resolve(hit.val as T);
  return fn().then((val) => { CACHE.set(key, { at: Date.now(), val }); return val; });
}

/** ---------- Station: Newport Beach Pier (SCCOOS via CALOOS ERDDAP) ---------- */
const STATION = "newport-pier-automated-shore-sta";
const CALOOS = "https://erddap.caloos.org/erddap/tabledap";

export async function fetchStation(days = 300): Promise<Day[]> {
  return cached(`station:${days}`, 30 * 60_000, () => fetchStationUncached(days));
}

async function fetchStationUncached(days: number): Promise<Day[]> {
  const start = new Date(Date.now() - days * 86400000).toISOString().slice(0, 10);
  const fields = [
    "time",
    "mass_concentration_of_chlorophyll_in_sea_water_ctd",
    "mass_concentration_of_chlorophyll_in_sea_water_ctd_qc_agg",
    "sea_water_temperature_ctd",
  ].join(",");
  const url = `${CALOOS}/${STATION}.csvp?${fields}&time%3E=${start}`;
  const res = await fetch(url, { headers: UA, cache: "no-store" });
  if (!res.ok) throw new Error(`station ${res.status}`);
  const text = await res.text();

  const lines = text.trim().split("\n");
  const headerIdx = lines.findIndex((l) => l.startsWith("time"));
  if (headerIdx < 0) throw new Error("station: no header");
  const rows = lines.slice(headerIdx + 1).map((l) => l.split(","));

  // accumulate per-day arrays
  const acc = new Map<string, { chl: number[]; temp: number[] }>();
  for (const r of rows) {
    const t = r[0];
    if (!t) continue;
    const day = t.slice(0, 10);
    const chl = Number(r[1]);
    const qc = Number(r[2]);
    const temp = Number(r[3]);
    if (!(qc <= 2)) continue;                        // same QC rule as the Python pipeline
    if (!Number.isFinite(chl) || chl < 0 || chl > 100) continue;
    const cur = acc.get(day) ?? { chl: [], temp: [] };
    cur.chl.push(chl);
    if (Number.isFinite(temp)) cur.temp.push(temp);
    acc.set(day, cur);
  }

  const out: Day[] = [];
  const cursor = new Date(start + "T00:00:00Z");
  const today = new Date(new Date().toISOString().slice(0, 10) + "T00:00:00Z");
  while (cursor <= today) {
    const iso = cursor.toISOString().slice(0, 10);
    const a = acc.get(iso);
    // same rule as the Python pipeline: >= 12 samples/day, median aggregation
    if (a && a.chl.length >= 12) {
      const med = (xs: number[]) => { const s = [...xs].sort((p, q) => p - q); const m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
      out.push({ date: iso, chl: med(a.chl), temp: a.temp.length ? med(a.temp) : null });
    } else {
      out.push({ date: iso, chl: null, temp: null });
    }
    cursor.setUTCDate(cursor.getUTCDate() + 1);
  }
  return out;
}

/** ---------- SST: Open-Meteo marine (CMEMS-based) — substitutes the thermistor ---------- */
export async function fetchSST(lat = 33.61, lon = -117.93, days = 120): Promise<Record<string, number>> {
  return cached(`sst:${lat}:${lon}:${days}`, 30 * 60_000, () => fetchSSTUncached(lat, lon, days));
}

async function fetchSSTUncached(lat: number, lon: number, days: number): Promise<Record<string, number>> {
  const start = new Date(Date.now() - days * 86400000).toISOString().slice(0, 10);
  const url = `https://marine-api.open-meteo.com/v1/marine?latitude=${lat}&longitude=${lon}` +
    `&start_date=${start}&hourly=sea_surface_temperature&timezone=UTC`;
  const res = await fetch(url, { headers: UA, cache: "no-store" });
  if (!res.ok) return {};
  const j = await res.json();
  const acc = new Map<string, number[]>();
  const times: string[] = j?.hourly?.time ?? [];
  const vals: (number | null)[] = j?.hourly?.sea_surface_temperature ?? [];
  times.forEach((t, i) => {
    const v = vals[i];
    if (typeof v !== "number") return;
    const d = t.slice(0, 10);
    acc.set(d, [...(acc.get(d) ?? []), v]);
  });
  const out: Record<string, number> = {};
  acc.forEach((vs, d) => { out[d] = vs.reduce((a, b) => a + b, 0) / vs.length; });
  return out;
}

/** ---------- Satellite: Sentinel-3A OLCI daily chl, Carlsbad/Newport box ---------- */
export type SatDay = { date: string; mean: number | null; max: number | null; n: number };
export async function fetchSatellite(days = 60): Promise<SatDay[]> {
  return cached(`sat:${days}`, 60 * 60_000, () => fetchSatelliteUncached(days));
}

async function fetchSatelliteUncached(days: number): Promise<SatDay[]> {
  const start = new Date(Date.now() - days * 86400000).toISOString().slice(0, 10);
  const url = "https://coastwatch.noaa.gov/erddap/griddap/noaacwS3AOLCIchlaDaily.csv" +
    `?chlor_a%5B(${start}):1:(last)%5D%5B(0.0)%5D%5B(33.0):1:(33.2)%5D%5B(-117.5):1:(-117.1)%5D`;
  const res = await fetch(url, { headers: UA, cache: "no-store" });
  if (!res.ok) return [];
  const text = await res.text();
  const lines = text.trim().split("\n");
  const hi = lines.findIndex((l) => l.startsWith("time,"));
  if (hi < 0) return [];
  const byDay = new Map<string, number[]>();
  for (const l of lines.slice(hi + 1)) {
    const p = l.split(",");
    const v = Number(p[4]);
    if (!Number.isFinite(v)) continue;
    const d = p[0].slice(0, 10);
    byDay.set(d, [...(byDay.get(d) ?? []), v]);
  }
  return [...byDay.entries()].map(([date, vs]) => ({
    date, n: vs.length,
    mean: vs.reduce((a, b) => a + b, 0) / vs.length,
    max: Math.max(...vs),
  })).sort((a, b) => a.date.localeCompare(b.date));
}

/** ---------- NOAA C-HARM v3.1: Pseudo-nitzschia + domoic acid probability (toxicity context) ---------- */
export async function fetchHarm(): Promise<{ value: number | null; date: string | null }> {
  return cached(`harm`, 60 * 60_000, fetchHarmUncached);
}

async function fetchHarmUncached(): Promise<{ value: number | null; date: string | null }> {
  // wvcharmV3_0day: axes are time, latitude, longitude (0-360). No altitude axis.
  const url = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/wvcharmV3_0day.csv" +
    "?pseudo_nitzschia%5B(last)%5D%5B(32.8):1:(33.6)%5D%5B(242.0):1:(242.8)%5D";
  try {
    const res = await fetch(url, { headers: UA, cache: "no-store" });
    if (!res.ok) return { value: null, date: null };
    const t = await res.text();
    const lines = t.trim().split("\n");
    const hi = lines.findIndex((l) => l.startsWith("time"));
    if (hi < 0) return { value: null, date: null };
    const vals: number[] = [];
    let date: string | null = null;
    for (const l of lines.slice(hi + 1)) {
      const p = l.split(",");
      if (!/^\d{4}-\d{2}-\d{2}/.test(p[0] ?? "")) continue;   // skip the units row
      const v = Number(p[3]);
      if (Number.isFinite(v)) vals.push(v);
      if (!date) date = p[0].slice(0, 10);
    }
    if (!vals.length) return { value: null, date };
    return { value: vals.reduce((a, b) => a + b, 0) / vals.length, date };
  } catch { return { value: null, date: null }; }
}


/** ---------- Map layer: per-pixel hotspots + per-pass summaries for recent passes ---------- */
export type Hotspot = { lat: number; lon: number; chl: number; date: string };
export type Pass = { date: string; n: number; mean: number; max: number; centroidLat: number; centroidLon: number };

export async function fetchSatelliteHotspots(days = 21): Promise<{ hotspots: Hotspot[]; passes: Pass[] }> {
  return cached(`satmap:${days}`, 60 * 60_000, () => fetchSatelliteHotspotsUncached(days));
}

async function fetchSatelliteHotspotsUncached(days: number): Promise<{ hotspots: Hotspot[]; passes: Pass[] }> {
  const start = new Date(Date.now() - days * 86400000).toISOString().slice(0, 10);
  const url = "https://coastwatch.noaa.gov/erddap/griddap/noaacwS3AOLCIchlaDaily.csv" +
    `?chlor_a%5B(${start}):1:(last)%5D%5B(0.0)%5D%5B(32.9):1:(33.4)%5D%5B(-117.7):1:(-117.0)%5D`;
  try {
    const res = await fetch(url, { headers: UA, cache: "no-store" });
    if (!res.ok) return { hotspots: [], passes: [] };
    const text = await res.text();
    const lines = text.trim().split("\n");
    const hi = lines.findIndex((l) => l.startsWith("time"));
    if (hi < 0) return { hotspots: [], passes: [] };
    const byDay = new Map<string, Hotspot[]>();
    for (const l of lines.slice(hi + 1)) {
      const p = l.split(",");
      if (!/^\d{4}-\d{2}-\d{2}/.test(p[0] ?? "")) continue;
      const lat = Number(p[2]), lon = Number(p[3]), chl = Number(p[4]);
      if (!Number.isFinite(lat) || !Number.isFinite(lon) || !Number.isFinite(chl)) continue;
      const d = p[0].slice(0, 10);
      byDay.set(d, [...(byDay.get(d) ?? []), { lat, lon, chl, date: d }]);
    }
    const passes: Pass[] = [];
    const hotspots: Hotspot[] = [];
    for (const [date, pts] of [...byDay.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
      const vals = pts.map((p) => p.chl);
      const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
      const max = Math.max(...vals);
      const w = vals.reduce((a, b) => a + b, 0) || 1;
      passes.push({
        date, n: pts.length, mean, max,
        centroidLat: pts.reduce((a, p) => a + p.lat * p.chl, 0) / w,
        centroidLon: pts.reduce((a, p) => a + p.lon * p.chl, 0) / w,
      });
      // keep only the informative pixels, capped, for drawing
      const keep = pts.filter((p) => p.chl >= 1.0).sort((a, b) => b.chl - a.chl).slice(0, 60);
      hotspots.push(...keep);
    }
    return { hotspots, passes };
  } catch { return { hotspots: [], passes: [] }; }
}
