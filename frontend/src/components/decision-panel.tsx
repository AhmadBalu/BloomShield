"use client";
import { useState } from "react";
import { ArrowRight, Scales, ShieldCheck, WarningCircle } from "@phosphor-icons/react";
import {
  DECISION_DEFAULTS,
  PREPARATION_ACTIONS,
  THRESHOLD_SENSITIVITY,
  headlineHoldsFrom,
  makeDecisionModel,
  decide,
  expectedValue,
} from "@/data/forecast";

const sar = (n: number) => "SAR " + Math.round(n).toLocaleString("en-US");

/**
 * Risk-and-cost decision layer — SIMULATED.
 * Decides PRE-DOSE / THROTTLE now versus WAIT, weighing false-alarm cost against
 * bloom-hit cost. Raw forecasts do not answer this; the decision layer does.
 */
export function DecisionPanel() {
  const [probability, setProbability] = useState(DECISION_DEFAULTS.p);

  const model = makeDecisionModel(
    probability,
    DECISION_DEFAULTS.cFalseAlarmSar,
    DECISION_DEFAULTS.cHitSar,
    DECISION_DEFAULTS.cMitigatedSar,
  );
  const { label, act, expectedValueText } = decide(model);
  const { evAct, evWait } = expectedValue(model);

  const pPct = Math.round(model.p * 100);
  const thresholdPct = model.thresholdP * 100;

  return (
    <section className={`decision-panel panel ${act ? "act" : "wait"}`} aria-label="Risk and cost decision">
      <div className="panel-heading">
        <div>
          <h2>Risk &amp; cost decision</h2>
          <p>Act now versus wait — the layer a raw forecast leaves out.</p>
        </div>
        <span className="dp-badge">SIMULATED</span>
      </div>

      <div className={`dp-verdict ${act ? "act" : "wait"}`} role="status">
        {act ? <ShieldCheck size={22} weight="duotone" /> : <WarningCircle size={22} weight="duotone" />}
        <div>
          <strong>{label}</strong>
          <span>{expectedValueText}</span>
        </div>
      </div>

      <div className="dp-options">
        <div className={`dp-option ${act ? "chosen" : ""}`}>
          <span className="eyebrow">ACT NOW</span>
          <strong>Pre-dose / throttle</strong>
          <small>
            Stage coagulant and chemicals, clear storage, hold oxidant flat. Cost
            is incurred whether or not the bloom arrives.
          </small>
          <div className="dp-option-cost">
            <span>Expect to spend</span>
            <b>{sar(evAct)}</b>
          </div>
        </div>
        <div className={`dp-option ${!act ? "chosen" : ""}`}>
          <span className="eyebrow">WAIT</span>
          <strong>Monitor</strong>
          <small>
            Do nothing until the bloom is confirmed. Cheapest if it never comes;
            most expensive if it does.
          </small>
          <div className="dp-option-cost">
            <span>Expect to spend</span>
            <b>{sar(evWait)}</b>
          </div>
        </div>
      </div>

      <div className="dp-econ">
        <div className="dp-econ-row">
          <span>
            C<sub>fa</sub> · cost of acting and being wrong
          </span>
          <strong>{sar(model.cFalseAlarmSar)}</strong>
        </div>
        <div className="dp-econ-row">
          <span>
            C<sub>hit</sub> · cost if the bloom hits while we waited
          </span>
          <strong>{sar(model.cHitSar)}</strong>
        </div>
        <div className="dp-econ-row">
          <span>
            C<sub>mit</sub> · residual cost if it hits, but prepared
          </span>
          <strong>{sar(model.cMitigatedSar)}</strong>
        </div>
        <div className="dp-econ-row derived">
          <span>
            R = (C<sub>hit</sub> − C<sub>mit</sub>) / C<sub>fa</sub>
          </span>
          <strong>R = {model.ratio.toFixed(0)}</strong>
        </div>
        <div className="dp-econ-row derived">
          <span>
            p* = C<sub>fa</sub> / (C<sub>fa</sub> + (C<sub>hit</sub> − C
            <sub>mit</sub>)) = 1/(1+R)
          </span>
          <strong>p* = {(model.thresholdP * 100).toFixed(1)}%</strong>
        </div>
      </div>

      <p className="dp-rule">
        <strong>Rule:</strong> act when p exceeds p* = C<sub>fa</sub> / (C
        <sub>fa</sub> + (C<sub>hit</sub> − C<sub>mit</sub>)), equivalently p* =
        1/(1+R). Here R = {model.ratio.toFixed(0)}, so the threshold is only ~
        {thresholdPct.toFixed(1)}%.
      </p>

      {/* The threshold is a RATIO of two modelled costs, so the honest output is a
          band and a condition — not one precise percentage. See E38 / forecast.ts. */}
      <div className="dp-sensitivity">
        <div className="dp-sens-head">
          <span>How much does that 9% depend on numbers we chose?</span>
          <em className="rp-modelled">estimated</em>
        </div>
        <div className="dp-sens-rows">
          {THRESHOLD_SENSITIVITY.map((s) => (
            <span
              key={s.ratio}
              className={`dp-sens-cell ${s.ratio === 10 ? "base" : ""}`}
              title={`R = ${s.ratio} → p* = ${(s.thresholdP * 100).toFixed(1)}%`}
            >
              <i>R {s.ratio}</i>
              <b>{(s.thresholdP * 100).toFixed(1)}%</b>
            </span>
          ))}
        </div>
        <p className="dp-sens-note">
          <WarningCircle size={12} weight="fill" /> Because R is a <b>ratio</b>, an equal
          error in both costs cancels — what matters is whether the ratio holds. The
          headline only stands while <b>R ≳ {headlineHoldsFrom(0.1).toFixed(0)}</b> (the
          avoided hit worth about {headlineHoldsFrom(0.1).toFixed(0)}× a false alarm). Drop
          to R = 2.5 and the same rule says <b>wait</b> on a 10% signal. Calibrating R from
          one plant&rsquo;s false-alarm and hit records is what closes this.
        </p>
      </div>

      <div className="dp-gauge" aria-label="Probability threshold gauge">
        <div className="dp-gauge-track">
          <span
            className="dp-gauge-act-zone"
            style={{ width: `${thresholdPct}%` }}
            aria-hidden
          />
          <span
            className="dp-gauge-threshold"
            style={{ left: `${thresholdPct}%` }}
            title={`threshold p* = ${thresholdPct.toFixed(1)}%`}
          >
            <b>p* {thresholdPct.toFixed(1)}%</b>
          </span>
          <span
            className="dp-gauge-current"
            style={{ left: `${pPct}%` }}
            title={`current p = ${pPct}%`}
          >
            <b>p {pPct}%</b>
          </span>
        </div>
        <div className="dp-gauge-labels">
          <span>0% — WAIT zone</span>
          <span>threshold p* = {thresholdPct.toFixed(1)}%</span>
          <span>100% — ACT zone</span>
        </div>
      </div>

      <div className="dp-slider">
        <label htmlFor="dp-prob">
          Vary bloom probability p
          <span>
            <b>{pPct}%</b>
          </span>
        </label>
        <input
          id="dp-prob"
          type="range"
          min={0}
          max={100}
          step={1}
          value={pPct}
          onChange={(e) => setProbability(Number(e.target.value) / 100)}
          aria-valuemin={0}
          aria-valuemax={100}
          aria-valuenow={pPct}
          aria-label="Bloom probability"
        />
        <p className="microcopy">
          Drag to watch the decision flip at p* = {thresholdPct.toFixed(1)}%. Below
          it the panel says WAIT; at or above it, ACT — no human judgement call
          needed to find the line.
        </p>
      </div>

      <div className="dp-insight">
        <Scales size={18} weight="duotone" />
        <p>
          <strong>Why the bar is so low:</strong> avoiding a bloom hit saves far
          more than a false alarm costs (R = {model.ratio.toFixed(0)} in the
          default), so the threshold sits at only ~{thresholdPct.toFixed(1)}%. Even
          a fairly unlikely forecast justifies pre-dosing. A raw forecast gives you
          a probability; it never tells you this. The decision layer does.
        </p>
      </div>

      <div className="dp-actions">
        <div className="dp-actions-head">
          <span className="eyebrow">WHEN THE ANSWER IS ACT — PRE-POSITION NOW</span>
          <span className="dp-actions-cost">
            staging ≈ {sar(PREPARATION_ACTIONS.reduce((s, a) => s + (a.costSar ?? 0), 0))} · SIMULATED
          </span>
        </div>
        <ul>
          {PREPARATION_ACTIONS.map((a) => (
            <li key={a.action}>
              <span className="dp-action-lead">
                {"\u2264"}
                {a.leadHours} h
              </span>
              <span className="dp-action-body">
                <b>{a.action}</b>
                <small>{a.note}</small>
              </span>
            </li>
          ))}
        </ul>
      </div>

      <p className="microcopy dp-foot">
        <ArrowRight size={13} /> Costs are modelled from the project&rsquo;s existing
        Fouling-Cost-Impact economy (avoided hit 250,000 SAR; false alarm 25,000
        SAR), not from a specific plant. No online TEP/AOM sensor is claimed —
        surrogate parameters only.
      </p>
    </section>
  );
}