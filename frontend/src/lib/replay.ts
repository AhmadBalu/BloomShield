import { DEMO, FRAMES } from "@/data/scenario";
import type { Mode, OperationEvent, ReplayState } from "@/types/operations";
export type ReplayAction =
  | { type: "PLAY" | "PAUSE" | "STEP" | "TICK" | "STOP" | "RESTART" }
  | { type: "SPEED"; speed: 1 | 2 | 4 }
  | { type: "MODE"; mode: Mode }
  | { type: "AUTHORIZE"; acknowledged: boolean }
  | { type: "CHAMBER_TRIP" };
export const timeAt = (seconds: number) =>
  new Date(Date.parse(DEMO.start) + seconds * 1000).toISOString();
function event(stage: number, clock: number): OperationEvent {
  return {
    id: `stage-${stage}`,
    at: timeAt(clock),
    severity: FRAMES[stage].severity,
    message: FRAMES[stage].event,
  };
}
export function initialReplay(mode: Mode = "demo"): ReplayState {
  return {
    mode,
    stage: 0,
    stageTime: 0,
    clock: 0,
    playing: mode === "demo",
    speed: 1,
    treatment: "idle",
    treatmentElapsed: 0,
    authorizedAt: null,
    chamberTrip: false,
    events: mode === "demo" ? [event(0, 0)] : [],
  };
}
export function canAuthorize(s: ReplayState) {
  return (
    s.mode === "demo" &&
    s.stage === DEMO.recommendationStage &&
    s.treatment === "idle"
  );
}
function transition(s: ReplayState, stage: number): ReplayState {
  return {
    ...s,
    stage,
    stageTime: 0,
    playing:
      stage !== DEMO.recommendationStage &&
      stage !== DEMO.finalStage &&
      s.playing,
    events: s.events.some((e) => e.id === `stage-${stage}`)
      ? s.events
      : [...s.events, event(stage, s.clock)],
  };
}
function advance(s: ReplayState, delta: number, step = false): ReplayState {
  if (
    s.mode !== "demo" ||
    s.treatment === "stopped" ||
    s.stage === DEMO.finalStage ||
    (s.stage === DEMO.recommendationStage && s.treatment === "idle")
  )
    return { ...s, playing: false };
  const next = { ...s, clock: s.clock + delta, stageTime: s.stageTime + delta };
  if (s.treatment === "active") {
    next.treatmentElapsed = Math.min(
      DEMO.treatmentSeconds,
      s.treatmentElapsed + delta,
    );
    const target = Math.min(
      DEMO.finalStage,
      DEMO.treatmentStage + Math.floor(next.treatmentElapsed / 12),
    );
    let result = next;
    for (let stage = s.stage + 1; stage <= target; stage++)
      result = transition(result, stage);
    if (next.treatmentElapsed >= DEMO.treatmentSeconds)
      return { ...result, playing: false, treatment: "completed" };
    return result;
  }
  return step || next.stageTime >= DEMO.stageSeconds
    ? transition(next, Math.min(DEMO.recommendationStage, s.stage + 1))
    : next;
}
export function replayReducer(
  s: ReplayState,
  action: ReplayAction,
): ReplayState {
  switch (action.type) {
    case "MODE":
      return initialReplay(action.mode);
    case "RESTART":
      return { ...initialReplay(s.mode), speed: s.speed };
    case "SPEED":
      return { ...s, speed: action.speed };
    case "PLAY":
      return s.mode === "demo" &&
        s.stage !== DEMO.finalStage &&
        s.treatment !== "stopped" &&
        !canAuthorize(s)
        ? { ...s, playing: true }
        : s;
    case "PAUSE":
      return { ...s, playing: false };
    case "STEP":
      return advance(
        { ...s, playing: false },
        s.treatment === "active" ? 12 : DEMO.stageSeconds,
        true,
      );
    case "TICK":
      return s.playing ? advance(s, s.speed) : s;
    case "AUTHORIZE": {
      if (!action.acknowledged || !canAuthorize(s)) return s;
      const authorizedAt = timeAt(s.clock);
      return transition(
        {
          ...s,
          authorizedAt,
          treatment: "active",
          playing: true,
          events: [
            ...s.events,
            {
              id: `auth-${s.clock}`,
              at: authorizedAt,
              severity: "INFO",
              message: "Operator explicitly authorized the response sequence · DEMO",
            },
          ],
        },
        DEMO.treatmentStage,
      );
    }
    case "STOP":
      return s.treatment === "active"
        ? {
            ...s,
            playing: false,
            treatment: "stopped",
            events: [
              ...s.events,
              {
                id: `stop-${s.clock}`,
                at: timeAt(s.clock),
                severity: "CRITICAL",
                message: "EMERGENCY STOP · simulated response halted",
              },
            ],
          }
        : s;
    case "CHAMBER_TRIP": {
      // Simulated lysis excursion: the 0.2 µm monitor crosses its limit and the
      // the sequence reverts to baseline and the oxidant path stays closed. This
      // demonstrates the lysis guardrail (G-a).
      if (s.mode !== "demo" || s.treatment !== "active") return s;
      return {
        ...s,
        chamberTrip: true,
        playing: false,
        treatment: "stopped",
        events: [
          ...s.events,
          {
            id: `trip-${s.clock}`,
            at: timeAt(s.clock),
            severity: "CRITICAL",
            message:
              "LYSIS GUARDRAIL TRIPPED · sequence reverted to baseline, oxidant setpoint held (simulated guardrail test)",
          },
        ],
      };
    }
  }
}
export function dutyStage(s: ReplayState) {
  return s.treatment === "active"
    ? s.treatmentElapsed % (DEMO.pulseSeconds + DEMO.restSeconds) <
      DEMO.pulseSeconds
      ? "RESPONSE ACTIVE"
      : "MONITORING"
    : "STANDBY";
}
