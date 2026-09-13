"use client";
import L from "leaflet";
import { useEffect, useRef, useState } from "react";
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
} from "@phosphor-icons/react";
import { FRAMES, RISK_COLORS, SITE } from "@/data/scenario";
import { bloomRing, satelliteCells } from "@/lib/map-geometry";
import type { OperationsSnapshot, ReplayState } from "@/types/operations";
import { DataRow, SourceBadge } from "./ui";

const layerNames = {
  buoy: "BloomShield buoy",
  bloom: "Bloom-risk region",
  satellite: "Satellite chlorophyll",
  trajectory: "Predicted trajectory",
  protection: "Intake protection zone",
};
type Selection = "buoy" | "bloom" | "intake" | null;
export default function OceanMap({
  state,
  snapshot,
}: {
  state: ReplayState;
  snapshot: OperationsSnapshot;
}) {
  const host = useRef<HTMLDivElement>(null),
    map = useRef<L.Map | null>(null),
    dynamicLayer = useRef<L.LayerGroup | null>(null);
  const [ready, setReady] = useState(false),
    [error, setError] = useState(false),
    [attempt, setAttempt] = useState(0);
  const [selection, setSelection] = useState<Selection>(null),
    [showLayers, setShowLayers] = useState(false);
  const [layers, setLayers] = useState({
    buoy: true,
    bloom: true,
    satellite: true,
    trajectory: true,
    protection: true,
  });
  useEffect(() => {
    if (!host.current) return;
    const controller = new AbortController();
    const m = L.map(host.current, {
      center: SITE.center,
      zoom: host.current.clientWidth < 500 ? 11.25 : 12,
      zoomSnap: 0.25,
      zoomControl: false,
      minZoom: 9,
      maxZoom: 15,
      attributionControl: false,
      maxBounds: [
        [24.6, 55.8],
        [25.8, 57.1],
      ],
      maxBoundsViscosity: 0.8,
    });
    map.current = m;
    L.control
      .scale({ position: "bottomright", imperial: false, maxWidth: 100 })
      .addTo(m);
    for (let lat = 24.6; lat < 25.8; lat += 0.05)
      L.polyline(
        [
          [lat, 55.8],
          [lat, 57.1],
        ],
        { color: "#27434b", opacity: 0.3, weight: 0.6, interactive: false },
      ).addTo(m);
    for (let lng = 55.8; lng < 57.1; lng += 0.05)
      L.polyline(
        [
          [24.6, lng],
          [25.8, lng],
        ],
        { color: "#27434b", opacity: 0.3, weight: 0.6, interactive: false },
      ).addTo(m);
    const label = (position: L.LatLngExpression, name: string, cls: string) =>
      L.marker(position, {
        interactive: false,
        keyboard: false,
        icon: L.divIcon({
          className: cls,
          html: name,
          iconSize: [150, 30],
          iconAnchor: [75, 15],
        }),
      }).addTo(m);
    fetch("/maps/gulf-coast.geojson", { signal: controller.signal })
      .then((r) => {
        if (!r.ok) throw new Error("Coastline unavailable");
        return r.json();
      })
      .then((data) => {
        L.geoJSON(data, {
          style: {
            color: "#49606b",
            fillColor: "#1b2b33",
            fillOpacity: 1,
            weight: 1.5,
          },
          interactive: false,
        }).addTo(m);
        label([25.184, 56.308], "FUJAIRAH", "land-label");
        label([25.145, 56.3], "UNITED ARAB EMIRATES", "country-label");
        label([25.235, 56.48], "GULF OF OMAN", "ocean-label");
        label([25.115, 56.52], "25° 09′ N / 56° 26′ E", "coordinate-label");
        dynamicLayer.current = L.layerGroup().addTo(m);
        setReady(true);
      })
      .catch((e) => {
        if (e.name !== "AbortError") setError(true);
      });
    const resize = new ResizeObserver(() => m.invalidateSize());
    resize.observe(host.current);
    return () => {
      controller.abort();
      resize.disconnect();
      m.remove();
      map.current = null;
      dynamicLayer.current = null;
    };
  }, [attempt]);
  useEffect(() => {
    const group = dynamicLayer.current;
    if (!ready || !group) return;
    group.clearLayers();
    const demo = state.mode === "demo",
      bloom = snapshot.bloom;
    const color = snapshot.risk.data
      ? RISK_COLORS[snapshot.risk.data.level]
      : "#859aa6";
    if (layers.satellite && demo)
      satelliteCells(bloom).forEach((cell) =>
        L.rectangle(cell.bounds, {
          stroke: false,
          fillColor: !bloom
            ? "#398c9c"
            : cell.strength > 0.55
              ? "#d9b84d"
              : "#488d73",
          fillOpacity: (!bloom ? 0.14 : 0.32) * cell.strength,
          interactive: false,
        }).addTo(group),
      );
    if (layers.protection) {
      L.circle(SITE.intake, {
        radius: SITE.protectionRadiusM,
        color: state.treatment === "active" ? "#67e8d2" : "#5aaaba",
        weight: 1,
        dashArray: "5 6",
        fillColor: "#37b6bb",
        fillOpacity: state.treatment === "active" ? 0.15 : 0.05,
        interactive: false,
        className: state.treatment === "active" ? "treatment-zone" : "",
      }).addTo(group);
      L.polyline([SITE.intake, SITE.buoy], {
        color: "#6ab7ba",
        weight: 1,
        dashArray: "3 5",
        interactive: false,
      }).addTo(group);
    }
    if (bloom && layers.bloom) {
      // Regional bloom stays red after local mitigation; the satellite observation has not changed.
      const bloomColor = state.stage >= 4 ? "#f46169" : color;
      [1.3, 1, 0.65].forEach((scale, i) =>
        L.polygon(bloomRing(bloom, scale), {
          color: bloomColor,
          weight: i === 1 ? 1.5 : 0.7,
          opacity: i === 1 ? 0.85 : 0.3,
          fillColor: bloomColor,
          fillOpacity: [0.045, 0.14, 0.2][i],
          className: "bloom-polygon",
        })
          .on("click", () => setSelection("bloom"))
          .addTo(group),
      );
      L.marker(bloom.center, {
        icon: L.divIcon({
          className: "bloom-map-label",
          html: `<span class="map-bloom-dot" style="background:${bloomColor}"></span>${state.stage >= 4 ? "HAB REGION" : "CHLOROPHYLL ANOMALY"}<small>SIMULATED · ${bloom.areaKm2.toFixed(1)} km²</small>`,
          iconSize: [175, 44],
          iconAnchor: [85, 20],
        }),
        keyboard: true,
        title: "View bloom details",
      })
        .on("click", () => setSelection("bloom"))
        .addTo(group);
      if (layers.trajectory && state.stage >= 5) {
        const midpoint: L.LatLngTuple = [
          (bloom.center[0] + SITE.intake[0]) / 2,
          (bloom.center[1] + SITE.intake[1]) / 2,
        ];
        L.polyline([bloom.center, midpoint, SITE.intake], {
          color: "#e7bca2",
          weight: 1.8,
          dashArray: "6 7",
          interactive: false,
        }).addTo(group);
        L.marker(midpoint, {
          interactive: false,
          icon: L.divIcon({
            className: "trajectory-arrow",
            html: "↙",
            iconSize: [22, 22],
          }),
        }).addTo(group);
      }
    }
    L.marker(SITE.intake, {
      title: "View intake protection zone",
      icon: L.divIcon({
        className: "intake-map-marker",
        html: '<span class="intake-glyph">▥</span><div>INTAKE A<small>Protected zone</small></div>',
        iconSize: [130, 35],
        iconAnchor: [15, 17],
      }),
    })
      .on("click", () => setSelection("intake"))
      .addTo(group);
    if (layers.buoy)
      L.marker(SITE.buoy, {
        title: "View BS-01 telemetry",
        icon: L.divIcon({
          className: `buoy-map-marker ${state.treatment === "active" ? "active" : ""}`,
          html: `<span class="buoy-glyph"><i></i></span><div>BS-01<small>${demo ? (state.treatment === "active" ? "Treatment active · DEMO" : "Online · DEMO") : "Unavailable"}</small></div>`,
          iconSize: [165, 43],
          iconAnchor: [15, 22],
        }),
      })
        .on("click", () => setSelection("buoy"))
        .addTo(group);
  }, [
    ready,
    layers,
    state.mode,
    state.stage,
    state.treatment,
    snapshot.bloom,
    snapshot.risk.data,
  ]);
  const visibleSelection =
    selection === "bloom" && !snapshot.bloom ? null : selection;
  return (
    <section className="ocean-map-panel" aria-label="Interactive intake map">
      <div className="map-toolbar">
        <div>
          <span className="status-dot cyan" />
          <strong>Intake A</strong>
          <span className="divider" />
          <span>Coastal monitoring sector</span>
        </div>
        <SourceBadge status={state.mode === "demo" ? "DEMO" : "UNAVAILABLE"} />
      </div>
      <div className="map-viewport">
        <div ref={host} className="leaflet-host" data-testid="ocean-map" />
        {!ready && (
          <div className="map-loading">
            {error ? (
              <>
                <strong>Coastline could not load</strong>
                <button
                  onClick={() => {
                    setError(false);
                    setReady(false);
                    setAttempt((a) => a + 1);
                  }}
                >
                  Retry map
                </button>
              </>
            ) : (
              "Loading local marine chart…"
            )}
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
                (host.current?.clientWidth ?? 800) < 500 ? 11.25 : 12,
              )
            }
          >
            <Crosshair size={19} />
          </button>
        </div>
        {showLayers && (
          <div className="layer-menu">
            <strong>Visible layers</strong>
            {Object.entries(layerNames).map(([key, name]) => (
              <label key={key}>
                <input
                  type="checkbox"
                  checked={layers[key as keyof typeof layers]}
                  onChange={(e) =>
                    setLayers((old) => ({ ...old, [key]: e.target.checked }))
                  }
                />
                {name}
              </label>
            ))}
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
                    ? `${snapshot.buoy.data.oxygen} mg/L · ${snapshot.buoy.data.turbidity} NTU`
                    : "—"}
                </DataRow>
                <DataRow label="pH / temperature">
                  {snapshot.buoy.data
                    ? `${snapshot.buoy.data.ph} · ${snapshot.buoy.data.temperature}°C`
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
                    : "Offshore region"}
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
                ? FRAMES[state.stage].title
                : "Awaiting source connection"}
            </h3>
            <p>
              {state.mode === "demo"
                ? FRAMES[state.stage].narrative
                : "The illustrative deployment remains visible. No live environmental observations are available."}
            </p>
            {snapshot.bloom && (
              <button onClick={() => setSelection("bloom")}>
                Inspect bloom region <ArrowRight size={14} />
              </button>
            )}
          </div>
        )}
        <div className="map-attribution">
          Coastline:{" "}
          <a
            href="https://www.naturalearthdata.com/about/terms-of-use/"
            target="_blank"
            rel="noreferrer"
          >
            Natural Earth
          </a>{" "}
          · Not for navigation
        </div>
      </div>
      <div className="map-legend">
        <span>
          <Anchor size={13} /> Intake
        </span>
        <span>
          <Broadcast size={13} color="#68dcc5" /> BS-01
        </span>
        <span>
          <i className="legend-region" /> Bloom region
        </span>
        <span>
          <i className="legend-trajectory" /> Predicted drift
        </span>
        <div className="chl-legend">
          <span>Chl-a</span>
          <i />
          <span>Low → High</span>
        </div>
      </div>
    </section>
  );
}
