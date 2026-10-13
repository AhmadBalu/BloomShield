/**
 * BloomShield — community photo reports + image taxon classifier.
 *
 * EVERY value in this file is SIMULATED. No classifier is trained, hosted or
 * running; no photo has been captured; no report has been received. This module
 * exists so the cockpit can demonstrate — honestly — how a phone photo from a
 * fisher, boat crew, intake operator or coastal resident would feed the
 * species-aware response selection.
 *
 * Why a photo at all: satellite chlorophyll gives a concentration but no
 * species; a buoy gives point chemistry but no area; the SPECIES is what decides
 * which pretreatment response is correct (IOC/UNESCO–IDA Guide No. 78, Ch.9).
 * A photo is cheap, area-wide and taxon-level, and it puts the coastal community
 * in the loop.
 *
 * Claim discipline (matches the rest of the project):
 *   · A taxon call is a NON-LABORATORY call. It is not a cell count, not a
 *     species confirmation, and it does not replace the plant's toxin monitoring.
 *   · Classifier confidence below is a SELF-REPORTED MODEL OUTPUT — never a
 *     measured or calibrated accuracy figure. We hold no accuracy figure.
 *   · Where the classifier is not confident, the report resolves to UNCERTAIN
 *     and the recommendation is to sample — the UI must not invent an answer.
 */

import type { ResponseKey } from "@/data/bloomshield";

export type ReportLevel = "bloom" | "no_bloom" | "uncertain";

export interface ClassCandidate {
  label: string;
  /** Self-reported model score 0–1. NOT an accuracy figure. */
  score: number;
}

export interface PhotoReport {
  id: string;
  /** Short label for the report switcher. */
  short: string;
  /** Who sent it, in plain terms. */
  reporter: string;
  /** Where it came from, in plain terms. */
  location: string;
  /** Approximate distance from the intake, km. Simulated. */
  distanceKm: number;
  /** Simulated capture timestamp (ISO, UTC). Fixed — never Date.now(). */
  capturedIso: string;
  /** Human freshness tag, pre-computed. Simulated. */
  freshness: string;
  /** Caption shown on the photo tile, as if quoted from the reporter. */
  caption: string;
  /** What the classifier reports as visible in the image. Simulated. */
  visible: string;
  /** The returned taxon call, in plain language. */
  callLabel: string;
  /** Latin / group name where useful; empty string if none. */
  callGroup: string;
  /** One-line plain description of the taxon's behaviour at the intake. */
  taxonTrait: string;
  /** Self-reported classifier score 0–1 for the winning class. */
  confidence: number;
  /** Top classes the classifier weighed — lets ambiguity be shown, not hidden. */
  candidates: ClassCandidate[];
  /** True when no class clears the call threshold — render as ambiguous. */
  ambiguous: boolean;
  level: ReportLevel;
  /**
   * The response the taxon selects, or null when no response change is
   * warranted. Maps onto the five industry-standard responses in
   * `@/data/bloomshield` (the response menu).
   */
  recommended: ResponseKey | null;
  /** Plain-language reason the taxon maps to that response. */
  responseNote: string;
  /** A second, evidence-supported option, where one exists. */
  alternativeNote?: string;
  /** Taxon-specific caution (toxin formation, freshwater origin, etc.). */
  caution?: string;
}

/** Class score below which the classifier returns no confident call. */
export const CALL_THRESHOLD = 0.6;

/**
 * The four example community reports — SIMULATED.
 * One per branch the classifier must resolve: a buoyant dinoflagellate, a
 * diatom, a cyanobacterium, and an ambiguous / no-confident-call frame.
 */
export const PHOTO_REPORTS: PhotoReport[] = [
  {
    id: "dinoflagellate",
    short: "Buoyant dinoflagellate",
    reporter: "Fishing boat crew",
    location: "2 km offshore · Intake A approach",
    distanceKm: 2,
    capturedIso: "2026-09-13T06:42:00.000Z",
    freshness: "received 14 min ago",
    caption: "“reported from a fishing boat, 2 km offshore”",
    visible:
      "Streaky rust-brown discolouration with a thin surface slick, drifting with the current.",
    callLabel: "Buoyant dinoflagellate",
    callGroup: "Cochlodinium / Noctiluca-type",
    taxonTrait:
      "Floats and congregates in surface slicks — the cells concentrate where a skimmer or flotation stage can reach them.",
    confidence: 0.78,
    candidates: [
      { label: "Buoyant dinoflagellate", score: 0.78 },
      { label: "Diatom-type", score: 0.12 },
      { label: "No bloom", score: 0.1 },
    ],
    ambiguous: false,
    level: "bloom",
    recommended: "capture",
    responseNote:
      "Buoyant cells are exactly what dissolved air flotation is for — a gentle coagulation + DAF stage lifts the slick and the cells off, with low shear so the cells are not burst. This is the classic separation for a heavy algal bloom (Guide No. 78, Ch.9 §9.11).",
    alternativeNote:
      "If the column is stratified, a depth-selective draw that avoids the surface slick is an equally lysis-free first option.",
    caution:
      "Buoyant dinoflagellates can co-occur with toxin-forming species. This call does not quantify toxin — the plant's toxin monitoring is unaffected and continues.",
  },
  {
    id: "diatom",
    short: "Diatom (non-buoyant)",
    reporter: "Coastal resident",
    location: "Shoreline · ~6 km from Intake A",
    distanceKm: 6,
    capturedIso: "2026-09-13T07:05:00.000Z",
    freshness: "received 51 min ago",
    caption: "“water looks green-brown all the way in, no scum on top”",
    visible:
      "Uniform green-brown tint with no surface slick and no paint-like film — the discolouration is column-wide, not a surface layer.",
    callLabel: "Diatom-type (non-buoyant)",
    callGroup: "Diatom",
    taxonTrait:
      "Dense, non-buoyant cells distributed through the column rather than floating — they settle and filter, so flotation and depth-bias help less.",
    confidence: 0.71,
    candidates: [
      { label: "Diatom-type (non-buoyant)", score: 0.71 },
      { label: "Buoyant dinoflagellate", score: 0.14 },
      { label: "No bloom", score: 0.15 },
    ],
    ambiguous: false,
    level: "bloom",
    recommended: "media",
    responseNote:
      "Dense, non-buoyant cells are handled best by coagulation + granular media filtration — the routine workhorse already fitted at most SWRO plants. Because the cells do not float, flotation gains little and a fixed depth-selective draw has limited value (Guide No. 78, Ch.9 §9.6).",
    alternativeNote:
      "Coagulation + DAF remains a valid bulk-removal stage, but it relies on buoyancy the diatom cells do not naturally have; a two-stage media train gives the better removal here.",
    caution:
      "Diatoms can release dissolved organic matter on ageing or lysis; keep shear low through any pump or membrane stage.",
  },
  {
    id: "cyanobacteria",
    short: "Cyanobacteria",
    reporter: "Intake operator",
    location: "Intake forebay / channel",
    distanceKm: 0,
    capturedIso: "2026-09-13T07:22:00.000Z",
    freshness: "received 38 min ago",
    caption: "“bright blue-green scum on the forebay, like spilled paint”",
    visible:
      "Bright blue-green scum forming a paint-like surface film — characteristic of cyanobacteria, not the rust-brown of a marine dinoflagellate.",
    callLabel: "Cyanobacteria",
    callGroup: "Brackish / freshwater-type",
    taxonTrait:
      "Cyanobacteria favour brackish or fresh water; at a fully marine SWRO intake their presence usually signals a freshwater or estuarine influence rather than an open-sea bloom.",
    confidence: 0.64,
    candidates: [
      { label: "Cyanobacteria", score: 0.64 },
      { label: "Buoyant dinoflagellate", score: 0.22 },
      { label: "No bloom", score: 0.14 },
    ],
    ambiguous: false,
    level: "bloom",
    recommended: "polish",
    responseNote:
      "Cyanobacteria give inconsistent flotation, so DAF is a poor bet; coagulation + ultrafiltration is the more reliable barrier. Confirm the source — a brackish or freshwater intrusion into a marine intake is itself worth knowing about (Guide No. 78, Ch.9).",
    alternativeNote:
      "A controlled throttle may be warranted if the scum is dense at the forebay, with the production trade-off priced explicitly.",
    caution:
      "Cyanobacteria can form cyanotoxins. This is a photo call, not a toxin measurement — the plant's toxin monitoring governs and is not replaced by this report.",
  },
  {
    id: "ambiguous",
    short: "No confident call",
    reporter: "Fisher, unverified",
    location: "Intake A approach · position approximate",
    distanceKm: 4,
    capturedIso: "2026-09-13T07:40:00.000Z",
    freshness: "received 26 min ago",
    caption: "“not sure if this is algae or just the light / mud”",
    visible:
      "Grey, cloudy water — consistent with a sediment plume, a glint or atmospheric haze as much as with a bloom. No characteristic discolouration and no surface slick.",
    callLabel: "No confident call — ambiguous",
    callGroup: "",
    taxonTrait:
      "The image does not carry enough of a taxon signature for the classifier to resolve it; it stays ambiguous rather than guessing.",
    confidence: 0.41,
    candidates: [
      { label: "Diatom-type (non-buoyant)", score: 0.41 },
      { label: "No bloom (sediment / glint)", score: 0.36 },
      { label: "Buoyant dinoflagellate", score: 0.23 },
    ],
    ambiguous: true,
    level: "uncertain",
    recommended: null,
    responseNote:
      "No class clears the call threshold, so no response change is proposed. The honest next step is to confirm by sampling — a second photo with the sun behind the reporter, or a water sample — before any intake response is altered.",
    alternativeNote:
      "Treat as a monitoring signal only: raise surrogate sampling and ask the reporter to re-send, rather than acting on an unresolved frame.",
    caution:
      "An unresolved frame is not a “no bloom” result. It is uncertainty, and the UI must keep it that way.",
  },
];

/** Panel-level disclaimers — the honesty requirements, in one place. */
export const PHOTO_PROPOSAL_NOTE =
  "Design proposal — not deployed. No classifier is trained, hosted or running in this demo, and no photo has been received; every report below is simulated.";

export const PHOTO_NOT_LAB_CONFIRMATION =
  "A photo taxon call is not a laboratory confirmation: it gives a likely group, not a cell count or a verified species. It does not replace the plant's toxin monitoring, which continues regardless.";

export const PHOTO_CONFIDENCE_LABEL = "Classifier confidence";
export const PHOTO_CONFIDENCE_SUBLABEL =
  "self-reported model output, not a calibrated accuracy figure";
