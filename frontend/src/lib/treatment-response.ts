import { DEMO, FRAMES } from "@/data/scenario";
import type {
  BloomRegion,
  ReplayState,
  ScenarioFrame,
  SensorKey,
} from "@/types/operations";

export function treatmentProgress(state: ReplayState) {
  return state.authorizedAt
    ? Math.min(1, state.treatmentElapsed / DEMO.treatmentSeconds)
    : 0;
}

// One deterministic response drives the map, plots and metrics. The renderer
// interpolates between these values; animation never advances the simulation.
export function responseFrame(state: ReplayState): ScenarioFrame {
  if (!state.authorizedAt) return FRAMES[state.stage];
  const index = Math.min(
    DEMO.finalStage,
    DEMO.treatmentStage + state.treatmentElapsed / 12,
  );
  const low = Math.floor(index),
    high = Math.min(DEMO.finalStage, low + 1),
    blend = index - low;
  const from = FRAMES[low],
    to = FRAMES[high];
  const mix = (a: number, b: number) => a + (b - a) * blend;
  const sensors = Object.fromEntries(
    Object.keys(from.sensors).map((key) => [
      key,
      mix(from.sensors[key as SensorKey], to.sensors[key as SensorKey]),
    ]),
  ) as ScenarioFrame["sensors"];
  return {
    ...FRAMES[state.stage],
    sensors,
    risk: Math.round(mix(from.risk, to.risk)),
    confidence: Math.round(mix(from.confidence, to.confidence)),
    exposure: Math.round(mix(from.exposure, to.exposure)),
    bloom: responseBloom(state),
  };
}

export function responseBloom(state: ReplayState): BloomRegion | null {
  if (state.mode !== "demo") return null;
  if (!state.authorizedAt) return FRAMES[state.stage].bloom;
  const progress = treatmentProgress(state);
  if (progress >= 1) return null;
  const source = FRAMES[DEMO.recommendationStage].bloom!;
  const remaining = 1 - progress;
  return {
    ...source,
    center: [...source.center],
    radiusKm: source.radiusKm * Math.sqrt(remaining),
    areaKm2: source.areaKm2 * remaining,
    intensity: remaining,
    approaching: false,
  };
}
