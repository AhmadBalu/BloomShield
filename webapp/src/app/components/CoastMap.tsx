"use client";

import { useI18n } from "@/lib/i18n";

import { useEffect, useRef, useState } from "react";
import "leaflet/dist/leaflet.css";

export type Hotspot = { lat: number; lon: number; chl: number; date: string };
export type BloomPatch = {
  id: string; date: string; lat: number; lon: number; peak: number; mean: number;
  pixels: number; radiusKm: number; distanceToIntakeKm: number; trend: "closing" | "opening" | "steady";
};
export type Region = { latMin: number; latMax: number; lonMin: number; lonMax: number };
export type Waypoint = { hours: number; lat: number; lon: number; distanceToIntakeKm: number };
export type DriftPath = {
  patchId: string; startLat: number; startLon: number; bearingDeg: number; speedKmDay: number;
  path: Waypoint[]; envelope: { hours: number; low: [number, number]; high: [number, number] }[];
  distanceNowKm: number; distance24Km: number; distance72Km: number;
  approaching: boolean; etaHours: number | null; note: string;
};

const SITES = [
  { key: "stearns", name: "Stearns Wharf", role: "station", lat: 34.410, lon: -119.685 },
  { key: "santamonica", name: "Santa Monica Pier", role: "station", lat: 34.008, lon: -118.499 },
  { key: "newport", name: "Newport Beach Pier", role: "primary", lat: 33.606, lon: -117.929 },
  { key: "scripps", name: "Scripps Pier", role: "station", lat: 32.866, lon: -117.254 },
  { key: "carlsbad", name: "Carlsbad SWRO intake", role: "plant", lat: 33.140, lon: -117.340 },
];

const BASEMAPS: Record<string, { url: string; attribution: string; label: string }> = {
  imagery: {
    label: "Satellite imagery",
    url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    attribution: "Imagery © Esri, Maxar, Earthstar Geographics",
  },
  ocean: {
    label: "Ocean chart",
    url: "https://server.arcgisonline.com/ArcGIS/rest/services/Ocean/World_Ocean_Base/MapServer/tile/{z}/{y}/{x}",
    attribution: "Ocean basemap © Esri, GEBCO, NOAA",
  },
  streets: {
    label: "Streets",
    url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attribution: "Streets © Esri",
  },
};

export function CoastMap({
  hotspots = [], blooms = [], drift = [], region, highlightDate,
}: {
  hotspots?: Hotspot[]; blooms?: BloomPatch[]; drift?: DriftPath[]; region?: Region; highlightDate?: string | null;
}) {
  const { t, lang } = useI18n();
  const ref = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<any>(null);
  const groupRef = useRef<any>(null);
  const Lref = useRef<any>(null);
  const tileRef = useRef<any>(null);
  const [ready, setReady] = useState(false);
  const [tilesUnavailable, setTilesUnavailable] = useState(false);
  const [basemap, setBasemap] = useState<keyof typeof BASEMAPS>("imagery");
  const [showPaths, setShowPaths] = useState(true);
  const [layer, setLayer] = useState<"patches" | "pixels">("patches");

  // create the map once (Leaflet is browser-only, so import it inside the effect)
  useEffect(() => {
    let cancelled = false;
    (async () => {
      const L = (await import("leaflet")).default;
      if (cancelled || !ref.current || mapRef.current) return;
      Lref.current = L;
      const r = region ?? { latMin: 32.85, latMax: 33.75, lonMin: -118.15, lonMax: -116.95 };
      const map = L.map(ref.current, {
        center: [(r.latMin + r.latMax) / 2, (r.lonMin + r.lonMax) / 2],
        zoom: 9, scrollWheelZoom: true, zoomControl: true,
      });
      groupRef.current = L.layerGroup().addTo(map);
      L.control.scale({ metric: true, imperial: false, position: "bottomleft" }).addTo(map);
      mapRef.current = map;
      setTimeout(() => map.invalidateSize(), 250);
      if (!cancelled) setReady(true);
    })();
    return () => { cancelled = true; };
  }, []);   // eslint-disable-line react-hooks/exhaustive-deps

  // basemap switcher
  useEffect(() => {
    const L = Lref.current, map = mapRef.current;
    if (!L || !map || !ready) return;
    if (tileRef.current) map.removeLayer(tileRef.current);
    setTilesUnavailable(false);
    const tiles = L.tileLayer(BASEMAPS[basemap].url, { attribution: BASEMAPS[basemap].attribution, maxZoom: 18 });
    let tileErrors = 0;
    let tileLoads = 0;
    tiles.on("loading", () => { tileErrors = 0; tileLoads = 0; });
    tiles.on("tileerror", () => { tileErrors += 1; });
    tiles.on("tileload", () => { tileLoads += 1; setTilesUnavailable(false); });
    tiles.on("load", () => setTilesUnavailable(tileErrors > 0 && tileLoads === 0));
    tileRef.current = tiles.addTo(map);
    tiles.bringToBack();
    return () => { tiles.off(); };
  }, [basemap, ready]);

  // draw overlays
  useEffect(() => {
    const L = Lref.current, map = mapRef.current, group = groupRef.current;
    if (!L || !map || !group || !ready) return;
    group.clearLayers();
    const r = region ?? { latMin: 32.85, latMax: 33.75, lonMin: -118.15, lonMax: -116.95 };

    L.rectangle([[r.latMin, r.lonMin], [r.latMax, r.lonMax]], {
      color: "#3f6d9e", weight: 1.4, dashArray: "6 5", fillColor: "#3f6d9e", fillOpacity: 0.04,
    }).bindTooltip(`${lang === "ar" ? "منطقة الرصد" : "Monitored region"} · Sentinel-3A ${r.latMin}–${r.latMax}°N, ${Math.abs(r.lonMin)}–${Math.abs(r.lonMax)}°W`, { sticky: true })
      .addTo(group);

    const shownPixels = highlightDate ? hotspots.filter((h) => h.date === highlightDate) : hotspots;
    const shownBlooms = highlightDate ? blooms.filter((b) => b.date === highlightDate) : blooms;
    const maxChl = Math.max(0.5, ...shownPixels.map((p) => p.chl));

    if (layer === "pixels") {
      shownPixels.forEach((h) => {
        // sqrt scaling so the low oligotrophic range is still readable
        const t = Math.sqrt(Math.min(1, h.chl / maxChl));
        L.circleMarker([h.lat, h.lon], {
          radius: 2.2 + 6 * t, color: "rgba(140,110,80,0.3)", weight: 0.4,
          fillColor: `rgb(${Math.round(205 + 50 * t)},${Math.round(165 - 85 * t)},${Math.round(115 - 55 * t)})`,
          fillOpacity: 0.35 + 0.45 * t,
        }).bindTooltip(`${lang === "ar" ? "بكسل" : "pixel"} · ${h.date} · ${h.chl.toFixed(2)} µg/L`, { sticky: true }).addTo(group);
      });
    } else {
      shownBlooms.forEach((b) => {
        const col = b.peak >= 10 ? "#b3472f" : "#d98a4f";
        L.circle([b.lat, b.lon], {
          radius: Math.max(1200, b.radiusKm * 1000), color: col, weight: 1.6, fillColor: col, fillOpacity: 0.28,
        }).bindPopup(
          `<b>${lang === "ar" ? "بقعة ازدهار مرصودة" : "Detected bloom patch"}</b><br/>${b.date} · ${t("workspace.peak")} ${b.peak} µg/L · ${t("workspace.mean")} ${b.mean}<br/>` +
          `${b.pixels} ${t("workspace.pixels")} · ≈${b.radiusKm} ${t("workspace.km")} (${t("workspace.radius")})<br/>${b.distanceToIntakeKm} ${lang === "ar" ? "كم من المأخذ" : "km from the intake"} · ${lang === "ar" ? { closing: "تقترب", opening: "تبتعد", steady: "مستقرة" }[b.trend] : b.trend}`
        ).bindTooltip(`${b.date} · ${t("workspace.peak")} ${b.peak} µg/L · ${b.distanceToIntakeKm} ${lang === "ar" ? "كم من المأخذ" : "km from intake"}`, { sticky: true }).addTo(group);
      });
    }

    if (showPaths) {
      drift.filter((d) => shownBlooms.some((b) => b.id === d.patchId)).forEach((d) => {
        const col = d.approaching ? "#a8443a" : "#2f3b4a";
        const line: [number, number][] = d.path.map((w) => [w.lat, w.lon]);
        if (line.length > 1) {
          const cone: [number, number][] = [
            ...d.envelope.map((e) => [e.high[0], e.high[1]] as [number, number]),
            ...[...d.envelope].reverse().map((e) => [e.low[0], e.low[1]] as [number, number]),
          ];
          L.polygon(cone, { stroke: false, fillColor: col, fillOpacity: 0.1 }).addTo(group);
          L.polyline(line, { color: col, weight: 2, dashArray: "5 4", opacity: 0.95 })
            .bindTooltip(
              `${lang === "ar" ? "المسار المتوقع · الاتجاه" : "projected path · bearing"} ${d.bearingDeg}° · ${d.speedKmDay} km/day<br/>` +
              `${lang === "ar" ? "المسافة إلى المأخذ" : "intake"} ${d.distanceNowKm} → ${d.distance24Km} km (24 h) → ${d.distance72Km} km (72 h)` +
              (d.etaHours ? `<br/>ETA ≈ ${d.etaHours} h` : ""), { sticky: true })
            .addTo(group);
          const end = d.path[d.path.length - 1];
          L.circleMarker([end.lat, end.lon], { radius: 5, color: col, weight: 1.8, fillColor: "#fff", fillOpacity: 0.9 })
            .bindTooltip(t("workspace.modelledPosition"), { sticky: true }).addTo(group);
        }
      });
    }

    SITES.forEach((s) => {
      const isPlant = s.role === "plant", isPrimary = s.role === "primary";
      const col = isPlant ? "#a8443a" : isPrimary ? "#3f6d9e" : "#4b4a45";
      L.circleMarker([s.lat, s.lon], {
        radius: isPrimary || isPlant ? 7 : 5.5, color: "#fff", weight: 2, fillColor: col, fillOpacity: 1,
      }).bindTooltip(s.name, { permanent: true, direction: "right", className: "map-label" })
        .bindPopup(`<b>${s.name}</b><br/>${isPlant ? t("workspace.intakePopup") : t("workspace.stationPopup")}`)
        .addTo(group);
    });

    L.polyline([[SITES[2].lat, SITES[2].lon], [SITES[4].lat, SITES[4].lon]], {
      color: "#a8443a", weight: 1.4, dashArray: "6 5", opacity: 0.6,
    }).bindTooltip(t("workspace.pierDistance"), { sticky: true }).addTo(group);

    map.fitBounds([[r.latMin - 0.12, r.lonMin - 0.12], [r.latMax + 0.12, r.lonMax + 0.12]], { padding: [10, 10] });
  }, [ready, hotspots, blooms, drift, region, highlightDate, layer, showPaths, lang, t]);

  return (
    <div>
      <div style={{ display: "flex", gap: 6, alignItems: "center", marginBottom: 12, flexWrap: "wrap" }}>
        <span className="small" style={{ marginRight: 4 }}>{t("workspace.layer")}</span>
        <button className="tab"
                style={{ borderBottomColor: layer === "patches" ? "var(--accent)" : "transparent", color: layer === "patches" ? "var(--text)" : "var(--muted)" }}
                onClick={() => setLayer("patches")}>{t("workspace.patches")}</button>
        <button className="tab"
                style={{ borderBottomColor: layer === "pixels" ? "var(--accent)" : "transparent", color: layer === "pixels" ? "var(--text)" : "var(--muted)" }}
                onClick={() => setLayer("pixels")}>{t("workspace.rawPixels")}</button>
        <button className="tab"
                style={{ borderBottomColor: showPaths ? "var(--accent)" : "transparent", color: showPaths ? "var(--text)" : "var(--muted)" }}
                onClick={() => setShowPaths(!showPaths)}>{showPaths ? "✓ " : ""}{t("workspace.projected")}</button>
        <span className="small" style={{ marginLeft: 10, marginRight: 4 }}>{t("workspace.basemap")}</span>
        {(Object.keys(BASEMAPS) as (keyof typeof BASEMAPS)[]).map((k) => (
          <button key={k} className="tab"
                  style={{ borderBottomColor: basemap === k ? "var(--accent)" : "transparent", color: basemap === k ? "var(--text)" : "var(--muted)" }}
                  onClick={() => setBasemap(k)}>{lang === "ar" ? { imagery: "صور الأقمار الصناعية", ocean: "خريطة بحرية", streets: "الشوارع" }[k] : BASEMAPS[k].label}</button>
        ))}
      </div>

      <div className="mapwrap" style={{ position: "relative" }}>
        <div ref={ref} style={{ height: "clamp(300px, 54vh, 520px)", width: "100%", background: "#dbe6ee" }} />
        {!ready && (
          <div style={{ position: "absolute", inset: 0, display: "grid", placeItems: "center", color: "#6f6d66", fontSize: 13 }}>
            {t("workspace.loadingMap")}
          </div>
        )}
      </div>

      {tilesUnavailable && (
        <p className="small" role="status">{t("workspace.tileStatus")}</p>
      )}
      <div className="legend">
        <span><i style={{ background: "#3f6d9e" }} />{t("workspace.primaryStation")}</span>
        <span><i style={{ background: "#a8443a" }} />{t("workspace.intake")}</span>
        <span><i style={{ background: "rgba(217,138,79,0.8)" }} />{t("workspace.patchLegend")}</span>
        <span><i style={{ background: "#b3472f" }} />{t("workspace.strongPatch")}</span>
        <span><i style={{ background: "#4b4a45" }} />{t("workspace.secondaryStation")}</span>
        <span><i style={{ background: "#2f3b4a" }} />{t("workspace.pathLegend")}</span>
        <span>{t("workspace.mapHint")}</span>
      </div>
    </div>
  );
}