"use client";
import {
  ArrowRight,
  Broadcast,
  GlobeHemisphereEast,
  Info,
  Planet,
  ShieldCheck,
} from "@phosphor-icons/react";
import { DEMO, FRAMES, RISK_COLORS } from "@/data/scenario";
import type { OperationsSnapshot, ReplayState } from "@/types/operations";
import {
  DataRow,
  formatTime,
  PanelHeading,
  SourceBadge,
  Sparkline,
  Tag,
} from "./ui";
export function FusionPanel({
  snapshot,
  state,
}: {
  snapshot: OperationsSnapshot;
  state: ReplayState;
}) {
  const risk = snapshot.risk.data,
    buoy = snapshot.buoy.data,
    satellite = snapshot.satellite.data;
  const color = risk ? RISK_COLORS[risk.level] : "#8b9ba8";
  const factors = [
    [
      "Satellite chlorophyll",
      satellite
        ? satellite.chlorophyll > 8
          ? "HIGH"
          : "BASELINE"
        : "UNAVAILABLE",
      satellite ? Math.min(100, (satellite.chlorophyll / 25) * 100) : 0,
    ],
    [
      "Local turbidity",
      buoy ? (buoy.turbidity > 8 ? "ELEVATED" : "STABLE") : "UNAVAILABLE",
      buoy ? (buoy.turbidity / 20) * 100 : 0,
    ],
    [
      "Oxygen deviation",
      buoy
        ? buoy.oxygen < 5.5
          ? "HIGH"
          : buoy.oxygen < 6.3
            ? "MODERATE"
            : "LOW"
        : "UNAVAILABLE",
      buoy ? (Math.abs(6.8 - buoy.oxygen) / 2.5) * 100 : 0,
    ],
    [
      "Temperature / pH",
      buoy
        ? buoy.temperature > 31 || buoy.ph > 8.3
          ? "ELEVATED"
          : "BASELINE"
        : "UNAVAILABLE",
      buoy ? Math.min(90, Math.max(12, (buoy.temperature - 29) * 28)) : 0,
    ],
  ] as const;
  return (
    <section className="fusion-panel panel">
      <PanelHeading title="Bloom-risk fusion">
        <span className="engine-label">MODEL OUTPUT</span>
      </PanelHeading>
      <div className="risk-display">
        <div>
          <span>Intake risk score</span>
          <strong style={{ color }} data-testid="risk-score">
            {risk ? risk.score : "—"}
            <small>{risk ? "%" : ""}</small>
          </strong>
        </div>
        <div
          className="risk-dial"
          style={
            {
              "--risk-color": color,
              "--risk-angle": `${(risk?.score ?? 0) * 3.6}deg`,
            } as React.CSSProperties
          }
        >
          <ShieldCheck size={30} weight="duotone" />
        </div>
      </div>
      <div className="risk-scale">
        <span style={{ left: `${risk?.score ?? 0}%`, background: color }} />
      </div>
      <div className="risk-scale-labels">
        <span>Normal</span>
        <span>Watch</span>
        <span>Warning</span>
        <span>Critical</span>
      </div>
      <div className="confidence">
        <span>
          Surrogate agreement{" "}
          <Info
            size={13}
            aria-label="Agreement between surrogate signals; self-reported, not a calibrated accuracy figure"
          />
        </span>
        <strong>{risk ? `${risk.confidence}%` : "—"}</strong>
      </div>
      <div className="fusion-factors">
        {factors.map(([label, value, weight]) => (
          <div key={label}>
            <div>
              <span>{label}</span>
              <strong
                className={
                  value === "HIGH" || value === "ELEVATED" ? "factor-high" : ""
                }
              >
                {value}
              </strong>
            </div>
            <div className="factor-track">
              <span
                style={{
                  width: `${weight}%`,
                  background:
                    value === "HIGH" || value === "ELEVATED"
                      ? "#d7a66b"
                      : "#4c888b",
                }}
              />
            </div>
          </div>
        ))}
      </div>
      <div className="fusion-trajectory">
        <ArrowRight size={15} />
        <span>
          {state.mode === "live"
            ? "Trajectory unavailable"
            : snapshot.bloom?.approaching
              ? "Predicted drift toward Intake A"
              : state.stage >= 8
                ? state.treatment === "completed"
                  ? "Simulated bloom footprint cleared"
                  : "Simulated bloom footprint dissipating"
                : "No predicted intake intersection"}
        </span>
      </div>
      <p className="microcopy">
        {state.mode === "demo"
          ? "Simulated fusion output · model not validated"
          : "Live prediction model not connected"}
      </p>
    </section>
  );
}
export function SatelliteView({
  snapshot,
  state,
}: {
  snapshot: OperationsSnapshot;
  state: ReplayState;
}) {
  const data = snapshot.satellite.data;
  return (
    <>
      <section className="satellite-overview panel">
        <div className="satellite-heading">
          <div className="satellite-symbol">
            <Planet size={47} weight="duotone" />
          </div>
          <div>
            <span className="eyebrow">REGIONAL OCEAN-COLOR CONTEXT</span>
            <h2>Sentinel-3 / Copernicus Marine</h2>
            <p>OLCI chlorophyll-a observation</p>
          </div>
          <SourceBadge status={snapshot.satellite.status} />
        </div>
        <div className="satellite-grid">
          <div className="satellite-value">
            <span>Regional chlorophyll-a</span>
            <strong>
              {data?.chlorophyll.toFixed(1) ?? "—"}
              <small>µg/L</small>
            </strong>
            <Tag tone={data && data.chlorophyll > 8 ? "warning" : "normal"}>
              {data?.anomaly ?? "Unavailable"}
            </Tag>
            <Sparkline
              values={
                state.mode === "demo"
                  ? FRAMES.slice(0, state.stage + 1).map((f) => f.chlorophyll)
                  : []
              }
              large
              color="#d6bc70"
              label="Simulated satellite chlorophyll"
            />
          </div>
          <div className="satellite-facts">
            <DataRow label="Latest observation">
              {formatTime(snapshot.satellite.observedAt)}
            </DataRow>
            <DataRow label="Coverage">
              {data ? `${data.coverage}% of demo sector` : "Unavailable"}
            </DataRow>
            <DataRow label="Cloud fraction">
              {data ? `${data.cloud}% · simulated` : "Unavailable"}
            </DataRow>
            <DataRow label="Biological indicator">Chlorophyll-a</DataRow>
            <DataRow label="Observation cadence">Discrete overpasses</DataRow>
            <DataRow label="Data mode">
              <SourceBadge status={snapshot.satellite.status} />
            </DataRow>
          </div>
        </div>
      </section>
      <section className="source-relationship panel">
        <PanelHeading
          title="Two perspectives. One intake assessment."
          subtitle="Regional observations provide context; local sensors maintain continuity."
        />
        <div className="relationship-flow">
          <div>
            <GlobeHemisphereEast size={30} />
            <h3>Satellite context</h3>
            <p>
              Regional chlorophyll patterns. Cloud cover and revisit timing can
              leave gaps.
            </p>
          </div>
          <ArrowRight size={24} />
          <div>
            <ShieldCheck size={30} />
            <h3>Bloom-risk fusion</h3>
            <p>
              Combines regional context and local anomalies. Scripted output in
              this MVP.
            </p>
          </div>
          <ArrowRight size={24} />
          <div>
            <Broadcast size={30} />
            <h3>Local ground truth</h3>
            <p>
              Continuous DO, pH, temperature, and turbidity at the integrated
              buoy.
            </p>
          </div>
        </div>
      </section>
      <div className="engineering-note">
        <Info size={21} />
        <p>
          {snapshot.satellite.note} The historical scenario is inspired by
          2008–09; it does not claim Sentinel-3 observed that event. Persistent
          chlorophyll after treatment represents the same regional observation,
          not failed local mitigation.
        </p>
      </div>
    </>
  );
}
export function SystemView() {
  return (
    <>
      <section className="panel system-intro">
        <span className="eyebrow">MIYAHTHON 3 · MVP</span>
        <h2>
          A credible demonstration.
          <br />A clear path to the water.
        </h2>
        <p>
          BloomShield combines regional satellite context, the plant&rsquo;s own records,
          and an operator-authorized response menu. The product is the decision layer —
          not a device.
        </p>
        <div className="readiness-score">
          <span>System readiness</span>
          <strong>Software demo</strong>
          <span>Unvalidated until one plant&rsquo;s records are in (M1 gate)</span>
        </div>
      </section>
      <div className="readiness-grid">
        {[
          {
            title: "Demonstrable now",
            tone: "normal",
            items: [
              "Interactive geographic map",
              "Centralized simulated telemetry",
              "Historical scenario replay",
              "Fouling-Cost Impact (FCI) panel",
              "Operator authorization and emergency stop",
            ],
          },
          {
            title: "Integration in progress",
            tone: "watch",
            items: [
              "Live Sentinel-3 / CMEMS ingestion",
              "Plant record ingestion (production, dosing, CIP)",
              "Exposure index calibration against real bloom dates",
              "Retrospective report generator",
              "Persistent, auditable event log",
            ],
          },
          {
            title: "Pending one plant's data",
            tone: "warning",
            items: [
              "FCI coefficients and error bands",
              "Bloom exposure visible in cost records (K2)",
              "Model skill vs the naive baseline (K3)",
              "Response-sequencing benefit at plant scale",
              "Pilot agreement and data-governance clearance",
            ],
          },
        ].map((item) => (
          <section key={item.title} className="panel readiness-card">
            <Tag tone={item.tone}>{item.title}</Tag>
            <ul>
              {item.items.map((text) => (
                <li key={text}>{text}</li>
              ))}
            </ul>
          </section>
        ))}
      </div>
      <section className="panel demo-about">
        <PanelHeading
          title="Historical scenario replay"
          subtitle="2008–09 Gulf of Oman / Arabian Gulf bloom inspiration"
        />
        <p>
          Sensor values, bloom geometry, confidence, exposure, and response are
          scripted for demonstration. The replay uses contemporary
          satellite-style data; these are not measured historical records.
        </p>
        <DataRow label="Recommendation threshold">
          {DEMO.threshold}% · demonstration policy
        </DataRow>
        <DataRow label="Treatment configuration">
          4s pulse / 8s rest · 36s total
        </DataRow>
        <DataRow label="Control model">Explicit operator authorization</DataRow>
        <DataRow label="Autonomous operation">
          Phase 2 · after model and field validation
        </DataRow>
        <DataRow label="Map data">
          Esri imagery · OpenStreetMap · offline chart
        </DataRow>
        <p className="microcopy">
          LIVE requires genuine source observations. STALE indicates a real
          observation older than its freshness budget. UNAVAILABLE indicates no
          usable source. Demo data is never substituted under a LIVE label.
        </p>
      </section>
    </>
  );
}
