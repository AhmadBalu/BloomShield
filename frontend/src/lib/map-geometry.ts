import { SITE } from "@/data/scenario";
import type { BloomRegion, Position } from "@/types/operations";
export function bloomRing(bloom: BloomRegion, scale = 1): Position[] {
  return Array.from({ length: 49 }, (_, i) => {
    const a = (i / 48) * Math.PI * 2,
      wobble = 1 + 0.12 * Math.sin(a * 3) + 0.07 * Math.cos(a * 5);
    return [
      bloom.center[0] +
        ((Math.sin(a) * bloom.radiusKm) / 111) * scale * wobble * 0.78,
      bloom.center[1] +
        ((Math.cos(a) * bloom.radiusKm) /
          (111 * Math.cos((bloom.center[0] * Math.PI) / 180))) *
          scale *
          wobble *
          1.28,
    ];
  });
}
export function satelliteCells(bloom: BloomRegion | null) {
  const center: Position = bloom?.center ?? [25.23, 56.49];
  const cells: { bounds: [Position, Position]; strength: number }[] = [];
  for (let y = -5; y <= 5; y++)
    for (let x = -7; x <= 7; x++) {
      const strength =
        Math.exp(-((x * x) / 19 + (y * y) / 10)) *
        (0.83 + Math.sin(x * 2 + y) * 0.13);
      if (strength < 0.04) continue;
      const lat = center[0] + y * 0.007,
        lng = center[1] + x * 0.008;
      if (lng < SITE.buoy[1] + 0.015) continue;
      cells.push({
        bounds: [
          [lat, lng],
          [lat + 0.0068, lng + 0.0078],
        ],
        strength,
      });
    }
  return cells;
}
