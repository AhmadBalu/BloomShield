"use client";
import { useEffect, useRef, type RefObject } from "react";
import L from "leaflet";
import gsap from "gsap";
import { useGSAP } from "@gsap/react";
import { DEMO, FRAMES, RISK_COLORS, SITE } from "@/data/scenario";
import { bloomRing, satelliteCells } from "@/lib/map-geometry";
import type { OperationsSnapshot, ReplayState } from "@/types/operations";
gsap.registerPlugin(useGSAP);
export type MapSelection = "buoy" | "bloom" | "intake" | null;
export const LAYER_NAMES = {
  buoy: "BloomShield buoy",
  bloom: "Bloom-risk region",
  satellite: "Chlorophyll observation",
  trajectory: "Predicted trajectory",
  protection: "Intake protection zone",
};
export type LayerVisibility = Record<keyof typeof LAYER_NAMES, boolean>;

export function MapOverlays({
  map,
  host,
  ready,
  state,
  snapshot,
  layers,
  select,
}: {
  map: RefObject<L.Map | null>;
  host: RefObject<HTMLDivElement | null>;
  ready: boolean;
  state: ReplayState;
  snapshot: OperationsSnapshot;
  layers: LayerVisibility;
  select: (selection: MapSelection) => void;
}) {
  const polygons = useRef<L.Polygon[]>([]),
    label = useRef<L.Marker | null>(null);
  const visual = useRef({ lat: 25.23, lng: 56.49, radius: 0, intensity: 0 });
  const bloom = snapshot.bloom,
    riskLevel = snapshot.risk.data?.level;
  const hasBloom = !!bloom,
    lat = bloom?.center[0],
    lng = bloom?.center[1],
    radius = bloom?.radiusKm,
    intensity = bloom?.intensity ?? 1;
  useEffect(() => {
    if (!ready || !map.current) return;
    const m = map.current,
      group = L.layerGroup().addTo(m);
    L.marker(SITE.intake, {
      title: "View intake protection zone",
      icon: L.divIcon({
        className: "intake-map-marker",
        html: '<span class="intake-glyph">▥</span><div>INTAKE A<small>Protected intake</small></div>',
        iconSize: [150, 38],
        iconAnchor: [16, 19],
      }),
    })
      .on("click", () => select("intake"))
      .addTo(group);
    if (layers.buoy)
      L.marker(SITE.buoy, {
        title: "View BS-01 telemetry",
        icon: L.divIcon({
          className: `buoy-map-marker ${state.treatment === "active" ? "active" : ""}`,
          html: `<span class="buoy-glyph"><i></i></span><div>BS-01<small>${state.mode === "live" ? "Unavailable" : state.treatment === "active" ? "Treating · DEMO" : "Online · DEMO"}</small></div>`,
          iconSize: [160, 42],
          iconAnchor: [16, 21],
        }),
      })
        .on("click", () => select("buoy"))
        .addTo(group);
    if (layers.protection) {
      L.circle(SITE.intake, {
        pane: "protection",
        radius: SITE.protectionRadiusM,
        color: "#a3eee0",
        weight: 1.2,
        dashArray: "5 7",
        fillColor: "#57debd",
        fillOpacity: state.treatment === "active" ? 0.12 : 0.035,
        interactive: false,
        className: "protection-boundary",
      }).addTo(group);
      L.polyline([SITE.intake, SITE.buoy], {
        pane: "protection",
        color: "#86d9d1",
        weight: 1,
        dashArray: "3 6",
        interactive: false,
      }).addTo(group);
      if (state.treatment === "active")
        [480, 900, 1350].forEach((r, i) =>
          L.circle(SITE.buoy, {
            pane: "protection",
            radius: r,
            color: "#8ffff0",
            weight: 1.1,
            opacity: 0.5 - i * 0.12,
            fill: false,
            interactive: false,
            className: `acoustic-ring ring-${i} ${state.playing ? "running" : "paused"}`,
          }).addTo(group),
        );
    }
    return () => {
      m.removeLayer(group);
    };
  }, [
    ready,
    layers.buoy,
    layers.protection,
    state.mode,
    state.treatment,
    state.playing,
    map,
    select,
  ]);

  useEffect(() => {
    if (!ready || !map.current || !layers.satellite || state.mode !== "demo")
      return;
    const m = map.current,
      group = L.layerGroup().addTo(m);
    // Observation footprint stays tied to its acquisition, independent of modeled treatment.
    const frame = FRAMES[state.stage >= 4 ? 4 : state.stage >= 1 ? 1 : 0];
    satelliteCells(frame.bloom).forEach((cell) =>
      L.rectangle(cell.bounds, {
        pane: "chlorophyll",
        stroke: false,
        fillColor: !frame.bloom
          ? "#54b8ba"
          : cell.strength > 0.55
            ? "#f4d16e"
            : "#9ea659",
        fillOpacity: cell.strength * 0.32,
        interactive: false,
      }).addTo(group),
    );
    return () => {
      m.removeLayer(group);
    };
  }, [ready, layers.satellite, state.mode, state.stage, map]);

  useEffect(() => {
    if (
      !ready ||
      !map.current ||
      !layers.trajectory ||
      !hasBloom ||
      !snapshot.bloom?.approaching ||
      state.authorizedAt
    )
      return;
    const m = map.current,
      group = L.layerGroup().addTo(m),
      center = snapshot.bloom.center;
    L.polyline([center, SITE.intake], {
      pane: "trajectory",
      color: "#ffdda8",
      weight: 2,
      dashArray: "7 9",
      interactive: false,
    }).addTo(group);
    L.marker(
      [(center[0] + SITE.intake[0]) / 2, (center[1] + SITE.intake[1]) / 2],
      {
        interactive: false,
        keyboard: false,
        icon: L.divIcon({
          className: "trajectory-arrow",
          html: "↙",
          iconSize: [22, 22],
        }),
      },
    ).addTo(group);
    return () => {
      m.removeLayer(group);
    };
  }, [
    ready,
    layers.trajectory,
    state.authorizedAt,
    hasBloom,
    snapshot.bloom,
    map,
  ]);

  useGSAP(
    () => {
      const m = map.current;
      if (!ready || !m) return;
      const remove = () => {
        polygons.current.forEach((p) => m.removeLayer(p));
        polygons.current = [];
        if (label.current) m.removeLayer(label.current);
        label.current = null;
      };
      const context = gsap.matchMedia();
      context.add(
        { reduce: "(prefers-reduced-motion: reduce)", all: "(min-width: 0px)" },
        (media) => {
          const targetVisible =
            hasBloom && layers.bloom && state.mode === "demo";
          const color =
            state.stage >= 4 ? "#ff6574" : RISK_COLORS[riskLevel ?? "NORMAL"];
          let active = true;
          const animated = { ...visual.current };
          const render = () => {
            if (!active) return;
            Object.assign(visual.current, animated);
            if (!polygons.current.length) return;
            const region = {
              center: [visual.current.lat, visual.current.lng] as [
                number,
                number,
              ],
              radiusKm: visual.current.radius,
              areaKm2: 0,
              distanceKm: 0,
              exposureHours: DEMO.leadTimeHours,
              approaching: false,
            };
            polygons.current.forEach((p, i) => {
              p.setLatLngs(bloomRing(region, [1.24, 1, 0.68][i]));
              p.setStyle({
                color,
                fillColor: color,
                opacity: [0.28, 0.9, 0.5][i] * visual.current.intensity,
                fillOpacity: [0.05, 0.22, 0.3][i] * visual.current.intensity,
              });
            });
            label.current
              ?.setLatLng(region.center)
              .setOpacity(visual.current.intensity);
          };
          if (targetVisible && !polygons.current.length) {
            Object.assign(animated, {
              lat: lat!,
              lng: lng!,
              radius: radius!,
              intensity: 0,
            });
            polygons.current = [1.24, 1, 0.68].map((scale) =>
              L.polygon(bloomRing(snapshot.bloom!, scale), {
                pane: "bloom",
                className: "bloom-polygon",
                color,
                fillColor: color,
                weight: 1.5,
                fillOpacity: 0,
                opacity: 0,
              })
                .on("click", () => select("bloom"))
                .addTo(m),
            );
            label.current = L.marker([lat!, lng!], {
              title: "View bloom details",
              opacity: 0,
              icon: L.divIcon({
                className: "bloom-map-label",
                html: '<span class="map-bloom-dot"></span> BLOOM REGION<small>SIMULATED ESTIMATE</small>',
                iconSize: [166, 40],
                iconAnchor: [83, 20],
              }),
            })
              .on("click", () => select("bloom"))
              .addTo(m);
          }
          const duration =
            media.conditions?.reduce ||
            (!state.playing && state.treatment !== "completed")
              ? 0
              : 0.8;
          gsap.to(animated, {
            lat: lat ?? visual.current.lat,
            lng: lng ?? visual.current.lng,
            radius: targetVisible ? radius! : 0,
            intensity: targetVisible ? Math.max(0.1, intensity) : 0,
            duration,
            ease: "power1.inOut",
            overwrite: true,
            onUpdate: render,
            onComplete: () => {
              if (!targetVisible) remove();
            },
          });
          return () => {
            active = false;
            gsap.killTweensOf(animated);
          };
        },
      );
      return () => context.revert();
    },
    {
      scope: host,
      dependencies: [
        ready,
        hasBloom,
        lat,
        lng,
        radius,
        intensity,
        riskLevel,
        layers.bloom,
        state.mode,
        state.playing,
        state.treatment,
      ],
      revertOnUpdate: true,
    },
  );
  useEffect(
    () => () => {
      gsap.killTweensOf(visual.current);
      polygons.current = [];
      label.current = null;
    },
    [],
  );
  return null;
}
