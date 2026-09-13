"use client";
import {
  Anchor,
  Broadcast,
  ClockCounterClockwise,
  Compass,
  GearSix,
  GlobeHemisphereEast,
  ShieldCheck,
  SquaresFour,
  X,
} from "@phosphor-icons/react";
export type View = "command" | "buoy" | "satellite" | "incidents" | "system";
const navigation = [
  { id: "command", name: "Command center", icon: SquaresFour },
  { id: "buoy", name: "BloomShield unit", icon: Broadcast },
  {
    id: "satellite",
    name: "Satellite intelligence",
    icon: GlobeHemisphereEast,
  },
  { id: "incidents", name: "Incidents", icon: ClockCounterClockwise },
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
            <small>MARINE INTELLIGENCE</small>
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
            <Anchor size={13} /> Single-unit deployment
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
          <span className="version">MVP</span>
        </div>
      </aside>
    </>
  );
}
