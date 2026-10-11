"use client";
import { useEffect, useRef, useState, type RefObject } from "react";
import L from "leaflet";
import { BASEMAPS, type BasemapId } from "@/data/basemaps";
import { SITE } from "@/data/scenario";

export function useMarineMap(
  host: RefObject<HTMLDivElement | null>,
  basemap: BasemapId,
  retry: number,
) {
  const map = useRef<L.Map | null>(null);
  const [ready, setReady] = useState(false);
  const [tileState, setTileState] = useState<
    "loading" | "ready" | "partial" | "offline"
  >("loading");
  const [coastError, setCoastError] = useState(false);
  const [cursor, setCursor] = useState({
    lat: SITE.center[0],
    lng: SITE.center[1],
  });
  useEffect(() => {
    if (!host.current) return;
    const controller = new AbortController();
    const m = L.map(host.current, {
      center: SITE.center,
      zoom: host.current.clientWidth < 500 ? 11 : 12,
      zoomControl: false,
      zoomSnap: 0.25,
      minZoom: 3,
      maxZoom: 18,
      attributionControl: false,
    });
    map.current = m;
    for (const [name, z] of [
      ["coast", 200],
      ["imagery", 250],
      ["chlorophyll", 350],
      ["bloom", 410],
      ["trajectory", 420],
      ["protection", 430],
    ] as const)
      m.createPane(name).style.zIndex = String(z);
    L.control
      .scale({ position: "bottomright", imperial: false, maxWidth: 90 })
      .addTo(m);
    fetch("/maps/gulf-coast.geojson", { signal: controller.signal })
      .then((r) => {
        if (!r.ok) throw new Error("Coastline unavailable");
        return r.json();
      })
      .then((data) => {
        L.geoJSON(data, {
          pane: "coast",
          style: {
            color: "#416272",
            fillColor: "#19323c",
            fillOpacity: 1,
            weight: 1,
          },
          interactive: false,
        }).addTo(m);
      })
      .catch((e) => {
        if (e.name !== "AbortError") setCoastError(true);
      });
    for (let lat = 24.6; lat < 25.8; lat += 0.05)
      L.polyline(
        [
          [lat, 55.8],
          [lat, 57.1],
        ],
        {
          pane: "coast",
          color: "#355a68",
          opacity: 0.22,
          weight: 0.6,
          interactive: false,
        },
      ).addTo(m);
    for (let lng = 55.8; lng < 57.1; lng += 0.05)
      L.polyline(
        [
          [24.6, lng],
          [25.8, lng],
        ],
        {
          pane: "coast",
          color: "#355a68",
          opacity: 0.22,
          weight: 0.6,
          interactive: false,
        },
      ).addTo(m);
    m.whenReady(() => setReady(true));
    const resize = new ResizeObserver(() => m.invalidateSize());
    resize.observe(host.current);
    const onMove = (event: L.LeafletMouseEvent) =>
      setCursor({ lat: event.latlng.lat, lng: event.latlng.lng });
    m.on("mousemove", onMove);
    return () => {
      controller.abort();
      resize.disconnect();
      m.off("mousemove", onMove);
      m.remove();
      map.current = null;
    };
  }, [host]);
  useEffect(() => {
    if (!ready || !map.current) return;
    const m = map.current;
    if (basemap === "chart") return;
    const config = BASEMAPS[basemap];
    let loaded = 0,
      failures = 0,
      disposed = false;
    const tile = L.tileLayer(config.url, {
      pane: "imagery",
      maxZoom: config.maxZoom,
      maxNativeZoom: basemap === "satellite" ? 17 : 19,
      updateWhenIdle: true,
      keepBuffer: 1,
      className: `real-basemap basemap-${basemap}`,
      referrerPolicy: "strict-origin-when-cross-origin",
    });
    const fallback = () => {
      if (disposed) return;
      if (!loaded) {
        m.removeLayer(tile);
        setTileState("offline");
      } else setTileState(failures ? "partial" : "ready");
    };
    const timeout = setTimeout(fallback, 12000);
    tile.on("loading", () => {
      if (!disposed) setTileState("loading");
    });
    tile.on("tileload", () => {
      loaded++;
      if (!disposed) setTileState(failures ? "partial" : "ready");
    });
    tile.on("tileerror", () => {
      failures++;
      if (loaded && !disposed) setTileState("partial");
    });
    tile.on("load", () => {
      clearTimeout(timeout);
      queueMicrotask(fallback);
    });
    tile.addTo(m);
    return () => {
      disposed = true;
      clearTimeout(timeout);
      tile.off();
      if (m.hasLayer(tile)) m.removeLayer(tile);
    };
  }, [ready, basemap, retry]);
  return {
    map,
    ready,
    tileState: basemap === "chart" ? ("offline" as const) : tileState,
    coastError,
    cursor,
  };
}
