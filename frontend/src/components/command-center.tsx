"use client";
import dynamic from "next/dynamic";
import { useState } from "react";
import {
  ArrowRight,
  BatteryHigh,
  Broadcast,
  CaretRight,
  Clock,
  GlobeHemisphereEast,
  List,
  MapPin,
  ShieldCheck,
  WarningCircle,
} from "@phosphor-icons/react";
import { DEMO, FRAMES, RISK_COLORS } from "@/data/scenario";
import { useOperations } from "@/hooks/use-operations";
import { timeAt } from "@/lib/replay";
import { AlertTimeline } from "./alert-timeline";
import { ResponsePanel } from "./response-panel";
import { DemoControls } from "./demo-controls";
import { DecisionPanel } from "./decision-panel";
import { EvidencePanel } from "./evidence-panel";
import { ForecastPanel } from "./forecast-panel";
import { FusionPanel, SatelliteView, SystemView } from "./intelligence-panels";
import { IncidentSummary, MitigationPanel } from "./mitigation-panel";
import { PhotoDetectionPanel } from "./photo-detection-panel";
import { FisherIntakePanel } from "./fisher-intake-panel";
import { Navigation, type View } from "./navigation";
import { BuoyView, TelemetryPanel } from "./telemetry-panel";
import { TierStrip } from "./tier-strip";
import { formatTime, SourceBadge } from "./ui";

const OceanMap = dynamic(() => import("./ocean-map"), {
  ssr: false,
  loading: () => (
    <div className="map-placeholder">
      <GlobeHemisphereEast size={40} />
      <span>Preparing marine chart…</span>
    </div>
  ),
});
const viewDetails: Record<View, { title: string; description: string }> = {
  command: {
    title: "Command center",
    description:
      "The response train: satellite and plant observations in, a sequenced plan out. No BloomShield device — we sequence the plant's own kit.",
  },
  buoy: {
    title: "In-situ sensing",
    description: "Optional local ground truth: DO, pH, temperature, turbidity. Inputs, not product.",
  },
  chamber: {
    title: "Response train",
    description:
      "The response menu — avoidance, separation, polish or throttle — with the oxidant setpoint held flat.",
  },
  satellite: {
    title: "Satellite intelligence",
    description: "Regional context beyond the intake.",
  },
  incidents: {
    title: "Incidents",
    description: "Every observation, decision, and response.",
  },
  evidence: {
    title: "Evidence ledger",
    description: "What is proven, what is not, and what we may not claim.",
  },
  system: {
    title: "System & demo",
    description: "Demonstration readiness and integration status.",
  },
};
export function CommandCenter() {
  const { state, snapshot, dispatch } = useOperations();
  const [view, setView] = useState<View>("command"),
    [mobileOpen, setMobileOpen] = useState(false);
  const demo = state.mode === "demo",
    risk = snapshot.risk.data;
  const statusColor = risk ? RISK_COLORS[risk.level] : "#92a4b2";
  const statusTitle = !risk
    ? "Intake status unavailable"
    : risk.level === "NORMAL"
      ? "Intake conditions normal"
      : risk.level === "WATCH"
        ? "Intake under observation"
        : risk.level === "WARNING"
          ? "Elevated intake exposure"
          : "Critical bloom risk at intake";
  return (
    <div className="app-shell">
      <a className="skip-link" href="#main">
        Skip to main content
      </a>
      <Navigation
        view={view}
        setView={setView}
        mobileOpen={mobileOpen}
        close={() => setMobileOpen(false)}
        demo={demo}
      />
      <div className="workspace">
        <header className="topbar">
          <div className="breadcrumb">
            <button
              className="mobile-menu icon-button"
              aria-label="Open navigation"
              onClick={() => setMobileOpen(true)}
            >
              <List size={22} />
            </button>
            <span>Operations</span>
            <CaretRight size={12} />
            <strong>Fujairah intake</strong>
          </div>
          <div className="topbar-right">
            <div className="source-mode" aria-label="Data mode">
              <button
                aria-pressed={!demo}
                onClick={() => dispatch({ type: "MODE", mode: "live" })}
              >
                LIVE
              </button>
              <button
                aria-pressed={demo}
                onClick={() => dispatch({ type: "MODE", mode: "demo" })}
              >
                <span className="status-dot" /> DEMO
              </button>
            </div>
            <div
              className="operator-avatar"
              title="Demonstration operator · no authenticated identity"
            >
              OP
            </div>
          </div>
        </header>
        <main id="main" className="main-content">
          <div className="page-heading">
            <div>
              <h1>{viewDetails[view].title}</h1>
              <p>{viewDetails[view].description}</p>
            </div>
            <div className="session-clock">
              <span>
                <Clock size={14} />
                {demo ? formatTime(timeAt(state.clock)) : "LIVE NOT CONNECTED"}
              </span>
              <small>
                {demo
                  ? "13 SEP 2026 · SIMULATED SESSION"
                  : "NO OBSERVATIONS AVAILABLE"}
              </small>
            </div>
          </div>
          {!demo && (
            <div className="unavailable-banner">
              <WarningCircle size={22} />
              <div>
                <strong>Live data is unavailable</strong>
                <p>
                  No satellite feed, buoy telemetry, or physical actuation is
                  connected. All live values remain empty.
                </p>
              </div>
              <button onClick={() => dispatch({ type: "MODE", mode: "demo" })}>
                Use Demo <ArrowRight size={16} />
              </button>
            </div>
          )}
          {view === "command" && (
            <>
              <TierStrip snapshot={snapshot} demo={demo} />
              <section
                className="intake-status-strip"
                style={{ "--status-color": statusColor } as React.CSSProperties}
                aria-label="Intake status"
              >
                <div className="primary-status">
                  <ShieldCheck size={27} weight="duotone" />
                  <div>
                    <span className="eyebrow">
                      INTAKE STATUS{" "}
                      <b data-testid="intake-status">
                        {risk?.level ?? "UNAVAILABLE"}
                      </b>
                    </span>
                    <h2>{statusTitle}</h2>
                    <p>
                      {demo
                        ? "Simulated assessment · continued monitoring"
                        : "A live assessment requires connected sources"}
                    </p>
                  </div>
                </div>
                <div className="status-item">
                  <span>
                    <GlobeHemisphereEast size={15} /> Satellite chlorophyll-a
                  </span>
                  <strong>
                    {snapshot.satellite.data?.chlorophyll.toFixed(1) ?? "—"}
                    <small>µg/L</small>
                  </strong>
                  <span className="status-item-note">
                    {demo
                      ? `Observation ${formatTime(snapshot.satellite.observedAt)}`
                      : "Source unavailable"}
                  </span>
                </div>
                <div className="status-item">
                  <span>
                    <Broadcast size={15} /> BS-01 telemetry
                  </span>
                  <strong className="connection-value">
                    <i className={`status-dot ${demo ? "green" : ""}`} />
                    {demo ? "Connected" : "Unavailable"}
                  </strong>
                  <span className="status-item-note">
                    {demo
                      ? `Latest ${formatTime(snapshot.buoy.observedAt)}`
                      : "No hardware connection"}
                  </span>
                </div>
                <div className="status-item battery-status">
                  <span>
                    <BatteryHigh size={16} /> Battery reserve
                  </span>
                  <strong>
                    {snapshot.buoy.data?.battery ?? "—"}
                    <small>%</small>
                  </strong>
                  <span className="status-item-note">
                    {demo ? "Solar charging · simulated" : "Source unavailable"}
                  </span>
                </div>
              </section>
              {demo && state.stage >= 4 && state.stage <= 6 && (
                <div className="bloom-alert" role="status">
                  <WarningCircle size={23} weight="fill" />
                  <div>
                    <strong>HARMFUL ALGAL BLOOM DETECTED</strong>
                    <span>
                      Simulated risk signal ·{" "}
                      {state.stage >= 5
                        ? `Predicted approach to Intake A · ~${DEMO.leadTimeHours} h exposure window`
                        : "Regional anomaly corroborated by local sensor changes"}
                    </span>
                  </div>
                  <SourceBadge />
                </div>
              )}
              <ForecastPanel />
              <PhotoDetectionPanel />
              <FisherIntakePanel />
              <div className="operations-grid">
                <div className="map-column">
                  <div className="section-title">
                    <h2>
                      <MapPin size={17} /> Intake surveillance
                    </h2>
                    <span>
                      GULF OF OMAN <span className="tiny-separator">/</span> 1
                      BUOY
                    </span>
                  </div>
                  <OceanMap state={state} snapshot={snapshot} />
                  <TelemetryPanel snapshot={snapshot} />
                </div>
                <aside
                  className={`decision-column ${state.stage >= DEMO.recommendationStage ? "action-first" : ""}`}
                  aria-label="Risk assessment and response"
                >
                  <DecisionPanel />
                  <FusionPanel snapshot={snapshot} state={state} />
                  <MitigationPanel
                    state={state}
                    snapshot={snapshot}
                    dispatch={dispatch}
                  />
                  <div className="source-footer">
                    <GlobeHemisphereEast size={15} />
                    <span>Satellite context</span>
                    <span>+</span>
                    <Broadcast size={15} />
                    <span>Local sensing</span>
                  </div>
                </aside>
              </div>
              <IncidentSummary state={state} />
              <AlertTimeline state={state} />
            </>
          )}
          {view === "buoy" && (
            <>
              <BuoyView state={state} snapshot={snapshot} />
              <MitigationPanel
                state={state}
                snapshot={snapshot}
                dispatch={dispatch}
              />
            </>
          )}
          {view === "satellite" && (
            <>
              <SatelliteView snapshot={snapshot} state={state} />
              <OceanMap state={state} snapshot={snapshot} />
            </>
          )}
          {view === "incidents" && (
            <>
              <div className="incident-overview">
                <div>
                  <span>Session events</span>
                  <strong>{state.events.length}</strong>
                </div>
                <div>
                  <span>Peak recorded risk</span>
                  <strong>
                    {demo
                      ? Math.max(
                          ...FRAMES.slice(0, state.stage + 1).map(
                            (f) => f.risk,
                          ),
                        ) + "%"
                      : "—"}
                  </strong>
                </div>
                <div>
                  <span>Operator response</span>
                  <strong>
                    {state.authorizedAt ? "Authorized" : "Not authorized"}
                  </strong>
                </div>
                <SourceBadge status={demo ? "DEMO" : "UNAVAILABLE"} />
              </div>
              <IncidentSummary state={state} />
              <AlertTimeline state={state} full />
            </>
          )}
          {view === "chamber" && (
            <>
              <ResponsePanel
                chamber={snapshot.chamber}
                riskScore={snapshot.risk.data?.score ?? 0}
                demo={demo}
                authorized={Boolean(state.authorizedAt)}
              />
              <PhotoDetectionPanel />
              <FisherIntakePanel />
              <DecisionPanel />
              <MitigationPanel
                state={state}
                snapshot={snapshot}
                dispatch={dispatch}
              />
            </>
          )}
          {view === "evidence" && <EvidencePanel />}
          {view === "system" && <SystemView />}
          <footer className="page-footer">
            <span>
              <ShieldCheck size={14} /> BloomShield · Miyahthon 3
            </span>
            <span>
              {demo
                ? "Demonstration environment. No physical commands are sent."
                : "Live integration disconnected. Physical controls unavailable."}
            </span>
          </footer>
        </main>
        <DemoControls state={state} dispatch={dispatch} />
      </div>
    </div>
  );
}
