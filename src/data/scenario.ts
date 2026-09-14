import type {
  Position,
  RiskLevel,
  ScenarioFrame,
  SensorKey,
} from "@/types/operations";

export const SITE = {
  name: "Fujairah coastal intake",
  region: "Gulf of Oman · UAE",
  intake: [25.145, 56.371] as Position,
  buoy: [25.157, 56.395] as Position,
  center: [25.183, 56.424] as Position,
  unit: "BS-01",
  zone: "Intake A",
  protectionRadiusM: 1600,
  note: "Illustrative deployment location. No operating plant connection.",
};
export const DEMO = {
  start: "2026-09-13T06:00:00.000Z",
  stageSeconds: 7,
  treatmentSeconds: 36,
  pulseSeconds: 4,
  restSeconds: 8,
  treatmentWatts: 48,
  idleWatts: 6,
  recommendationStage: 6,
  treatmentStage: 7,
  finalStage: 10,
  threshold: 75,
  leadTimeHours: 7.4,
  peakRisk: 89,
  initialBattery: 94,
};
export const SENSORS: {
  key: SensorKey;
  name: string;
  short: string;
  unit: string;
  decimals: number;
  range: [number, number];
  color: string;
}[] = [
  {
    key: "oxygen",
    name: "Dissolved oxygen",
    short: "Dissolved O₂",
    unit: "mg/L",
    decimals: 1,
    range: [5.5, 8],
    color: "#5fd5c6",
  },
  {
    key: "ph",
    name: "pH",
    short: "pH level",
    unit: "pH",
    decimals: 2,
    range: [7.8, 8.3],
    color: "#92b4fc",
  },
  {
    key: "temperature",
    name: "Water temperature",
    short: "Temperature",
    unit: "°C",
    decimals: 1,
    range: [26, 31],
    color: "#e0bc83",
  },
  {
    key: "turbidity",
    name: "Turbidity",
    short: "Turbidity",
    unit: "NTU",
    decimals: 1,
    range: [0, 8],
    color: "#77c8ed",
  },
];
export const RISK_COLORS: Record<RiskLevel, string> = {
  NORMAL: "#5bd6ae",
  WATCH: "#e3c766",
  WARNING: "#f59d56",
  CRITICAL: "#fa626a",
};
export function riskLevel(score: number): RiskLevel {
  return score >= 80
    ? "CRITICAL"
    : score >= 55
      ? "WARNING"
      : score >= 30
        ? "WATCH"
        : "NORMAL";
}
export function distanceKm(a: Position, b: Position) {
  const rad = Math.PI / 180;
  const dlat = (b[0] - a[0]) * rad,
    dlon = (b[1] - a[1]) * rad;
  const h =
    Math.sin(dlat / 2) ** 2 +
    Math.cos(a[0] * rad) * Math.cos(b[0] * rad) * Math.sin(dlon / 2) ** 2;
  return 6371 * 2 * Math.atan2(Math.sqrt(h), Math.sqrt(1 - h));
}
const bloom = (
  lat: number,
  lng: number,
  radiusKm: number,
  approaching = false,
) => ({
  center: [lat, lng] as Position,
  radiusKm,
  areaKm2: Math.PI * radiusKm ** 2,
  distanceKm: distanceKm([lat, lng], SITE.intake),
  exposureHours: DEMO.leadTimeHours,
  approaching,
});
export const FRAMES: ScenarioFrame[] = [
  {
    title: "Baseline monitoring",
    narrative:
      "Local readings are stable. No regional bloom anomaly in the simulated observation.",
    risk: 14,
    confidence: 91,
    exposure: 8,
    sensors: { oxygen: 6.8, ph: 8.11, temperature: 29.8, turbidity: 3.2 },
    chlorophyll: 2.1,
    bloom: null,
    event: "Monitoring initialized · BS-01 telemetry nominal",
    severity: "INFO",
  },
  {
    title: "Regional anomaly",
    narrative:
      "Elevated chlorophyll appears offshore. Local sensing continues to check conditions at the intake.",
    risk: 32,
    confidence: 76,
    exposure: 15,
    sensors: { oxygen: 6.7, ph: 8.13, temperature: 30, turbidity: 3.8 },
    chlorophyll: 9.4,
    bloom: bloom(25.23, 56.49, 1.8),
    event: "Satellite chlorophyll anomaly identified offshore",
    severity: "WATCH",
  },
  {
    title: "Local anomaly",
    narrative:
      "Rising turbidity and changing oxygen corroborate the regional anomaly near BS-01.",
    risk: 47,
    confidence: 82,
    exposure: 29,
    sensors: { oxygen: 6.2, ph: 8.23, temperature: 30.6, turbidity: 8.4 },
    chlorophyll: 9.4,
    bloom: bloom(25.223, 56.482, 2),
    event: "BS-01 local water-quality anomaly · turbidity rising",
    severity: "WATCH",
  },
  {
    title: "Fusion warning",
    narrative:
      "Satellite context and local anomalies raise the estimated bloom risk. Review the protected zone.",
    risk: 64,
    confidence: 87,
    exposure: 48,
    sensors: { oxygen: 5.8, ph: 8.31, temperature: 31.1, turbidity: 11.6 },
    chlorophyll: 9.4,
    bloom: bloom(25.212, 56.473, 2.2),
    event: "Fusion risk increased to 64% · warning threshold crossed",
    severity: "WARNING",
  },
  {
    title: "Bloom detected",
    narrative:
      "HARMFUL ALGAL BLOOM DETECTED. Simulated risk signal; biological confirmation would require sampling.",
    risk: 84,
    confidence: 93,
    exposure: 71,
    sensors: { oxygen: 5.2, ph: 8.42, temperature: 31.4, turbidity: 14.8 },
    chlorophyll: 21.7,
    bloom: bloom(25.201, 56.465, 2.35),
    event: "HARMFUL ALGAL BLOOM DETECTED · simulated risk signal",
    severity: "CRITICAL",
  },
  {
    title: "Predicted approach",
    narrative:
      "The estimated drift path approaches Intake A. Exposure window is a demo estimate, not a validated forecast.",
    risk: 87,
    confidence: 93,
    exposure: 81,
    sensors: { oxygen: 5, ph: 8.46, temperature: 31.5, turbidity: 16.2 },
    chlorophyll: 21.7,
    bloom: bloom(25.191, 56.449, 2.35, true),
    event: "Predicted trajectory intersects intake protection zone",
    severity: "CRITICAL",
  },
  {
    title: "Authorization required",
    narrative:
      "Review the recommended treatment. Replay waits here until an operator explicitly authorizes the cycle.",
    risk: 89,
    confidence: 93,
    exposure: 86,
    sensors: { oxygen: 4.9, ph: 8.48, temperature: 31.5, turbidity: 17.4 },
    chlorophyll: 21.7,
    bloom: bloom(25.184, 56.438, 2.35, true),
    event: "Localized ultrasound mitigation recommended · awaiting operator",
    severity: "CRITICAL",
  },
  {
    title: "Localized treatment",
    narrative:
      "Operator-authorized ultrasound is running. The simulated bloom footprint contracts as local conditions recover.",
    risk: 89,
    confidence: 90,
    exposure: 82,
    sensors: { oxygen: 5, ph: 8.44, temperature: 31.4, turbidity: 16.7 },
    chlorophyll: 21.7,
    bloom: bloom(25.181, 56.434, 2.3, true),
    event: "Duty-cycled ultrasound response started · simulation only",
    severity: "INFO",
  },
  {
    title: "Exposure declining",
    narrative:
      "Simulated aggregation and settling reduce the bloom footprint in place. This is a demonstration response, not measured effectiveness.",
    risk: 63,
    confidence: 86,
    exposure: 51,
    sensors: { oxygen: 5.7, ph: 8.3, temperature: 31, turbidity: 10.4 },
    chlorophyll: 21.7,
    bloom: bloom(25.184, 56.438, 1.92),
    event: "Simulated intake exposure declining · monitoring continues",
    severity: "WARNING",
  },
  {
    title: "Conditions stabilizing",
    narrative:
      "The simulated bloom overlay is dissipating. Local readings trend toward baseline while sensing continues.",
    risk: 38,
    confidence: 88,
    exposure: 28,
    sensors: { oxygen: 6.2, ph: 8.2, temperature: 30.5, turbidity: 6.7 },
    chlorophyll: 21.7,
    bloom: bloom(25.184, 56.438, 1.36),
    event: "Local risk downgraded to WATCH · cycle nearing completion",
    severity: "WATCH",
  },
  {
    title: "Scenario complete",
    narrative:
      "Treatment complete. The simulated bloom footprint has cleared from the map. Continue monitoring; this is not a verified field outcome.",
    risk: 18,
    confidence: 90,
    exposure: 15,
    sensors: { oxygen: 6.6, ph: 8.14, temperature: 30.1, turbidity: 4.1 },
    chlorophyll: 21.7,
    bloom: null,
    event:
      "Cycle complete · simulated bloom overlay cleared · monitoring resumed",
    severity: "INFO",
  },
];
