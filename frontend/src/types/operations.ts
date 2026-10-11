import type { ChamberSnapshot } from "./chamber";

export type RiskLevel = "NORMAL" | "WATCH" | "WARNING" | "CRITICAL";
export type DataStatus = "LIVE" | "DEMO" | "STALE" | "UNAVAILABLE";
export type Mode = "demo" | "live";
export type SensorKey = "oxygen" | "ph" | "temperature" | "turbidity";
export type Position = [number, number]; // latitude, longitude
export interface Source<T> {
  status: DataStatus;
  observedAt: string | null;
  data: T | null;
  note: string;
}
export interface BuoyTelemetry {
  oxygen: number;
  ph: number;
  temperature: number;
  turbidity: number;
  battery: number;
  connected: boolean;
  solarWatts: number;
  controller: string;
}
export interface SatelliteObservation {
  chlorophyll: number;
  coverage: number;
  cloud: number;
  anomaly: string;
}
export interface RiskAssessment {
  score: number;
  confidence: number;
  level: RiskLevel;
  exposure: number;
  note: string;
}
export interface BloomRegion {
  center: Position;
  radiusKm: number;
  areaKm2: number;
  distanceKm: number;
  exposureHours: number;
  approaching: boolean;
  intensity?: number;
}
export interface ScenarioFrame {
  title: string;
  narrative: string;
  risk: number;
  confidence: number;
  exposure: number;
  sensors: Record<SensorKey, number>;
  chlorophyll: number;
  bloom: BloomRegion | null;
  event: string;
  severity: "INFO" | "WATCH" | "WARNING" | "CRITICAL";
}
export interface OperationEvent {
  id: string;
  at: string;
  severity: "INFO" | "WATCH" | "WARNING" | "CRITICAL";
  message: string;
}
export interface ReplayState {
  mode: Mode;
  stage: number;
  stageTime: number;
  clock: number;
  playing: boolean;
  speed: 1 | 2 | 4;
  treatment: "idle" | "active" | "stopped" | "completed";
  treatmentElapsed: number;
  authorizedAt: string | null;
  /** True when the Tier 2 lysis monitor has tripped and the chamber is isolated. */
  chamberTrip: boolean;
  events: OperationEvent[];
}
export interface OperationsSnapshot {
  buoy: Source<BuoyTelemetry>;
  satellite: Source<SatelliteObservation>;
  risk: Source<RiskAssessment>;
  bloom: BloomRegion | null;
  chamber: ChamberSnapshot;
  history: Record<SensorKey, number[]>;
  riskHistory: number[];
}
