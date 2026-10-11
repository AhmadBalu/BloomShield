// Layer B — the response train (v4).
// All values here describe a SIMULATED response sequence. Nothing in this file is
// a measured engineering result. Removal and energy figures are modelled targets
// pending one plant's records; see v4/architecture/CONTROLLER_SPEC.md and
// v4/research/EVIDENCE_LEDGER.md.
//
// v4 note: there is NO BloomShield device here. The train is the plant's own kit
// (depth-selectable draw, gentle coagulation + DAF, UF with in-line coagulation),
// sequenced by the controller. Acoustic treatment of bloom water was ruled out on
// throughput grounds in v3 and is not part of v4.

export type ChamberMode = "STANDBY" | "EVENT" | "ISOLATING" | "FAULT";

export interface ChamberMetrics {
  /** Share of intake flow routed through the sequenced response train, percent. */
  slipstreamPct: number;
  /** Chlorophyll-a entering the train, µg/L. */
  inletChlorophyll: number;
  /** Chlorophyll-a leaving the train, µg/L. */
  outletChlorophyll: number;
  /** Modelled response effect, percent. SIMULATED — pending a plant pilot. */
  removalPct: number;
  /** 0.2 µm filtrate lysis signal, percent. Above the limit the train reverts to baseline. */
  lysisPct: number;
  /** Modelled specific-energy delta of the response, kWh/m³. */
  energyKwhPerM3: number;
  /** Ferric chloride dose the plant is running, mg Fe/L — inside the plant's own envelope. */
  ferricDoseMgPerL: number;
  /** Response-train runtime this event, minutes. */
  runtimeMinutes: number;
}

export interface ChamberSnapshot {
  mode: ChamberMode;
  /** True when the lysis guardrail has tripped and the sequence reverted to baseline. */
  tripped: boolean;
  metrics: ChamberMetrics;
  note: string;
}
