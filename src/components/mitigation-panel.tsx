"use client";
import { useEffect, useRef, useState, type Dispatch } from "react";
import {
  ArrowRight,
  CheckCircle,
  Clock,
  Lightning,
  LockKey,
  ShieldCheck,
  Stop,
  Warning,
  X,
} from "@phosphor-icons/react";
import { DEMO, FRAMES } from "@/data/scenario";
import { canAuthorize, dutyStage, type ReplayAction } from "@/lib/replay";
import type { OperationsSnapshot, ReplayState } from "@/types/operations";
import { DataRow, SourceBadge } from "./ui";
export function MitigationPanel({
  state,
  snapshot,
  dispatch,
}: {
  state: ReplayState;
  snapshot: OperationsSnapshot;
  dispatch: Dispatch<ReplayAction>;
}) {
  const [reviewing, setReviewing] = useState(false);
  const recommended = canAuthorize(state),
    active = state.treatment === "active",
    stopped = state.treatment === "stopped",
    completed = state.treatment === "completed";
  const title =
    state.mode === "live"
      ? "Control unavailable"
      : active
        ? "Treatment active"
        : stopped
          ? "Emergency stop applied"
          : completed
            ? "Cycle complete"
            : recommended
              ? "Mitigation recommended"
              : "Monitoring & response";
  return (
    <section
      className={`mitigation-panel ${recommended ? "recommended" : ""} ${active ? "treating" : ""}`}
      aria-label="Mitigation control"
    >
      <div className="mitigation-heading">
        <span className="mitigation-icon">
          {active ? (
            <Lightning size={21} />
          ) : stopped ? (
            <Stop size={21} />
          ) : completed ? (
            <CheckCircle size={21} />
          ) : (
            <ShieldCheck size={21} />
          )}
        </span>
        <div>
          <span className="eyebrow">OPERATOR CONTROL</span>
          <h2>{title}</h2>
        </div>
      </div>
      {active ? (
        <>
          <div className="treatment-timer">
            <strong data-testid="treatment-timer">
              {String(Math.floor(state.treatmentElapsed / 60)).padStart(2, "0")}
              :{String(state.treatmentElapsed % 60).padStart(2, "0")}
            </strong>
            <span>
              {DEMO.treatmentSeconds - state.treatmentElapsed}s remaining
              <br />
              <b>{dutyStage(state)}</b>
            </span>
          </div>
          <div className="cycle-track">
            <span
              style={{
                width: `${(state.treatmentElapsed / DEMO.treatmentSeconds) * 100}%`,
              }}
            />
          </div>
          <div className="treatment-stats">
            <span>
              Battery <b>{snapshot.buoy.data?.battery}%</b>
            </span>
            <span>
              Draw{" "}
              <b>
                {dutyStage(state) === "PULSE ON"
                  ? DEMO.treatmentWatts
                  : DEMO.idleWatts}{" "}
                W est.
              </b>
            </span>
          </div>
          <DataRow label="Intake exposure index (simulated)">
            {snapshot.risk.data?.exposure} / 100
          </DataRow>
          <button
            className="danger-button"
            onClick={() => dispatch({ type: "STOP" })}
          >
            <Stop size={16} weight="fill" /> Emergency Stop
          </button>
          <p className="microcopy">
            Simulated cycle · {DEMO.pulseSeconds}s pulse / {DEMO.restSeconds}s
            rest · {DEMO.treatmentSeconds}s total.
            <br />
            Parameters pending bench validation.
          </p>
        </>
      ) : (
        <>
          <p>
            {state.mode === "live"
              ? "Connect validated telemetry and command delivery before enabling physical controls."
              : stopped
                ? "The simulated transducer is de-energized. The current risk remains unresolved. Restart to run a new scenario."
                : completed
                  ? "Simulated bloom footprint cleared. Operator-authorized cycle complete; continue monitoring."
                  : recommended
                    ? "Risk exceeds 75% and the predicted drift approaches Intake A. Review a localized non-lytic ultrasound cycle."
                    : "BS-01 is standing by. Treatment requires a risk recommendation and explicit operator authorization."}
          </p>
          {recommended && (
            <div className="treatment-recommendation">
              <DataRow label="Treatment">Non-lytic ultrasound</DataRow>
              <DataRow label="Target">BS-01 · Intake A</DataRow>
              <DataRow label="Duty cycle">Demo configuration</DataRow>
            </div>
          )}
          <button
            className={recommended ? "primary authorize-button" : "secondary"}
            disabled={!recommended}
            onClick={() => setReviewing(true)}
          >
            {recommended ? (
              <>
                Review & Authorize Treatment <ArrowRight size={16} />
              </>
            ) : (
              <>
                <LockKey size={15} />
                {completed
                  ? "Response recorded"
                  : stopped
                    ? "Cycle stopped"
                    : state.mode === "live"
                      ? "Live actuation unavailable"
                      : "No intervention required"}
              </>
            )}
          </button>
          <div className="operator-note">
            <LockKey size={12} /> Operator-confirmed · no autonomous activation
          </div>
        </>
      )}
      {reviewing && recommended && (
        <AuthorizationModal
          state={state}
          snapshot={snapshot}
          close={() => setReviewing(false)}
          authorize={() => {
            dispatch({ type: "AUTHORIZE", acknowledged: true });
            setReviewing(false);
          }}
        />
      )}
    </section>
  );
}
function AuthorizationModal({
  state,
  snapshot,
  close,
  authorize,
}: {
  state: ReplayState;
  snapshot: OperationsSnapshot;
  close: () => void;
  authorize: () => void;
}) {
  const dialog = useRef<HTMLDialogElement>(null),
    [acknowledged, setAcknowledged] = useState(false);
  useEffect(() => {
    const element = dialog.current;
    element?.showModal();
    return () => element?.close();
  }, []);
  const dismiss = () => {
    dialog.current?.close();
    close();
  };
  return (
    <dialog
      className="authorization-modal"
      ref={dialog}
      aria-labelledby="authorization-title"
      aria-describedby="authorization-description"
      onCancel={dismiss}
    >
      <div className="modal-top">
        <span className="modal-symbol">
          <ShieldCheck size={27} />
        </span>
        <button
          className="icon-button"
          aria-label="Close authorization"
          onClick={dismiss}
        >
          <X size={20} />
        </button>
      </div>
      <SourceBadge />
      <h2 id="authorization-title">Authorize ultrasonic treatment</h2>
      <p id="authorization-description">
        This workflow represents a physical intervention at the intake. In this
        demo, no command is sent to hardware.
      </p>
      <div className="authorization-facts">
        <DataRow label="Unit / protected zone">BS-01 / Intake A</DataRow>
        <DataRow label="Treatment mode">Non-lytic ultrasound</DataRow>
        <DataRow label="Duty cycle">
          {DEMO.pulseSeconds}s pulse / {DEMO.restSeconds}s rest ·{" "}
          {DEMO.treatmentSeconds}s total
        </DataRow>
        <DataRow label="Risk / model confidence">
          {snapshot.risk.data?.score}% / {snapshot.risk.data?.confidence}%
        </DataRow>
      </div>
      <div className="modal-warning">
        <Warning size={19} />
        <p>
          Simulated configuration only. Marine acoustic parameters and treatment
          effectiveness are pending bench and field validation.
        </p>
      </div>
      <p className="authorization-reason">
        Reason: the predicted bloom trajectory approaches the protected intake
        zone.
      </p>
      <label className="acknowledgment">
        <input
          type="checkbox"
          checked={acknowledged}
          onChange={(e) => setAcknowledged(e.target.checked)}
        />
        <span>I confirm authorization of this treatment cycle.</span>
      </label>
      <div className="modal-actions">
        <button className="secondary" onClick={dismiss}>
          Cancel
        </button>
        <button
          className="primary"
          disabled={!acknowledged || !canAuthorize(state)}
          onClick={() => {
            if (acknowledged) {
              dialog.current?.close();
              authorize();
            }
          }}
        >
          <Lightning size={17} /> Authorize Treatment
        </button>
      </div>
    </dialog>
  );
}
export function IncidentSummary({ state }: { state: ReplayState }) {
  if (state.treatment !== "completed") return null;
  return (
    <section className="incident-summary" aria-label="Scenario complete">
      <div className="summary-title">
        <CheckCircle size={28} weight="duotone" />
        <div>
          <span className="eyebrow">DEMONSTRATION OUTCOME</span>
          <h2>Scenario complete. Monitoring continues.</h2>
        </div>
        <SourceBadge />
      </div>
      <div className="summary-grid">
        <div>
          <span>Peak intake risk</span>
          <strong>{DEMO.peakRisk}%</strong>
          <small>Simulated risk score</small>
        </div>
        <div>
          <span>Early-warning lead time</span>
          <strong>{DEMO.leadTimeHours} h</strong>
          <small>Demo estimate</small>
        </div>
        <div>
          <span>Exposure reduction</span>
          <strong>
            {Math.round(
              (1 -
                FRAMES[DEMO.finalStage].exposure /
                  FRAMES[DEMO.recommendationStage].exposure) *
                100,
            )}
            %
          </strong>
          <small>
            Simulated index: {FRAMES[DEMO.recommendationStage].exposure} →{" "}
            {FRAMES[DEMO.finalStage].exposure}
          </small>
        </div>
        <div>
          <span>Treatment response</span>
          <strong className="summary-authorized">
            <CheckCircle size={17} /> Authorized
          </strong>
          <small>{state.authorizedAt?.slice(11, 19)} UTC · demo clock</small>
        </div>
      </div>
      <p>
        <Clock size={14} /> No shutdown occurs in this scripted scenario. These
        outcomes are not measured engineering results or proof of protection.
      </p>
    </section>
  );
}
