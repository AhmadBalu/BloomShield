// Layer B — response-train constants (v4).
//
// These are the demo's scripted values for the sequenced response: depth bias,
// gentle coagulation + DAF, then UF with in-line coagulation. They are the design
// intent, NOT measured results — they are replaced by a real plant's records in the
// M1 retrospective. See v4/architecture/CONTROLLER_SPEC.md.
//
// v4 note: no physical treatment device exists in this design. Coagulant dosing stays
// inside the plant's own envelope, and the oxidant setpoint is never raised for cell
// control (guardrail G-a).

export const CHAMBER = {
  unit: "RESP-01",
  /** Operating envelope: 1–5% of intake normally, up to ~10% in response mode. */
  slipstreamStandbyPct: 0,
  slipstreamNominalPct: 2.5,
  slipstreamEventMaxPct: 10,
  /** 0.2 µm filtrate lysis monitor: above this the train reverts to baseline instantly. */
  lysisLimitPct: 5,
  /** Reference plant: Ras Al Khair design flow (Amato et al. 2013). */
  referencePlantM3PerH: 39654,
  /** Modelled specific-energy delta of the response, kWh/m³ (plant auxiliary). */
  energyLabKwhPerM3: 3.6,
  /** Design target for the auxiliary energy delta. Unproven at scale. */
  energyTargetKwhPerM3: 1.0,
  /** Ferric dosing: inside the plant's own design range; the verified bloom-mode
   *  reference is 1–4 mg Fe/L with in-line coagulation (Evides Oosterschelde). */
  ferricNormalMgPerL: 4,
  ferricBloomMgPerL: 12,
  ferricDoseRiskMgPerL: 10,
  /** Advisory cadence proposed for the response plan. */
  pulseSeconds: 10,
  restSeconds: 300,
  note: "Simulated response train. Response-effect and energy figures are modelled targets pending one plant's records.",
} as const;
