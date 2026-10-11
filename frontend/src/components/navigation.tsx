"use client";
import {
  Anchor,
  BookOpen,
  Broadcast,
  ClockCounterClockwise,
  Compass,
  GearSix,
  GlobeHemisphereEast,
  ShieldCheck,
  SquaresFour,
  ShieldWarning,
  X,
} from "@phosphor-icons/react";
export type View =
  | "command"
  | "buoy"
  | "chamber"
  | "satellite"
  | "incidents"
  | "evidence"
  | "system";
const navigation = [
  { id: "command", name: "Command center", icon: SquaresFour },
  { id: "buoy", name: "In-situ sensing", icon: Broadcast },
  { id: "chamber", name: "Response train", icon: ShieldWarning },
  {
    id: "satellite",
    name: "Satellite intelligence",
    icon: GlobeHemisphereEast,
  },
  { id: "incidents", name: "Incidents", icon: ClockCounterClockwise },
  { id: "evidence", name: "Evidence ledger", icon: BookOpen },
  { id: "system", name: "System & demo", icon: GearSix },
] as const;
export function Navigation({
  view,
  setView,
  mobileOpen,
  close,
  demo,
}: {
  view: View;
  setView: (v: View) => void;
  mobileOpen: boolean;
  close: () => void;
  demo: boolean;
}) {
  return (
    <>
      <button
        className={`nav-scrim ${mobileOpen ? "show" : ""}`}
        onClick={close}
        aria-label="Close navigation"
      />
      <aside className={`sidebar ${mobileOpen ? "open" : ""}`}>
        <a href="#main" className="brand" onClick={() => setView("command")}>
          <span className="brand-mark">
            <ShieldCheck size={27} weight="duotone" />
          </span>
          <span>
            Bloom<span className="brand-light">Shield</span>
            <small>BLOOM DEFENSE SYSTEM · v3</small>
          </span>
        </a>
        <button
          className="mobile-close icon-button"
          aria-label="Close navigation"
          onClick={close}
        >
          <X size={20} />
        </button>
        <div className="workspace-label">OPERATIONS WORKSPACE</div>
        <nav aria-label="Main navigation">
          {navigation.map((item) => (
            <button
              key={item.id}
              className={`nav-item ${view === item.id ? "active" : ""}`}
              aria-current={view === item.id ? "page" : undefined}
              onClick={() => {
                setView(item.id);
                close();
              }}
            >
              <item.icon
                size={19}
                weight={view === item.id ? "fill" : "regular"}
              />
              <span>{item.name}</span>
              {item.id === "buoy" && <small>01</small>}
              {item.id === "chamber" && <small>TC</small>}
            </button>
          ))}
        </nav>
        <div className="sidebar-site">
          <div className="site-symbol">
            <Compass size={25} />
          </div>
          <span>MONITORING SECTOR</span>
          <strong>Gulf of Oman</strong>
          <p>Fujairah coastal intake</p>
          <div>
            <Anchor size={13} /> Demo deployment · sensing + response train
          </div>
        </div>
        <div className="sidebar-footer">
          <span className={`status-dot ${demo ? "green" : "amber"}`} />
          <div>
            <strong>
              {demo ? "Demo environment" : "Integration unavailable"}
            </strong>
            <small>
              {demo
                ? "All observations simulated"
                : "No live sources connected"}
            </small>
          </div>
          <span className="version">v3</span>
        </div>
      </aside>
    </>
  );
}
