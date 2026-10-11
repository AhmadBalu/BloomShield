"use client";
import { useState } from "react";
import { ShieldWarning } from "@phosphor-icons/react";
import { RESPONSES, type ResponseKey } from "@/data/bloomshield";
import type { ChamberSnapshot } from "@/types/chamber";
import { SourceBadge } from "./ui";

const MODE_COPY: Record<ChamberSnapshot["mode"], string> = {
  STANDBY: "Standby",
  EVENT: "Response active",
  ISOLATING: "Isolating",
  FAULT: "Reverted to baseline",
};

/**
 * Tier 2 in the demo cockpit — the response menu.
 *
 * The plant keeps the choice: avoidance, separation, polish or pause. Every
 * option is lysis-free; the shared rule is stated once, at the bottom.
 */
export function ResponsePanel({
  chamber,
  riskScore = 0,
  demo = true,
}: {
  chamber: ChamberSnapshot;
  riskScore?: number;
  demo?: boolean;
}) {
  const recommended: ResponseKey =
    riskScore >= 85 ? "polish" : riskScore >= 55 ? "capture" : "intercept";
  const [selected, setSelected] = useState<ResponseKey>(recommended);
  const chosen = RESPONSES.find((r) => r.key === selected) ?? RESPONSES[1];

  return (
    <section className={`response-panel mode-${chamber.mode.toLowerCase()}`} aria-label="Tier 2 response">
      <div className="panel-heading response-heading">
        <div>
          <span className="eyebrow tier-eyebrow">TIER 2 · RESPONSE</span>
          <h2>
            <ShieldWarning size={18} weight="duotone" /> Response menu ·{" "}
            <span className="chamber-mode">{MODE_COPY[chamber.mode]}</span>
          </h2>
          <p>The plant picks the response. Every option is lysis-free by design.</p>
        </div>
        <SourceBadge status={demo ? "DEMO" : "UNAVAILABLE"} />
      </div>

      <div className="response-grid" role="radiogroup" aria-label="Response options">
        {RESPONSES.filter((r) => !r.naive).map((r) => {
          const on = r.key === selected;
          return (
            <button
              key={r.key}
              type="button"
              role="radio"
              aria-checked={on}
              className={`response-card ${on ? "on" : ""}`}
              onClick={() => setSelected(r.key)}
            >
              <span className="response-card-top">
                <span className="response-idx">{r.n}</span>
                {r.key === recommended && <span className="response-rec">RECOMMENDED</span>}
                <span className="response-radio" aria-hidden="true" />
              </span>
              <strong>{r.name}</strong>
              <span className="response-card-tag">{r.tagline}</span>
              <p>{r.useWhen}</p>
              <span className="response-card-specs">
                Lysis <b>{r.lysis}</b>
              </span>
            </button>
          );
        })}
      </div>

      <div className="response-detail">
        <div className="response-detail-head">
          <strong>
            {chosen.n} · {chosen.name}
          </strong>
          <span className="response-detail-tag">{chosen.tagline}</span>
        </div>
        <p>{chosen.does}</p>
        <div className="response-detail-specs">
          <span>
            Lysis risk <b>{chosen.lysis}</b>
          </span>
          <span>
            TEP to membrane <b>{chosen.tepToMembrane}%</b>
          </span>
          <span>
            Cost <b>{chosen.cost}</b>
          </span>
        </div>
      </div>

      <div className="response-rule">
        <ShieldWarning size={14} weight="fill" />
        <span>
          Shared rule across all responses: <b>never add lysis</b>. Keeping cells intact
          is what keeps TEP out of the membrane.
        </span>
      </div>
    </section>
  );
}
