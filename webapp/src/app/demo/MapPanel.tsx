"use client";

import { useEffect, useRef } from "react";
import "leaflet/dist/leaflet.css";

const PIER: [number, number] = [33.6067, -117.9317];

export default function MapPanel({ level }: { level: "quiet" | "alert" | "bloom" }) {
  const box = useRef<HTMLDivElement>(null);
  const marker = useRef<any>(null);

  useEffect(() => {
    let map: any;
    let cancelled = false;
    (async () => {
      const L = (await import("leaflet")).default;
      if (cancelled || !box.current) return;
      map = L.map(box.current, {
        center: [33.55, -118.05],
        zoom: 9,
        zoomControl: false,
        scrollWheelZoom: false,
        attributionControl: true,
      });
      L.tileLayer(
        "https://server.arcgisonline.com/ArcGIS/rest/services/Ocean/World_Ocean_Base/MapServer/tile/{z}/{y}/{x}",
        {
          attribution: "Esri, GEBCO, NOAA, National Geographic, DeLorme, HERE",
          maxZoom: 13,
        }
      ).addTo(map);
      L.tileLayer(
        "https://server.arcgisonline.com/ArcGIS/rest/services/Ocean/World_Ocean_Reference/MapServer/tile/{z}/{y}/{x}",
        { maxZoom: 13, pane: "overlayPane" }
      ).addTo(map);
      L.control.zoom({ position: "bottomright" }).addTo(map);

      const colour = level === "bloom" ? "#8c4b42" : level === "alert" ? "#c96442" : "#6f6d66";
      const icon = L.divIcon({
        className: "pier-pin",
        html: `<span style="--c:${colour}"><i></i></span>`,
        iconSize: [26, 26],
        iconAnchor: [13, 13],
      });
      marker.current = L.marker(PIER, { icon }).addTo(map);
      marker.current.bindTooltip("Newport Beach pier — the measured station", {
        direction: "top",
        offset: [0, -14],
      });
      L.circle(PIER, { radius: 5500, color: colour, weight: 1, opacity: 0.35, fillOpacity: 0.06 }).addTo(map);
    })();
    return () => {
      cancelled = true;
      if (map) map.remove();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const el = box.current?.querySelector(".pier-pin span") as HTMLElement | null;
    if (el) el.style.setProperty("--c", level === "bloom" ? "#8c4b42" : level === "alert" ? "#c96442" : "#6f6d66");
  }, [level]);

  return <div ref={box} className="sc-map" role="img" aria-label="Map of the Newport Beach coast with the measuring station" />;
}
