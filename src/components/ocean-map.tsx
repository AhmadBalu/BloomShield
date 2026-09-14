"use client";
import { useCallback, useRef, useState } from "react";
import {
  Anchor,
  ArrowRight,
  Broadcast,
  Crosshair,
  Minus,
  NavigationArrow,
  Plus,
  Stack,
  X,
  ArrowsOut,
  ArrowsIn,
  ArrowClockwise,
} from "@phosphor-icons/react";
import { FRAMES, SITE } from "@/data/scenario";
import { BASEMAPS, type BasemapId } from "@/data/basemaps";
import { useMarineMap } from "@/hooks/use-marine-map";
import { treatmentProgress } from "@/lib/treatment-response";
import type { OperationsSnapshot, ReplayState } from "@/types/operations";
import {
  MapOverlays,
  LAYER_NAMES,
  type MapSelection,
  type LayerVisibility,
} from "./map-overlays";
import { DataRow, SourceBadge } from "./ui";
export default function OceanMap({
  state,
  snapshot,
}: {
  state: ReplayState;
  snapshot: OperationsSnapshot;
}) {
  const host = useRef<HTMLDivElement>(null);
  const [basemap, setBasemap] = useState<BasemapId>("satellite"),
    [retry, setRetry] = useState(0),
    [expanded, setExpanded] = useState(false);
  const [selection, setSelection] = useState<MapSelection>(null),
    [showLayers, setShowLayers] = useState(false);
  const [layers, setLayers] = useState<LayerVisibility>({
    buoy: true,
    bloom: true,
    satellite: false,
    trajectory: true,
    protection: true,
  });
  const { map, ready, tileState, coastError, cursor } = useMarineMap(
    host,
    basemap,
    retry,
  );
  const select = useCallback((value: MapSelection) => setSelection(value), []);
  const visibleSelection =
    selection === "bloom" && !snapshot.bloom ? null : selection;
  const progress = treatmentProgress(state);
  return (
    <section
      className={`ocean-map-panel real-map-panel ${expanded ? "map-expanded" : ""}`}
      aria-label="Interactive intake map"
      onKeyDown={(e) => {
        if (e.key === "Escape") {
          setExpanded(false);
          setShowLayers(false);
          setSelection(null);
        }
      }}
    >
      <div className="map-toolbar">
        <div>
          <span className="status-dot cyan" />
          <strong>Fujairah coastal sector</strong>
          <span className="divider" />
          <span>Real basemap · simulated monitoring</span>
        </div>
        <button
          className="icon-button"
          aria-label={expanded ? "Collapse map" : "Expand map"}
          onClick={() => setExpanded(!expanded)}
        >
          {expanded ? <ArrowsIn size={18} /> : <ArrowsOut size={18} />}
        </button>
      </div>
      <div className="map-viewport">
        <div ref={host} className="leaflet-host" data-testid="ocean-map" />
        <MapOverlays
          map={map}
          host={host}
          ready={ready}
          state={state}
          snapshot={snapshot}
          layers={layers}
          select={select}
        />
        <div className="basemap-switch" aria-label="Basemap style">
          {(Object.keys(BASEMAPS) as BasemapId[]).map((id) => (
            <button
              key={id}
              aria-pressed={basemap === id}
              onClick={() => setBasemap(id)}
            >
              {BASEMAPS[id].name}
            </button>
          ))}
        </div>
        {!ready && <div className="map-loading">Preparing coastal map…</div>}
        {basemap !== "chart" && tileState !== "ready" && (
          <div className="map-network-status" role="status">
            {tileState === "loading" ? (
              "Loading map imagery…"
            ) : (
              <>
                {tileState === "partial"
                  ? "Some tiles unavailable"
                  : "Imagery unavailable · offline chart"}
                <button
                  onClick={() => setRetry((v) => v + 1)}
                  aria-label="Retry basemap"
                >
                  <ArrowClockwise size={13} /> Retry
                </button>
              </>
            )}
          </div>
        )}
        {basemap === "chart" && coastError && (
          <div className="map-network-status">
            Coastline unavailable. Choose Satellite or Street.
          </div>
        )}
        <div className="map-north">
          <NavigationArrow size={19} weight="fill" />
          <span>N</span>
        </div>
        <div className="map-controls">
          <button
            aria-label="Map layers"
            aria-expanded={showLayers}
            onClick={() => setShowLayers(!showLayers)}
          >
            <Stack size={19} />
          </button>
          <button aria-label="Zoom in" onClick={() => map.current?.zoomIn()}>
            <Plus size={19} />
          </button>
          <button aria-label="Zoom out" onClick={() => map.current?.zoomOut()}>
            <Minus size={19} />
          </button>
          <button
            aria-label="Recenter map"
            onClick={() =>
              map.current?.setView(
                SITE.center,
                (host.current?.clientWidth ?? 800) < 500 ? 11 : 12,
                {
                  animate: !window.matchMedia(
                    "(prefers-reduced-motion: reduce)",
                  ).matches,
                },
              )
            }
          >
            <Crosshair size={19} />
          </button>
        </div>
        {showLayers && (
          <div className="layer-menu">
            <strong>Monitoring overlays</strong>
            {Object.entries(LAYER_NAMES).map(([key, name]) => (
              <label key={key}>
                <input
                  type="checkbox"
                  checked={layers[key as keyof LayerVisibility]}
                  onChange={(e) =>
                    setLayers((old) => ({ ...old, [key]: e.target.checked }))
                  }
                />
                {name}
              </label>
            ))}
            <p>
              Chlorophyll shows the last simulated acquisition, independent of
              the treatment response.
            </p>
          </div>
        )}
        {visibleSelection ? (
          <div className="map-detail">
            <button
              className="detail-close icon-button"
              aria-label="Close map details"
              onClick={() => setSelection(null)}
            >
              <X size={16} />
            </button>
            <SourceBadge
              status={state.mode === "demo" ? "DEMO" : "UNAVAILABLE"}
            />
            <h3>
              {visibleSelection === "buoy"
                ? "BloomShield BS-01"
                : visibleSelection === "intake"
                  ? "Intake A protection zone"
                  : "Harmful algal bloom"}
            </h3>
            {visibleSelection === "buoy" ? (
              <>
                <DataRow label="Connectivity">
                  {snapshot.buoy.data ? "Connected (demo)" : "Unavailable"}
                </DataRow>
                <DataRow label="Battery">
                  {snapshot.buoy.data ? `${snapshot.buoy.data.battery}%` : "—"}
                </DataRow>
                <DataRow label="DO / turbidity">
                  {snapshot.buoy.data
                    ? `${snapshot.buoy.data.oxygen.toFixed(1)} mg/L · ${snapshot.buoy.data.turbidity.toFixed(1)} NTU`
                    : "—"}
                </DataRow>
                <DataRow label="pH / temperature">
                  {snapshot.buoy.data
                    ? `${snapshot.buoy.data.ph.toFixed(2)} · ${snapshot.buoy.data.temperature.toFixed(1)}°C`
                    : "—"}
                </DataRow>
                <DataRow label="Transducer">
                  {state.mode === "live"
                    ? "Unavailable"
                    : state.treatment.toUpperCase()}
                </DataRow>
              </>
            ) : visibleSelection === "bloom" && snapshot.bloom ? (
              <>
                <DataRow label="Intake risk / confidence">
                  {snapshot.risk.data?.score}% /{" "}
                  {snapshot.risk.data?.confidence}%
                </DataRow>
                <DataRow label="Regional chlorophyll">
                  {snapshot.satellite.data?.chlorophyll} µg/L
                </DataRow>
                <DataRow label="Area / distance to intake">
                  {snapshot.bloom.areaKm2.toFixed(1)} km² /{" "}
                  {snapshot.bloom.distanceKm.toFixed(1)} km
                </DataRow>
                <DataRow label="Predicted movement">
                  {snapshot.bloom.approaching
                    ? "SW · toward intake"
                    : state.authorizedAt
                      ? "Dissipating in place"
                      : "Monitoring"}
                </DataRow>
                <DataRow label="Exposure window">
                  {snapshot.bloom.exposureHours} h · demo estimate
                </DataRow>
                <p>
                  Simulated region; biological confirmation requires sampling.
                </p>
              </>
            ) : (
              <>
                <DataRow label="Protected radius">
                  1.6 km · illustrative
                </DataRow>
                <DataRow label="Location">25.145° N, 56.371° E</DataRow>
                <DataRow label="Monitoring unit">BS-01</DataRow>
                <p>{SITE.note} Acoustic range is pending validation.</p>
              </>
            )}
          </div>
        ) : (
          <div className="map-story">
            <span className="eyebrow">
              {state.mode === "demo"
                ? `SCENARIO ${String(state.stage + 1).padStart(2, "0")} / 11`
                : "LIVE SOURCES UNAVAILABLE"}
            </span>
            <h3>
              {state.mode === "demo"
                ? state.treatment === "completed"
                  ? "Bloom footprint cleared"
                  : FRAMES[state.stage].title
                : "Awaiting source connection"}
            </h3>
            <p>
              {state.mode === "demo"
                ? FRAMES[state.stage].narrative
                : "The illustrative deployment remains visible. No live environmental observations are available."}
            </p>
            {state.authorizedAt && (
              <div className="map-clearance">
                <span>
                  Simulated bloom cleared <b>{Math.round(progress * 100)}%</b>
                </span>
                <div>
                  <i style={{ transform: `scaleX(${progress})` }} />
                </div>
              </div>
            )}
            {snapshot.bloom && (
              <button onClick={() => setSelection("bloom")}>
                Inspect bloom region <ArrowRight size={14} />
              </button>
            )}
          </div>
        )}
        <div className="map-coordinates">
          {cursor.lat.toFixed(4)}° N / {cursor.lng.toFixed(4)}° E{" "}
          <span>WGS84</span>
        </div>
        <div
          className="map-attribution"
          dangerouslySetInnerHTML={{
            __html:
              BASEMAPS[
                basemap === "chart" || tileState === "offline"
                  ? "chart"
                  : basemap
              ].attribution,
          }}
        />
      </div>
      <div className="map-legend">
        <span>
          <Anchor size={13} /> Intake
        </span>
        <span>
          <Broadcast size={13} color="#68dcc5" /> BS-01
        </span>
        <span>
          <i className="legend-region" /> Bloom estimate
        </span>
        <span>
          <i className="legend-trajectory" /> Predicted drift
        </span>
        <span className="basemap-note">
          Imagery is not a live bloom observation
        </span>
      </div>
    </section>
  );
}
