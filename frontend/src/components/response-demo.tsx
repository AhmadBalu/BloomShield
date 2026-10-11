"use client";
import { useMemo, useState } from "react";
import { CheckCircle, Info, Warning } from "@phosphor-icons/react";
import {
  RESPONSES,
  SCENARIOS,
  type ResponseKey,
  type ScenarioKey,
} from "@/data/bloomshield";

export function ResponseDemo() {
  const [scenarioKey, setScenarioKey] = useState<ScenarioKey>("warning");
  const [choice, setChoice] = useState<ResponseKey>("capture");

  const scenario = useMemo(
    () => SCENARIOS.find((s) => s.key === scenarioKey) ?? SCENARIOS[2],
    [scenarioKey],
  );
  const chosen = useMemo(
    () => RESPONSES.find((r) => r.key === choice) ?? RESPONSES[2],
    [choice],
  );

  const isRecommended = chosen.key === scenario.recommended;
  const verdict = chosen.naive
    ? "This is what most plants do today — and exactly why the membrane fouls."
    : isRecommended
      ? "This matches the system's recommendation for the current conditions."
      : "A valid choice — but not what the system would recommend right now.";

  return (
    <section className="section" id="demo">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">Live demo</span>
          <h2>Pick a bloom. Pick a response. See the membrane.</h2>
          <p>
            A bloom develops on the left. Choose how the plant answers it, and watch the
            TEP load that reaches the membrane — and the production you keep. All values
            are modelled.
          </p>
        </div>

        <div className="demo">
          {/* Scenario column */}
          <div className="demo-col">
            <span className="demo-label">1 · Bloom conditions</span>
            <div className="seg" role="radiogroup" aria-label="Bloom conditions">
              {SCENARIOS.map((s) => (
                <button
                  key={s.key}
                  type="button"
                  role="radio"
                  aria-checked={s.key === scenarioKey}
                  className={`seg-btn ${s.key === scenarioKey ? "on" : ""}`}
                  onClick={() => setScenarioKey(s.key)}
                >
                  {s.label}
                </button>
              ))}
            </div>

            <div className="risk-meter">
              <div className="risk-meter-top">
                <span>Intake risk</span>
                <strong>{scenario.risk}%</strong>
              </div>
              <div className="risk-track">
                <span style={{ width: `${scenario.risk}%` }} />
              </div>
              <p className="demo-note">{scenario.note}</p>
            </div>

            <div className="rec">
              <Info size={15} weight="duotone" />
              <span>
                System recommendation:{" "}
                <strong>
                  {RESPONSES.find((r) => r.key === scenario.recommended)?.name}
                </strong>
              </span>
            </div>
          </div>

          {/* Choice column */}
          <div className="demo-col">
            <span className="demo-label">2 · Response</span>
            <div className="choice-list" role="radiogroup" aria-label="Response">
              {RESPONSES.map((r) => (
                <button
                  key={r.key}
                  type="button"
                  role="radio"
                  aria-checked={r.key === choice}
                  className={`choice ${r.key === choice ? "on" : ""} ${r.naive ? "naive" : ""}`}
                  onClick={() => setChoice(r.key)}
                >
                  <span className="choice-num">{r.n}</span>
                  <span className="choice-body">
                    <strong>{r.name}</strong>
                    <small>{r.tagline}</small>
                  </span>
                  <span className="choice-radio" aria-hidden="true" />
                </button>
              ))}
            </div>
          </div>

          {/* Outcome column */}
          <div className="demo-col demo-outcome">
            <span className="demo-label">3 · Outcome</span>

            <div className="outcome">
              <div className="outcome-row">
                <span className="outcome-name">TEP reaching membrane</span>
                <span className={`outcome-val ${barTone(chosen.tepToMembrane, true)}`}>
                  {chosen.tepToMembrane}%
                </span>
              </div>
              <div className="bar">
                <span
                  className={`bar-fill ${barTone(chosen.tepToMembrane, true)}`}
                  style={{ width: `${chosen.tepToMembrane}%` }}
                />
              </div>
            </div>

            <div className="outcome">
              <div className="outcome-row">
                <span className="outcome-name">Production kept</span>
                <span className={`outcome-val ${barTone(chosen.uptime, false)}`}>
                  {chosen.uptime}%
                </span>
              </div>
              <div className="bar">
                <span
                  className={`bar-fill ${barTone(chosen.uptime, false)}`}
                  style={{ width: `${chosen.uptime}%` }}
                />
              </div>
            </div>

            <div className={`verdict ${chosen.naive ? "bad" : isRecommended ? "good" : "neutral"}`}>
              {chosen.naive ? (
                <Warning size={16} weight="fill" />
              ) : isRecommended ? (
                <CheckCircle size={16} weight="fill" />
              ) : (
                <Info size={16} weight="duotone" />
              )}
              <p>{verdict}</p>
            </div>

            <p className="demo-note">
              Lysis: <strong>{chosen.lysis}</strong>. The shared rule — never add lysis —
              is what keeps the first bar low.
            </p>
          </div>
        </div>

        <p className="demo-disclaimer">
          Illustration only. Figures are modelled targets pending one plant&rsquo;s real
          bloom and membrane records.
        </p>
      </div>
    </section>
  );
}

function barTone(value: number, lowerIsBetter: boolean) {
  const good = lowerIsBetter ? value <= 30 : value >= 80;
  const bad = lowerIsBetter ? value >= 60 : value <= 50;
  if (good) return "good";
  if (bad) return "bad";
  return "mid";
}
