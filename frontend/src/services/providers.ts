import { DEMO, FRAMES, riskLevel, SENSORS } from "@/data/scenario";
import { deriveChamber } from "@/lib/chamber";
import { timeAt } from "@/lib/replay";
import { responseFrame, responseBloom } from "@/lib/treatment-response";
import type {
  BuoyTelemetry,
  OperationsSnapshot,
  ReplayState,
  RiskAssessment,
  SatelliteObservation,
  SensorKey,
  Source,
} from "@/types/operations";

// Both demo and future network adapters implement these source envelopes. A failed live
// adapter must return UNAVAILABLE (or STALE with its real last observation), never demo data.
export interface DataProvider<T> {
  read(state: ReplayState): Source<T>;
}
export function classifyFreshness(
  observedAt: string | null,
  now: number,
  maxAgeMs: number,
): "LIVE" | "STALE" | "UNAVAILABLE" {
  if (!observedAt || !Number.isFinite(Date.parse(observedAt)))
    return "UNAVAILABLE";
  return now - Date.parse(observedAt) > maxAgeMs ? "STALE" : "LIVE";
}
const unavailable = <T>(note: string): Source<T> => ({
  status: "UNAVAILABLE",
  data: null,
  observedAt: null,
  note,
});
export const liveTelemetryProvider: DataProvider<BuoyTelemetry> = {
  read: () => unavailable("Physical buoy telemetry is not connected."),
};
export const copernicusSatelliteProvider: DataProvider<SatelliteObservation> = {
  read: () => unavailable("Sentinel-3 / CMEMS ingestion is not connected."),
};
export const demoBuoyProvider: DataProvider<BuoyTelemetry> = {
  read: (s) => ({
    status: "DEMO",
    observedAt: timeAt(s.clock),
    data: {
      ...responseFrame(s).sensors,
      battery: DEMO.initialBattery - Math.floor(s.treatmentElapsed / 12),
      connected: true,
      solarWatts: 26,
      controller: "NOMINAL",
    },
    note: "Simulated local sensor measurements. Reference ranges are demo baselines.",
  }),
};
export const demoSatelliteProvider: DataProvider<SatelliteObservation> = {
  read: (s) => ({
    status: "DEMO",
    observedAt: timeAt(
      (s.stage >= 4 ? 4 : s.stage >= 1 ? 1 : 0) * DEMO.stageSeconds,
    ),
    data: {
      chlorophyll: FRAMES[s.stage].chlorophyll,
      coverage: 92,
      cloud: 8,
      anomaly:
        s.stage === 0
          ? "No significant anomaly"
          : "Elevated regional chlorophyll",
    },
    note: "Simulated contemporary Sentinel-3-style observation, not a historical 2008 satellite record.",
  }),
};
export const demoRiskProvider: DataProvider<RiskAssessment> = {
  read: (s) => ({
    status: "DEMO",
    observedAt: timeAt(s.clock),
    data: {
      score: responseFrame(s).risk,
      confidence: responseFrame(s).confidence,
      exposure: responseFrame(s).exposure,
      level: riskLevel(responseFrame(s).risk),
      note: "Scripted fusion output; not a validated prediction model.",
    },
    note: "Model-derived / simulated",
  }),
};
export function getSnapshot(s: ReplayState): OperationsSnapshot {
  const history = Object.fromEntries(
    SENSORS.map((sensor) => [
      sensor.key,
      s.mode === "demo"
        ? [0, 1, 2, 3, 4, 5, 6, 7]
            .map(
              (i) =>
                FRAMES[0].sensors[sensor.key] * (1 + Math.sin(i * 1.3) * 0.012),
            )
            .concat(
              FRAMES.slice(0, s.stage + 1).map((f) => f.sensors[sensor.key]),
              s.authorizedAt ? [responseFrame(s).sensors[sensor.key]] : [],
            )
        : [],
    ]),
  ) as Record<SensorKey, number[]>;
  return {
    buoy: (s.mode === "demo" ? demoBuoyProvider : liveTelemetryProvider).read(
      s,
    ),
    satellite: (s.mode === "demo"
      ? demoSatelliteProvider
      : copernicusSatelliteProvider
    ).read(s),
    risk:
      s.mode === "demo"
        ? demoRiskProvider.read(s)
        : unavailable("A validated live fusion model is not connected."),
    bloom: responseBloom(s),
    chamber: deriveChamber(s),
    history,
    riskHistory:
      s.mode === "demo"
        ? [14, 13, 15, 14, ...FRAMES.slice(0, s.stage + 1).map((f) => f.risk)]
        : [],
  };
}
