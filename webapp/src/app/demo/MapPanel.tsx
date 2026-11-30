"use client";

import { useEffect, useRef } from "react";
import "leaflet/dist/leaflet.css";

const PIER: [number, number] = [33.6067, -117.9317];
const COLOUR = { quiet: "#6f6d66", alert: "#c96442", bloom: "#8c4b42" } as const;

export default function MapPanel({
  level,
  chl,
  thr,
}: {
  level: "quiet" | "alert" | "bloom";
  chl: number;
  thr: number;
}) {
  const box = useRef<HTMLDivElement>(null);
  const core = useRef<any>(null);
  const halo = useRef<any>(null);

  useEffect(() => {
    let map: any;
    let cancelled = false;
    (async () => {
      const L = (await import("leaflet")).default;
      if (cancelled || !box.current) return;
      map = L.map(box.current, {
        center: [33.56, -118.02],
        zoom: 9,
        zoomControl: false,
        scrollWheelZoom: false,
      });
      L.tileLayer(
        "https://server.arcgisonline.com/ArcGIS/rest/services/Ocean/World_Ocean_Base/MapServer/tile/{z}/{y}/{x}",
        { attribution: "Esri, GEBCO, NOAA", maxZoom: 13 }
      ).addTo(map);
      L.tileLayer(
        "https://server.arcgisonline.com/ArcGIS/rest/services/Ocean/World_Ocean_Reference/MapServer/tile/{z}/{y}/{x}",
        { maxZoom: 13 }
      ).addTo(map);
      L.control.zoom({ position: "bottomright" }).addTo(map);

      halo.current = L.circle(PIER, {
        radius: 9000,
        color: COLOUR.quiet,
        weight: 0,
        fillColor: COLOUR.quiet,
        fillOpacity: 0.07,
      }).addTo(map);
      core.current = L.circle(PIER, {
        radius: 5000,
        color: COLOUR.quiet,
        weight: 1,
        opacity: 0.4,
        fillColor: COLOUR.quiet,
        fillOpacity: 0.12,
      }).addTo(map);

      const icon = L.divIcon({
        className: "pier-pin",
        html: `<span style="--c:${COLOUR.quiet}"><i></i></span>`,
        iconSize: [26, 26],
        iconAnchor: [13, 13],
      });
      L.marker(PIER, { icon })
        .addTo(map)
        .bindTooltip("Newport Beach pier — the measured station", { direction: "top", offset: [0, -14] });
    })();
    return () => {
      cancelled = true;
      if (map) map.remove();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const c = COLOUR[level];
    const ratio = Math.max(0.2, Math.min(chl / (thr || 1), 2.4));
    const radius = 1800 + ratio * 5200;
    if (core.current) {
      core.current.setRadius(radius);
      core.current.setStyle({
        color: c,
        fillColor: c,
        opacity: 0.45,
        fillOpacity: level === "quiet" ? 0.1 : 0.16 + 0.1 * Math.min(ratio, 2),
      });
    }
    if (halo.current) {
      halo.current.setRadius(radius * 1.9);
      halo.current.setStyle({ fillColor: c, fillOpacity: level === "quiet" ? 0.05 : 0.09 });
    }
    const el = box.current?.querySelector(".pier-pin span") as HTMLElement | null;
    if (el) el.style.setProperty("--c", c);
  }, [level, chl, thr]);

  return (
    <div
      ref={box}
      className="sc-map"
      role="img"
      aria-label="Map of the Newport Beach coast with the measuring station and the bloom extent"
    />
  );
}
