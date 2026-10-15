/** Shared geography: the Southern California coastline polyline and a land/ocean test.
 *
 * The S3A OLCI product we consume does NOT reliably mask land: inland water bodies and
 * land-adjacent pixels come back with valid-looking chlorophyll (measured: land pixels in
 * the monitored box averaged 21.9 ug/L with peaks near 100, while genuine ocean pixels in
 * the same window averaged 0.21 ug/L, p95 0.45, max 2.9). Every "bloom patch" that the
 * unmasked detector reported was land contamination, so all detection runs behind this mask.
 */

// coastline, north -> south (lat, lon); land lies east/north of this line
export const COASTLINE: [number, number][] = [
  [34.55, -120.65], [34.45, -120.30], [34.42, -119.90], [34.38, -119.60], [34.35, -119.45],
  [34.22, -119.20], [34.05, -118.85], [33.98, -118.60], [33.95, -118.45], [33.85, -118.35],
  [33.75, -118.25], [33.70, -118.10], [33.66, -118.02], [33.62, -117.95], [33.55, -117.84],
  [33.46, -117.72], [33.38, -117.60], [33.28, -117.46], [33.19, -117.40], [33.14, -117.34],
  [33.05, -117.30], [32.95, -117.28], [32.85, -117.27], [32.75, -117.23], [32.60, -117.13],
];

/** Longitude of the coastline at a given latitude (null outside the polyline's range). */
export function coastLonAt(lat: number): number | null {
  for (let i = 1; i < COASTLINE.length; i++) {
    const [a, b] = [COASTLINE[i - 1], COASTLINE[i]];
    if (lat >= Math.min(a[0], b[0]) && lat <= Math.max(a[0], b[0])) {
      const f = (lat - a[0]) / (b[0] - a[0]);
      return a[1] + f * (b[1] - a[1]);
    }
  }
  return null;
}

/** True when the point is seaward of the coastline (margin in degrees to avoid the surf zone). */
export function isOcean(lat: number, lon: number, marginDeg = 0.01): boolean {
  const cl = coastLonAt(lat);
  if (cl === null) return false;
  return lon < cl - marginDeg;
}
