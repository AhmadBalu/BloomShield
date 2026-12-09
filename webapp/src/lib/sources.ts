import type { Day } from "./features";
import { isOcean } from "./geo";
import climatology from "../../public/box_climatology.json";

const UA = { "User-Agent": "BloomShield/1.0 (research; contact: ahmd@effat.edu.sa)" };

/** tiny in-process TTL cache — the station CSV is ~10 MB, don't refetch on every page load */
const CACHE = new Map<string, { at: number; val: unknown }>();
export function cachedField<T>(key: string, ttlMs: number, fn: () => Promise<T>): Promise<T> {
  return cached(key, ttlMs, fn);
}

const inFlight = new Map<string, Promise<unknown>>();

function cached<T>(key: string, ttlMs: number, fn: () => Promise<T>): Promise<T> {
  const hit = CACHE.get(key);
  if (hit && Date.now() - hit.at < ttlMs) return Promise.resolve(hit.val as T);
  const pending = inFlight.get(key);
  if (pending) return pending as Promise<T>;
  const request = fn().then((val) => {
    CACHE.set(key, { at: Date.now(), val });
    return val;
  }).finally(() => inFlight.delete(key));
  inFlight.set(key, request);
  return request;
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


/** ---------- Map layer: the monitored region, raw pixels, and detected bloom patches ---------- */
export type Hotspot = { lat: number; lon: number; chl: number; date: string };
export type Pass = { date: string; n: number; mean: number; max: number; centroidLat: number; centroidLon: number };
export type Spike = {
  date: string; lat: number; lon: number; chl: number;
  seasonalRatio: number; distanceToIntakeKm: number;
};
export type BloomPatch = {
  id: string; date: string; lat: number; lon: number; peak: number; mean: number;
  pixels: number; radiusKm: number; distanceToIntakeKm: number; trend: "closing" | "opening" | "steady";
  seasonalRatio: number;   // peak / that month's box mean (seasonal anomaly strength)
};

/** Monitored region — covers the Newport→Carlsbad corridor */
export const REGION = { latMin: 32.85, latMax: 33.75, lonMin: -118.15, lonMax: -116.95 };
export const INTAKE = { lat: 33.14, lon: -117.34 };

const PATCH_MIN = 2.0;            // ug/L floor for a patch candidate (ocean p95 in this box is ~0.45)
const GRID = 0.0375;              // the S3A product grid spacing (degrees) — must match for 8-connectivity
const VALUE_CEILING = 20;         // ug/L — above this in masked ocean data it is an artifact (glint/adjacency)

export function haversineKm(aLat: number, aLon: number, bLat: number, bLon: number): number {
  const R = 6371, dLat = ((bLat - aLat) * Math.PI) / 180, dLon = ((bLon - aLon) * Math.PI) / 180;
  const la1 = (aLat * Math.PI) / 180, la2 = (bLat * Math.PI) / 180;
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(la1) * Math.cos(la2) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
}

export async function fetchSatelliteMap(days = 90): Promise<{
  hotspots: Hotspot[]; passes: Pass[]; blooms: BloomPatch[]; spikes: Spike[]; region: typeof REGION;
  detection: { threshold: number; oceanP95: number; oceanPixels: number; monthMean: number | null } | null;
}> {
  return cached(`satmap:${days}`, 60 * 60_000, () => fetchSatelliteMapUncached(days));
}

async function fetchSatelliteMapUncached(days: number) {
  const start = new Date(Date.now() - days * 86400000).toISOString().slice(0, 10);
  const url = "https://coastwatch.noaa.gov/erddap/griddap/noaacwS3AOLCIchlaDaily.csv" +
    `?chlor_a%5B(${start}):1:(last)%5D%5B(0.0)%5D%5B(${REGION.latMin}):1:(${REGION.latMax})%5D%5B(${REGION.lonMin}):1:(${REGION.lonMax})%5D`;
  try {
    const res = await fetch(url, { headers: UA, cache: "no-store" });
    if (!res.ok) return { hotspots: [], passes: [], blooms: [], spikes: [], region: REGION, detection: null };
    const text = await res.text();
    const lines = text.trim().split("\n");
    const hi = lines.findIndex((l) => l.startsWith("time"));
    if (hi < 0) return { hotspots: [], passes: [], blooms: [], spikes: [], region: REGION, detection: null };

    const byDay = new Map<string, Hotspot[]>();
    for (const l of lines.slice(hi + 1)) {
      const c = l.split(",");
      if (!/^\d{4}-\d{2}-\d{2}/.test(c[0] ?? "")) continue;
      const lat = Number(c[2]), lon = Number(c[3]), chl = Number(c[4]);
      if (!Number.isFinite(lat) || !Number.isFinite(lon) || !Number.isFinite(chl)) continue;
      if (!isOcean(lat, lon)) continue;               // land mask — the product leaves inland/land-adjacent pixels
      if (chl > VALUE_CEILING) continue;              // drop likely retrieval artifacts
      const d = c[0].slice(0, 10);
      byDay.set(d, [...(byDay.get(d) ?? []), { lat, lon, chl, date: d }]);
    }

    // detection threshold = 3x the local ocean-window p95, floored at PATCH_MIN
    const allOcean = [...byDay.values()].flat().map((p) => p.chl).sort((a, b) => a - b);
    const p95 = allOcean.length ? allOcean[Math.floor(allOcean.length * 0.95)] : 0;
    const threshold = Math.max(PATCH_MIN, 3 * p95);

    const passes: Pass[] = [];
    const hotspots: Hotspot[] = [];
    const blooms: BloomPatch[] = [];
    const spikes: Spike[] = [];
    const ordered = [...byDay.entries()].sort((a, b) => a[0].localeCompare(b[0]));
    const recentForDisplay = new Set(ordered.slice(-30).map(([d]) => d));

    for (const [date, pts] of ordered) {
      const vals = pts.map((x) => x.chl);
      const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
      const max = Math.max(...vals);
      const w = vals.reduce((a, b) => a + b, 0) || 1;
      passes.push({
        date, n: pts.length, mean, max,
        centroidLat: pts.reduce((a, x) => a + x.lat * x.chl, 0) / w,
        centroidLon: pts.reduce((a, x) => a + x.lon * x.chl, 0) / w,
      });
      // display layer: recent passes only (detection still covers the whole window), down to the window median
      if (recentForDisplay.has(date)) {
        const dispFloor = Math.max(0.15, p95 * 0.5);
        hotspots.push(...pts.filter((x) => x.chl >= dispFloor).sort((a, b) => b.chl - a.chl).slice(0, 500));
      }

      // ---- patch detection: 8-connected clustering of pixels above the threshold ----
      const monthlyMean = (climatology.monthly as Record<string, { mean: number }>)[date.slice(5, 7)]?.mean ?? null;
      const flagged = pts.filter((x) => x.chl >= threshold);
      if (!flagged.length) continue;
      const clustered = new Set<number>();   // indices of pixels accepted into a patch
      const key = (x: Hotspot) => `${Math.round(x.lat / GRID)}:${Math.round(x.lon / GRID)}`;
      const index = new Map(flagged.map((x) => [key(x), x]));
      const seen = new Set<string>();
      for (const startPt of flagged) {
        const k0 = key(startPt);
        if (seen.has(k0)) continue;
        const stack = [startPt]; const cluster: Hotspot[] = [];
        seen.add(k0);
        while (stack.length) {
          const cur = stack.pop()!;
          cluster.push(cur);
          const gl = Math.round(cur.lat / GRID), go = Math.round(cur.lon / GRID);
          for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) {
            const nk = `${gl + a}:${go + b}`;
            if (seen.has(nk)) continue;
            const nb = index.get(nk);
            if (nb) { seen.add(nk); stack.push(nb); }
          }
        }
        if (cluster.length < 4) continue;                       // ignore specks
        const cw = cluster.reduce((a, x) => a + x.chl, 0);
        const lat = cluster.reduce((a, x) => a + x.lat * x.chl, 0) / cw;
        const lon = cluster.reduce((a, x) => a + x.lon * x.chl, 0) / cw;
        const peak = Math.max(...cluster.map((x) => x.chl));
        const areaKm2 = cluster.length * (GRID * 111) * (GRID * 111 * Math.cos((lat * Math.PI) / 180));
        for (const c of cluster) clustered.add(cluster.indexOf(c));
        blooms.push({
          id: `${date}-${blooms.length}`,
          seasonalRatio: monthlyMean ? Number((peak / monthlyMean).toFixed(1)) : 1,
          date, lat: Number(lat.toFixed(4)), lon: Number(lon.toFixed(4)),
          peak: Number(peak.toFixed(2)),
          mean: Number((cluster.reduce((a, x) => a + x.chl, 0) / cluster.length).toFixed(2)),
          pixels: cluster.length,
          radiusKm: Number(Math.sqrt(areaKm2 / Math.PI).toFixed(1)),
          distanceToIntakeKm: Number(haversineKm(lat, lon, INTAKE.lat, INTAKE.lon).toFixed(1)),
          trend: "steady",
        });
      }
    }

    // ---- isolated spikes: high pixels that never formed a patch (usually retrieval artifacts) ----
    for (const [date, pts] of ordered) {
      const monthlyMean = (climatology.monthly as Record<string, { mean: number }>)[date.slice(5, 7)]?.mean ?? null;
      for (const x of pts) {
        if (x.chl < Math.max(2.5, threshold)) continue;
        const inPatch = blooms.some((b) => b.date === date && haversineKm(b.lat, b.lon, x.lat, x.lon) < 5);
        if (inPatch) continue;
        spikes.push({
          date, lat: Number(x.lat.toFixed(4)), lon: Number(x.lon.toFixed(4)), chl: Number(x.chl.toFixed(2)),
          seasonalRatio: monthlyMean ? Number((x.chl / monthlyMean).toFixed(1)) : 1,
          distanceToIntakeKm: Number(haversineKm(x.lat, x.lon, INTAKE.lat, INTAKE.lon).toFixed(1)),
        });
      }
    }
    spikes.sort((a, b) => b.chl - a.chl);

    // ---- trend: compare each patch with the nearest patch on the previous pass ----
    const byDate = new Map<string, BloomPatch[]>();
    for (const b of blooms) byDate.set(b.date, [...(byDate.get(b.date) ?? []), b]);
    const dates = [...byDate.keys()].sort();
    dates.forEach((d, i) => {
      if (i === 0) return;
      const prev = byDate.get(dates[i - 1]) ?? [];
      for (const cur of byDate.get(d)! ) {
        let best: BloomPatch | null = null, bestD = Infinity;
        for (const pv of prev) {
          const dd = haversineKm(cur.lat, cur.lon, pv.lat, pv.lon);
          if (dd < bestD) { bestD = dd; best = pv; }
        }
        if (best && bestD < 40) {
          const delta = cur.distanceToIntakeKm - best.distanceToIntakeKm;
          cur.trend = delta < -2 ? "closing" : delta > 2 ? "opening" : "steady";
        }
      }
    });

    const currentMonth = new Date().toISOString().slice(5, 7);
    const monthMean = (climatology.monthly as Record<string, { mean: number }>)[currentMonth]?.mean ?? null;
    return {
      hotspots, passes, blooms, spikes: spikes.slice(0, 25), region: REGION,
      detection: { threshold: Number(threshold.toFixed(3)), oceanP95: Number(p95.toFixed(3)), oceanPixels: allOcean.length, monthMean },
    };
  } catch {
    return { hotspots: [], passes: [], blooms: [], spikes: [], region: REGION, detection: null };
  }
}
