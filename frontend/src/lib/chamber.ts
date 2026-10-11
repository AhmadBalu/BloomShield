import { CHAMBER } from "@/data/chamber-scenario";
import { DEMO, FRAMES } from "@/data/scenario";
import type { ChamberMetrics, ChamberSnapshot } from "@/types/chamber";
import type { ReplayState } from "@/types/operations";

/** Linear interpolation, clamped. */
function ramp(from: number, to: number, t: number) {
  return from + (to - from) * Math.min(Math.max(t, 0), 1);
}

/**
 * Derive the Tier 2 chamber snapshot from the replay state.
 *
 * The chamber is a *separate system* from the buoy. It only enters EVENT mode
 * after an operator authorizes treatment, and it trips if the modelled lysis
 * signal crosses the monitor limit.
 *
 * Every number below is simulated. `removalPct` in particular is a modelled
 * target — the bench test exists to replace it with a measurement.
 */
export function deriveChamber(state: ReplayState): ChamberSnapshot {
  const inDemo = state.mode === "demo";
  const eventActive = state.treatment === "active";
  const progress = Math.min(
    state.treatmentElapsed / Math.max(DEMO.treatmentSeconds, 1),
    1,
  );

  // Bloom chlorophyll at the intake, from the live scenario frame.
  const inlet = inDemo ? FRAMES[state.stage].chlorophyll : 0;

  if (!inDemo) {
    return {
      mode: "STANDBY",
      tripped: false,
      metrics: emptyMetrics(inlet),
      note: "No response train is connected in live mode. Advisory only.",
    };
  }

  if (state.chamberTrip) {
    return {
      mode: "FAULT",
      tripped: true,
      metrics: {
        ...emptyMetrics(inlet),
        slipstreamPct: 0,
        // Lysis climbed past the guardrail limit and the sequence reverted to baseline.
        lysisPct: CHAMBER.lysisLimitPct + 3.4,
        runtimeMinutes: Math.round(state.treatmentElapsed / 60),
      },
      note: "Lysis guardrail tripped. Sequence reverted to baseline and the oxidant path stayed closed.",
    };
  }

  if (state.treatment === "stopped") {
    return {
      mode: "ISOLATING",
      tripped: false,
      metrics: { ...emptyMetrics(inlet), slipstreamPct: 0 },
      note: "Emergency stop. Sequence reverting to the plant's baseline response.",
    };
  }

  if (!eventActive) {
    return {
      mode: "STANDBY",
      tripped: false,
      metrics: emptyMetrics(inlet),
      note:
        state.treatment === "completed"
          ? "Event complete. Response train returned to standby."
          : "Standby. The response train engages only on an operator-authorized event.",
    };
  }

  // EVENT mode — the response sequence is running.
  const slipstreamPct = ramp(
    CHAMBER.slipstreamNominalPct,
    CHAMBER.slipstreamEventMaxPct * 0.4,
    progress,
  );
  // Modelled response effect ramping in as the sequence takes hold. SIMULATED TARGET.
  const removalPct = ramp(0, 62, progress) * (progress < 0.95 ? 1 : 0.9);
  const outlet = inlet * (1 - removalPct / 100);
  // Lysis stays comfortably below the limit during a nominal event.
  const lysisPct = ramp(0.4, 2.1, progress);
  const ferricDoseMgPerL = ramp(
    CHAMBER.ferricBloomMgPerL,
    CHAMBER.ferricNormalMgPerL,
    progress * 0.6,
  );

  return {
    mode: "EVENT",
    tripped: false,
    metrics: {
      slipstreamPct,
      inletChlorophyll: inlet,
      outletChlorophyll: outlet,
      removalPct,
      lysisPct,
      energyKwhPerM3: CHAMBER.energyTargetKwhPerM3,
      ferricDoseMgPerL,
      runtimeMinutes: Math.round(state.treatmentElapsed / 60),
    },
    note: "Response mode. Modelled effect shown — SIMULATED, pending one plant's records.",
  };
}

function emptyMetrics(inlet: number): ChamberMetrics {
  return {
    slipstreamPct: 0,
    inletChlorophyll: inlet,
    outletChlorophyll: inlet,
    removalPct: 0,
    lysisPct: 0,
    energyKwhPerM3: 0,
    ferricDoseMgPerL: CHAMBER.ferricNormalMgPerL,
    runtimeMinutes: 0,
  };
}
