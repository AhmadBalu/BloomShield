import { readFileSync, writeFileSync, unlinkSync } from "node:fs";
const path = "public/maps/natural-earth-source.json";
const source = JSON.parse(readFileSync(path, "utf8"));
const keep = new Set(["United Arab Emirates", "Oman", "Iran", "Saudi Arabia"]);
const features = source.features
  .filter((f) => keep.has(f.properties.ADMIN))
  .map((f) => ({
    type: "Feature",
    properties: { name: f.properties.ADMIN },
    geometry: f.geometry,
  }));
if (features.length !== 4)
  throw new Error("Expected four regional country geometries");
writeFileSync(
  "public/maps/gulf-coast.geojson",
  JSON.stringify({ type: "FeatureCollection", features }),
);
unlinkSync(path);
console.log("Bundled four Natural Earth land geometries.");
