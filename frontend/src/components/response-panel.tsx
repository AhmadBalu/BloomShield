"use client";
import { useEffect, useState } from "react";
import { ArrowRight, Check, Pause, ShieldWarning } from "@phosphor-icons/react";
import { RESPONSES, type ResponseKey } from "@/data/bloomshield";
import type { ChamberSnapshot } from "@/types/chamber";
import { SourceBadge } from "./ui";

const MODE_COPY: Record<ChamberSnapshot["mode"], string> = {
  STANDBY: "Standby",
  EVENT: "Response active",
  ISOLATING: "Isolating",
  FAULT: "Reverted to baseline",
};

/** One plain-language line per option — why you would reach for it. */
const WHY: Record<ResponseKey, string> = {
  conventional:
    "Killing the algae bursts the cells and releases the sticky residue that fouls the membrane.",
  intercept: "There is a clean withdrawal point — a subsurface intake or a clean depth — so nothing is dosed and nothing is lysed.",
  capture: "The bloom is being drawn in — take the cells out gently before the membrane.",
  media: "The routine workhorse — coagulate and filter the cells out with the plant's existing media filters.",
  polish: "A fine residue is left over — put a membrane guard in front of the RO.",
  pause: "No safe draw point and nothing left to separate with — stop taking water.",
};

const ORDER: ResponseKey[] = ["intercept", "capture", "media", "polish", "pause"];
const COST_LABEL = ["Low", "Medium", "High"];

function costRank(cost: string): number {
  if (cost.startsWith("High")) return 3;
  if (cost.startsWith("Medium")) return 2;
  return 1;
}
/** Foulant reaching the membrane — lower is better. */
function foulantTone(v: number): string {
  if (v <= 20) return "var(--green)";
  if (v <= 40) return "var(--cyan)";
  if (v <= 70) return "var(--amber)";
  return "var(--red)";
}
/** Production kept — higher is better. */
function prodTone(v: number): string {
  if (v >= 90) return "var(--green)";
  if (v >= 70) return "var(--cyan)";
  if (v >= 45) return "var(--amber)";
  return "var(--red)";
}
function costTone(rank: number): string {
  return rank <= 1 ? "var(--green)" : rank === 2 ? "var(--amber)" : "var(--red)";
}

function Metric({
  label,
  sub,
  value,
  pct,
  tone,
  markerPct,
}: {
  label: string;
  sub: string;
  value: string;
  pct: number;
  tone: string;
  markerPct?: number;
}) {
  const clamp = (n: number) => Math.max(0, Math.min(100, n));
  return (
    <div className="rp-metric">
      <div className="rp-metric-top">
        <span className="rp-metric-label">{label}</span>
        <span className="rp-metric-value" style={{ color: tone }}>
          {value}
        </span>
      </div>
      <div className="rp-track">
        <span className="rp-fill" style={{ width: `${clamp(pct)}%`, background: tone }} />
        {markerPct != null && (
          <span
            className="rp-notch"
            style={{ left: `${clamp(markerPct)}%` }}
            title="Recommended option for this risk level"
          />
        )}
      </div>
      <span className="rp-metric-sub">{sub}</span>
    </div>
  );
}

/**
 * Tier 2 in the demo cockpit — the response menu.
 *
 * The plant keeps the choice: avoid, capture, polish or pause. Every option is
 * lysis-free by construction. The panel is built to be read at a glance: cards
 * carry a name and one number, the detail pane carries the trade-off, and the
 * single rule is stated once at the bottom.
 */
export function ResponsePanel({
  chamber,
  riskScore = 0,
  demo = true,
  authorized = false,
}: {
  chamber: ChamberSnapshot;
  riskScore?: number;
  demo?: boolean;
  /** True once the operator has authorized treatment — starts the walkthrough. */
  authorized?: boolean;
}) {
  const recommended: ResponseKey =
    riskScore >= 85 ? "polish" : riskScore >= 55 ? "capture" : "intercept";
  const [selected, setSelected] = useState<ResponseKey>(recommended);
  const [walkthrough, setWalkthrough] = useState(false);

  // On authorization, take the operator through every response in turn.
  useEffect(() => {
    if (!authorized) {
      setWalkthrough(false);
      return;
    }
    setWalkthrough(true);
  }, [authorized]);

  useEffect(() => {
    if (!walkthrough) return;
    const id = setInterval(() => {
      setSelected((s) => ORDER[(ORDER.indexOf(s) + 1) % ORDER.length]);
    }, 4000);
    return () => clearInterval(id);
  }, [walkthrough]);
  const chosen = RESPONSES.find((r) => r.key === selected) ?? RESPONSES[1];
  const rec = RESPONSES.find((r) => r.key === recommended) ?? RESPONSES[1];
  const options = ORDER.map((k) => RESPONSES.find((r) => r.key === k)).filter(
    (r): r is (typeof RESPONSES)[number] => Boolean(r),
  );
  const isMatch = selected === recommended;

  return (
    <section
      className={`response-panel mode-${chamber.mode.toLowerCase()}`}
      aria-label="Tier 2 response"
    >
      <div className="panel-heading response-heading">
        <div>
          <span className="eyebrow tier-eyebrow">TIER 2 · RESPONSE</span>
          <h2>
            <ShieldWarning size={18} weight="duotone" /> Response menu ·{" "}
            <span className="chamber-mode">{MODE_COPY[chamber.mode]}</span>
          </h2>
          <p>You pick the response. Nothing enters the feed without authorization.</p>
        </div>
        <SourceBadge status={demo ? "DEMO" : "UNAVAILABLE"} />
      </div>

      {walkthrough && (
        <div className="rp-walk" role="status" aria-live="polite">
          <span className="rp-walk-live">
            <i className="rp-pulse" /> Authorized — stepping through each response
          </span>
          <span className="rp-walk-steps" aria-hidden="true">
            {options.map((r) => (
              <i key={r.key} className={`rp-step ${r.key === selected ? "on" : ""}`} />
            ))}
          </span>
          <span className="rp-walk-count">
            {ORDER.indexOf(selected) + 1} / {ORDER.length}
          </span>
          <button className="rp-walk-take" type="button" onClick={() => setWalkthrough(false)}>
            <Pause size={11} weight="fill" /> Take control
          </button>
        </div>
      )}

      <div className="rp-cards" role="radiogroup" aria-label="Response options">
        {options.map((r) => {
          const on = r.key === selected;
          const rank = costRank(r.cost);
          return (
            <button
              key={r.key}
              type="button"
              role="radio"
              aria-checked={on}
              className={`rp-card ${on ? "on" : ""}`}
              onClick={() => {
                setWalkthrough(false);
                setSelected(r.key);
              }}
            >
              <span className="rp-card-top">
                <span className="rp-num">{r.n}</span>
                {r.key === recommended && <span className="rp-badge">Recommended</span>}
              </span>
              <strong>{r.name}</strong>
              <span className="rp-card-tag">{r.tagline}</span>
              <span className="rp-card-stat">
                <i className="rp-dot" style={{ background: foulantTone(r.tepToMembrane) }} />
                <b>~{r.tepToMembrane}%</b> to membrane
                <em className="rp-modelled">modelled</em>
              </span>
              <span className="rp-card-cost" style={{ color: costTone(rank) }}>
                {COST_LABEL[rank - 1]} cost
              </span>
            </button>
          );
        })}
      </div>

      {authorized && !walkthrough && (
        <button className="rp-replay" type="button" onClick={() => setWalkthrough(true)}>
          <ArrowRight size={12} weight="bold" /> Step through every response again
        </button>
      )}

      <article className="rp-detail">
        <div className="rp-detail-head">
          <span className="rp-num">{chosen.n}</span>
          <h3>{chosen.name}</h3>
          <span className="rp-detail-tag">{chosen.tagline}</span>
          <span className={`rp-match ${isMatch ? "ok" : "warn"}`}>
            {isMatch ? (
              <>
                <Check size={12} weight="bold" /> Recommended now
              </>
            ) : (
              <>Not the recommendation</>
            )}
          </span>
        </div>

        <p className="rp-why">
          <b>Why this one:</b> {WHY[chosen.key]}
        </p>

        <p className="rp-does">{chosen.does}</p>

        <p className="rp-basis">
          <b>Basis:</b> <span>{chosen.basis}</span>
        </p>

        <div className="rp-metrics">
          <div className="rp-metrics-head">
            <span>How it compares</span>
            <span className="rp-legend">
              <i className="rp-legend-fill" /> this option
              <i className="rp-legend-notch" /> recommended
            </span>
          </div>
          <Metric
            label="Foulant reaching membrane"
            sub="MODELLED target · sticky algal residue (“TEP”) · lower is better"
            value={`${chosen.tepToMembrane}%`}
            pct={chosen.tepToMembrane}
            tone={foulantTone(chosen.tepToMembrane)}
            markerPct={isMatch ? undefined : rec.tepToMembrane}
          />
          <Metric
            label="Production kept"
            sub="MODELLED target · share of normal output · higher is better"
            value={`${chosen.uptime}%`}
            pct={chosen.uptime}
            tone={prodTone(chosen.uptime)}
            markerPct={isMatch ? undefined : rec.uptime}
          />
          <Metric
            label="Relative cost"
            sub={`MODELLED tier · ${chosen.cost}`}
            value={COST_LABEL[costRank(chosen.cost) - 1]}
            pct={(costRank(chosen.cost) / 3) * 100}
            tone={costTone(costRank(chosen.cost))}
            markerPct={isMatch ? undefined : (costRank(rec.cost) / 3) * 100}
          />
        </div>

        <p className="rp-use">
          <b>Use when:</b> {chosen.useWhen}
        </p>
      </article>

      <p className="rp-gloss">
        <b>In plain terms:</b> TEP are the transparent exopolymer particles — the sticky
        residue algal cells shed; AOM is algal organic matter, the broader dissolved
        material a bloom releases. Both are what foul the RO membrane.
      </p>

      <p className="rp-rule">
        <ShieldWarning size={13} weight="fill" />
        <span>
          Every option here is <b>lysis-free</b> — the cells stay intact, so no new TEP is
          released. Figures are modelled targets, not measurements: bloom water already
          carries some dissolved TEP, so this is about not adding more.
        </span>
      </p>
    </section>
  );
}
