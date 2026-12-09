import { REGION, INTAKE, haversineKm, cachedField } from "./sources";

export type Waypoint = { hours: number; lat: number; lon: number; distanceToIntakeKm: number };
export type DriftPath = {
  patchId: string;
  startLat: number; startLon: number;
  bearingDeg: number;            // net direction of travel
  speedKmDay: number;            // net speed
  path: Waypoint[];              // nominal (1% windage)
  envelope: { hours: number; low: [number, number]; high: [number, number] }[]; // current-only vs 2% windage
  distanceNowKm: number;
  distance24Km: number;
  distance72Km: number;
  approaching: boolean;
  etaHours: number | null;       // null when the path never comes within 10 km of the intake
  note: string;
};

type FieldPoint = { lat: number; lon: number; u: number[]; v: number[]; wu: number[]; wv: number[] };

const R2D = 180 / Math.PI, D2R = Math.PI / 180;

function gridPoints(): { lat: number; lon: number }[] {
  const pts: { lat: number; lon: number }[] = [];
  const nLat = 4, nLon = 4;
  for (let i = 0; i < nLat; i++) {
    for (let j = 0; j < nLon; j++) {
      pts.push({
        lat: REGION.latMin + ((i + 0.5) / nLat) * (REGION.latMax - REGION.latMin),
        lon: REGION.lonMin + ((j + 0.5) / nLon) * (REGION.lonMax - REGION.lonMin),
      });
    }
  }
  return pts;
}

async function fetchField(): Promise<FieldPoint[]> {
  return cachedField("driftfield", 60 * 60_000, async () => {
    const pts = gridPoints();
    const lat = pts.map((p) => p.lat.toFixed(3)).join(",");
    const lon = pts.map((p) => p.lon.toFixed(3)).join(",");
    const curUrl = `https://marine-api.open-meteo.com/v1/marine?latitude=${lat}&longitude=${lon}` +
      `&hourly=ocean_current_velocity,ocean_current_direction&forecast_days=4&timezone=UTC`;
    const windUrl = `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}` +
      `&hourly=wind_speed_10m,wind_direction_10m&forecast_days=4&wind_speed_unit=ms&timezone=UTC`;
    const [curR, windR] = await Promise.all([fetch(curUrl, { cache: "no-store" }), fetch(windUrl, { cache: "no-store" })]);
    if (!curR.ok || !windR.ok) return [];
    const curJ0 = await curR.json();
    const windJ0 = await windR.json();
    const curArr = Array.isArray(curJ0) ? curJ0 : [curJ0];
    const windArr = Array.isArray(windJ0) ? windJ0 : [windJ0];

    return pts.map((p, i) => {
      const c = curArr[i]?.hourly ?? {};
      const w = windArr[i]?.hourly ?? {};
      const cv: (number | null)[] = c.ocean_current_velocity ?? [];
      const cd: (number | null)[] = c.ocean_current_direction ?? [];
      const ws: (number | null)[] = w.wind_speed_10m ?? [];
      const wd: (number | null)[] = w.wind_direction_10m ?? [];
      const N = Math.min(cv.length || 0, 96);
      const u: number[] = [], v: number[] = [], wu: number[] = [], wv: number[] = [];
      for (let h = 0; h < N; h++) {
        const vel = cv[h];
        const dir = cd[h];
        // current direction = direction the water flows TOWARD (verified: California Current reads ~153° = equatorward)
        u.push(vel != null && dir != null ? vel * Math.sin(dir * D2R) : 0);
        v.push(vel != null && dir != null ? vel * Math.cos(dir * D2R) : 0);
        const spd = ws[h];
        const wdir = wd[h];
        // meteorological wind direction = where the wind comes FROM -> motion toward +180
        const to = wdir != null ? ((wdir + 180) % 360) * D2R : 0;
        wu.push(spd != null ? spd * Math.sin(to) : 0);
        wv.push(spd != null ? spd * Math.cos(to) : 0);
      }
      const pad = (a: number[]) => Array.from({ length: 96 }, (_, h) => a[h] ?? a[a.length - 1] ?? 0);
      return { lat: p.lat, lon: p.lon, u: pad(u), v: pad(v), wu: pad(wu), wv: pad(wv) };
    });
  });
}

function nearest(field: FieldPoint[], lat: number, lon: number): FieldPoint | null {
  if (!field.length) return null;
  let best = field[0], bd = Infinity;
  for (const f of field) {
    const d = (f.lat - lat) ** 2 + ((f.lon - lon) * 0.83) ** 2;
    if (d < bd) { bd = d; best = f; }
  }
  return best;
}

/** Advect one patch: surface current + windage (rotated right in the NH), 1-hour Euler steps. */
export function advect(
  field: FieldPoint[], startLat: number, startLon: number, opts?: { windage?: number; rotateDeg?: number; hours?: number }
): Waypoint[] {
  const windage = opts?.windage ?? 0.01;
  const rotate = (opts?.rotateDeg ?? 25) * D2R;
  const hours = opts?.hours ?? 72;
  let lat = startLat, lon = startLon;
  const out: Waypoint[] = [{ hours: 0, lat, lon, distanceToIntakeKm: haversineKm(lat, lon, INTAKE.lat, INTAKE.lon) }];
  for (let h = 1; h <= hours; h++) {
    const f = nearest(field, lat, lon);
    if (!f) break;
    const i = Math.min(h, f.u.length - 1);
    // windage vector rotated right (NH Ekman deflection)
    const wr = windage * 3.6; // km/h per (m/s) of wind
    const wx = f.wu[i] * wr, wy = f.wv[i] * wr;
    const rx = wx * Math.cos(rotate) - wy * Math.sin(rotate);
    const ry = wx * Math.sin(rotate) + wy * Math.cos(rotate);
    const kmPerHour = 3.6; // m/s -> km/h
    const dx = f.u[i] * kmPerHour + rx;    // km/h eastward
    const dy = f.v[i] * kmPerHour + ry;    // km/h northward
    lat += dy / 111;
    lon += dx / (111 * Math.cos(lat * D2R));
    if (h % 6 === 0 || h === hours) {
      out.push({ hours: h, lat, lon, distanceToIntakeKm: haversineKm(lat, lon, INTAKE.lat, INTAKE.lon) });
    }
  }
  return out;
}

export async function buildDriftPaths(patches: { id: string; lat: number; lon: number; date: string }[]): Promise<DriftPath[]> {
  if (!patches.length) return [];
  const field = await fetchField();
  if (!field.length) return [];

  return patches.map((p) => {
    const base = advect(field, p.lat, p.lon, { windage: 0.01, rotateDeg: 25 });
    const low = advect(field, p.lat, p.lon, { windage: 0.0, rotateDeg: 0 });
    const high = advect(field, p.lat, p.lon, { windage: 0.02, rotateDeg: 30 });
    const last = base[base.length - 1];
    const distanceNowKm = base[0].distanceToIntakeKm;
    const distance24Km = base.find((w) => w.hours >= 24)?.distanceToIntakeKm ?? last.distanceToIntakeKm;
    const distance72Km = last.distanceToIntakeKm;
    const dNorth = last.lat - p.lat, dEast = (last.lon - p.lon) * Math.cos(p.lat * D2R);
    const bearingDeg = (Math.atan2(dEast, dNorth) * R2D + 360) % 360;
    const totalKm = haversineKm(p.lat, p.lon, last.lat, last.lon);
    const speedKmDay = (totalKm / Math.max(1, last.hours)) * 24;
    // ETA only makes sense for a future approach: ignore the starting point and require a decreasing distance
    let eta: number | null = null;
    for (const w of base) {
      if (w.hours < 6) continue;
      if (w.distanceToIntakeKm <= 10) { eta = w.hours; break; }
    }
    if (eta !== null && distance72Km >= distanceNowKm) eta = null;
    const envelope: { hours: number; low: [number, number]; high: [number, number] }[] = [];
    for (let i = 0; i < base.length; i++) {
      const l = low[Math.min(i, low.length - 1)], h2 = high[Math.min(i, high.length - 1)];
      envelope.push({ hours: base[i].hours, low: [l.lat, l.lon], high: [h2.lat, h2.lon] });
    }
    return {
      patchId: p.id,
      startLat: Number(p.lat.toFixed(4)), startLon: Number(p.lon.toFixed(4)),
      bearingDeg: Number(bearingDeg.toFixed(0)),
      speedKmDay: Number(speedKmDay.toFixed(1)),
      path: base,
      envelope,
      distanceNowKm: Number(distanceNowKm.toFixed(1)),
      distance24Km: Number(distance24Km.toFixed(1)),
      distance72Km: Number(distance72Km.toFixed(1)),
      approaching: distance72Km < distanceNowKm - 2,
      etaHours: eta,
      note: "MODELLED: surface current + 1% windage rotated 25° right (NH Ekman); envelope spans current-only to 2%/30°",
    };
  });
}

export type { FieldPoint };