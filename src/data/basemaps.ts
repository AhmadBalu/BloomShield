export type BasemapId = "satellite" | "street" | "chart";
export const BASEMAPS = {
  satellite: {
    name: "Satellite",
    label: "Esri World Imagery",
    maxZoom: 18,
    url: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    attribution:
      'Imagery © <a href="https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9" target="_blank" rel="noreferrer">Esri</a>, Vantor, Earthstar Geographics & GIS User Community',
  },
  street: {
    name: "Street",
    label: "OpenStreetMap",
    maxZoom: 19,
    url: "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
    attribution:
      '© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noreferrer">OpenStreetMap contributors</a>',
  },
  chart: {
    name: "Chart",
    label: "Offline coastline",
    maxZoom: 16,
    url: "",
    attribution:
      'Coastline: <a href="https://www.naturalearthdata.com/about/terms-of-use/" target="_blank" rel="noreferrer">Natural Earth</a> · Not for navigation',
  },
} as const;
