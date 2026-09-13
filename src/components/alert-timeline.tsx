"use client";
import {
  CheckCircle,
  ClockCounterClockwise,
  DownloadSimple,
} from "@phosphor-icons/react";
import type { ReplayState } from "@/types/operations";
import { formatTime, PanelHeading, SourceBadge } from "./ui";
export function AlertTimeline({
  state,
  full = false,
}: {
  state: ReplayState;
  full?: boolean;
}) {
  const events = [...state.events].reverse(),
    shown = full ? events : events.slice(0, 4);
  function exportEvents() {
    const blob = new Blob(
      [
        JSON.stringify(
          {
            provenance:
              "SIMULATED DEMONSTRATION — not measured historical records",
            scenario: "2008–09 Gulf bloom inspiration",
            events: state.events,
          },
          null,
          2,
        ),
      ],
      { type: "application/json" },
    );
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "bloomshield-demo-incident.json";
    a.click();
    URL.revokeObjectURL(url);
  }
  return (
    <section className={`event-panel panel ${full ? "full-timeline" : ""}`}>
      <PanelHeading
        title={full ? "Incident event history" : "Operational event stream"}
        subtitle={
          full
            ? "Current session · reset clears this demonstration log"
            : undefined
        }
      >
        {full ? (
          <button
            className="secondary small-button"
            onClick={exportEvents}
            disabled={!events.length}
          >
            <DownloadSimple size={15} /> Export demo log
          </button>
        ) : (
          <span className="event-count">{events.length} events</span>
        )}
      </PanelHeading>
      {!events.length ? (
        <div className="empty-events">
          <ClockCounterClockwise size={29} />
          <h3>No live events available</h3>
          <p>Connect live sources or switch to Demo to run a scenario.</p>
        </div>
      ) : (
        <div className="event-list" role="log" aria-label="Operational events">
          {shown.map((event) => (
            <div
              className={`event-row severity-${event.severity.toLowerCase()}`}
              key={event.id}
            >
              <time dateTime={event.at}>
                {formatTime(event.at).replace(" UTC", "")}
              </time>
              <span className="event-line-dot" />
              <span className="event-severity">{event.severity}</span>
              <p>{event.message}</p>
              {event.severity === "INFO" && <CheckCircle size={14} />}
            </div>
          ))}
        </div>
      )}
      <div className="event-footer">
        <span>Session clock · UTC</span>
        <SourceBadge status={state.mode === "demo" ? "DEMO" : "UNAVAILABLE"} />
      </div>
    </section>
  );
}
