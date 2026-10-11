"use client";
import { Broadcast, ShieldWarning } from "@phosphor-icons/react";
import { DEMO } from "@/data/scenario";
import type { ChamberSnapshot } from "@/types/chamber";
import type { OperationsSnapshot } from "@/types/operations";
import { SourceBadge } from "./ui";

/**
 * The two-tier split, stated as one strip.
 *
 * Tier 1 WATCHES the water column. Tier 2 RESPONDS at the intake — the plant
 * picks the response; nothing is applied without authorization.
 */
export function TierStrip({
  snapshot,
  demo,
}: {
  snapshot: OperationsSnapshot;
  demo: boolean;
}) {
  const risk = snapshot.risk.data?.score ?? 0;
  const watch = risk >= 55;
  const intercept = risk >= 85;
  const chamber: ChamberSnapshot = snapshot.chamber;

  return (
    <section className="tier-strip" aria-label="BloomShield layer status">
      <div className={`tier-card tier-one ${watch ? "engaged" : ""}`}>
        <div className="tier-head">
          <span className="tier-num">LAYER A</span>
          <Broadcast size={17} weight="duotone" />
          <strong>Exposure &amp; FCI</strong>
        </div>
        <div className="tier-body">
          <span className="tier-role">PRICE · software</span>
          <strong className={`tier-state ${watch ? "on" : ""}`}>
            {demo ? (watch ? "Bloom signal active" : "Nominal") : "Unavailable"}
          </strong>
          <small>Satellite + plant records → exposure index and cost in riyals</small>
        </div>
      </div>

      <div className="tier-bridge" aria-hidden="true">
        <span className={`bridge-line ${intercept ? "hot" : ""}`} />
        <span className="bridge-gate">{intercept ? "RESPOND" : "WATCH"}</span>
        <small>
          {intercept
            ? "risk ≥ 85 — operator authorization required"
            : `opens at risk ≥ 85`}
        </small>
      </div>

      <div
        className={`tier-card tier-two ${chamber.mode === "EVENT" ? "engaged" : ""} ${chamber.mode === "FAULT" ? "faulted" : ""}`}
      >
        <div className="tier-head">
          <span className="tier-num">LAYER B</span>
          <ShieldWarning size={17} weight="duotone" />
          <strong>Response train</strong>
        </div>
        <div className="tier-body">
          <span className="tier-role">SEQUENCE · plant kit</span>
          <strong className={`tier-state ${chamber.mode === "EVENT" ? "on" : ""}`}>
            {chamber.mode === "EVENT"
              ? "Sequence active"
              : chamber.mode === "FAULT"
                ? "Reverted to baseline"
                : chamber.mode === "ISOLATING"
                  ? "Reverting"
                  : "Standby"}
          </strong>
          <small>Depth bias · gentle coag + DAF · UF in-line · throttle — oxidant flat</small>
        </div>
      </div>

      <div className="tier-meta">
        <SourceBadge status={demo ? "DEMO" : "UNAVAILABLE"} />
        <span className="tier-threshold">
          Watch ≥ 55 · Respond ≥ 85 (threshold {DEMO.threshold}% demo config)
        </span>
      </div>
    </section>
  );
}
