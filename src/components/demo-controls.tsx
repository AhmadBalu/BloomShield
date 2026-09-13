"use client";
import {
  ArrowClockwise,
  CaretRight,
  Pause,
  Play,
  SkipForward,
} from "@phosphor-icons/react";
import type { Dispatch } from "react";
import { DEMO, FRAMES } from "@/data/scenario";
import { canAuthorize, type ReplayAction } from "@/lib/replay";
import type { ReplayState } from "@/types/operations";
export function DemoControls({
  state,
  dispatch,
}: {
  state: ReplayState;
  dispatch: Dispatch<ReplayAction>;
}) {
  const locked =
    canAuthorize(state) ||
    state.treatment === "stopped" ||
    state.stage === DEMO.finalStage;
  if (state.mode === "live")
    return (
      <section className="replay-dock live-dock">
        <div>
          <strong>Live integrations are not connected</strong>
          <p>
            Switch to Demo to explore the complete monitoring and response
            workflow.
          </p>
        </div>
        <button
          className="primary"
          onClick={() => dispatch({ type: "MODE", mode: "demo" })}
        >
          Open Demo Mode <CaretRight size={16} />
        </button>
      </section>
    );
  return (
    <section className="replay-dock" aria-label="Historical scenario replay">
      <div className="replay-top">
        <div className="replay-title">
          <span className="demo-label">DEMO REPLAY</span>
          <strong>2008–09 Gulf bloom scenario</strong>
          <span className="replay-description">
            Historical inspiration. Sensor and model telemetry are simulated.
          </span>
        </div>
        <div className="replay-state" aria-live="polite">
          {canAuthorize(state)
            ? "Awaiting operator authorization"
            : state.treatment === "stopped"
              ? "Stopped · restart to replay"
              : state.stage === DEMO.finalStage
                ? "Scenario complete"
                : state.playing
                  ? "Replay running"
                  : "Replay paused"}
        </div>
      </div>
      <div className="replay-bottom">
        <div className="playback">
          <button
            className="play-button"
            aria-label={state.playing ? "Pause replay" : "Play replay"}
            disabled={locked}
            onClick={() => dispatch({ type: state.playing ? "PAUSE" : "PLAY" })}
          >
            {state.playing ? (
              <Pause size={17} weight="fill" />
            ) : (
              <Play size={17} weight="fill" />
            )}
          </button>
          <button
            className="icon-button"
            aria-label="Restart replay"
            title="Restart scenario"
            onClick={() => dispatch({ type: "RESTART" })}
          >
            <ArrowClockwise size={19} />
          </button>
          <button
            className="icon-button"
            aria-label="Step forward"
            title="Advance one stage"
            disabled={locked}
            onClick={() => dispatch({ type: "STEP" })}
          >
            <SkipForward size={20} />
          </button>
          <select
            aria-label="Playback speed"
            value={state.speed}
            onChange={(e) =>
              dispatch({
                type: "SPEED",
                speed: Number(e.target.value) as 1 | 2 | 4,
              })
            }
          >
            <option value={1}>1×</option>
            <option value={2}>2×</option>
            <option value={4}>4×</option>
          </select>
        </div>
        <div
          className="stage-track"
          aria-label={`Stage ${state.stage + 1} of ${FRAMES.length}`}
        >
          {FRAMES.map((frame, i) => (
            <div
              key={frame.title}
              title={frame.title}
              className={`stage-segment ${i < state.stage ? "done" : i === state.stage ? "current" : ""}`}
            >
              <span />
              {[0, 2, 4, 6, 8, 10].includes(i) && (
                <small>
                  {
                    [
                      "Baseline",
                      "",
                      "Local sensing",
                      "",
                      "Bloom detected",
                      "",
                      "Authorize",
                      "",
                      "Mitigate",
                      "",
                      "Complete",
                    ][i]
                  }
                </small>
              )}
            </div>
          ))}
        </div>
        <span className="stage-counter">
          <strong>{String(state.stage + 1).padStart(2, "0")}</strong> /{" "}
          {FRAMES.length}
        </span>
      </div>
    </section>
  );
}
