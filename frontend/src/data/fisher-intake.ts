/**
 * BloomShield — fisher intake channel (community photo reporting from boats).
 *
 * EVERY value in this file is SIMULATED. No fisher is enrolled in anything, no
 * app has been published, no channel is connected, and no report has ever been
 * received. This module exists so the cockpit can show — honestly — how a photo
 * taken by a fishing crew would travel from a boat to an intake decision, and
 * what such a report is and is not allowed to change.
 *
 * THE HONEST SPLIT THIS MODULE ENCODES (evidence in FISHER_REPORTING_PRIOR_ART.md):
 *   · Fishers are demonstrably good at WHERE and WHEN. Fishers' local ecological
 *     knowledge identified ciguatera hotspots that carried 35-fold more
 *     toxin-producing dinoflagellates than the areas they called cold (Puerto
 *     Rico, 21 commercial fishers) — a validated spatial signal.
 *   · Fishers are NOT validated at WHAT. Nobody has published a taxon-level
 *     accuracy figure for uncontrolled field photographs taken by fishers. The
 *     UK's own citizen-science programme has to warn users that duckweed and
 *     filamentous algae are routinely mistaken for cyanobacteria.
 *   So: the fisher supplies position + time + a photograph. The classifier
 *     supplies a PROVISIONAL taxon call. The plant supplies the confirmation.
 *     Nothing in this chain lets a photo alone change an irreversible action.
 *
 * CLAIM DISCIPLINE (same as the rest of the project):
 *   · The channel pattern is NOT ours and NOT novel — EPA bloomWatch, UKCEH
 *     Bloomin' Algae, CyanoTRACKER and Mote's CSIC app all do citizen photo
 *     reporting already. We claim no novelty for it.
 *   · Classifier confidence below is a SELF-REPORTED MODEL OUTPUT, never a
 *     measured accuracy figure. We hold no accuracy figure of our own.
 *   · No participation, coverage or response-rate number here is measured. They
 *     are modelled projections for a design that has never been deployed.
 */

/** The channel ladder. The fisher app (prototype in app/) is the primary rung;
 *  messaging apps and radio are fallbacks for crews who will not install anything. */
export interface FisherChannel {
  key: string;
  name: string;
  /** What the fisher actually does, in plain terms. */
  fisherAction: string;
  /** Why this rung exists — what it covers that the rung above cannot. */
  why: string;
  /** Honest limit of this rung. */
  limit: string;
  /** Modelled share of reports arriving by this rung. NOT measured. */
  modelledSharePct: number;
  /** True when this rung works with no mobile data at all. */
  offlineCapable: boolean;
}

/**
 * The channel ladder. Ordered from the richest rung to the last-resort rung.
 * Deliberately multi-rung: a single channel is a single point of failure, and
 * the whole value of a boat-borne sensor is that it works where the plant's own
 * instruments are not.
 */
export const FISHER_CHANNELS: FisherChannel[] = [
  {
    key: "app",
    name: "BloomShield fisher app (prototype)",
    fisherAction: "Open the app, take the photo, send — a receipt comes back instantly.",
    why: "The primary rung: the richest payload (photo + coarse position + sea state), an offline queue built in, and the crew sees the shared regional map in return.",
    limit: "A web prototype in the repo (app/) — no backend yet, nothing leaves the device; not published to any app store.",
    modelledSharePct: 45,
    offlineCapable: true,
  },
  {
    key: "telegram",
    name: "Telegram bot",
    fisherAction: "Send the photo to the bot's chat — same app the crew already uses.",
    why: "No install, no account to create, no app-store step. Lowest friction for a crew that will not adopt a new app.",
    limit: "Needs mobile data. Data coverage offshore is intermittent, so this is the primary rung, not the only one.",
    modelledSharePct: 25,
    offlineCapable: false,
  },
  {
    key: "whatsapp",
    name: "WhatsApp Business number",
    fisherAction: "Send the photo to the plant's public number.",
    why: "The default messaging app for boat crews in the Gulf; a photo and a location share in two taps.",
    limit: "Photo metadata (position, time) is stripped by the app, so the crew must confirm the position by hand.",
    modelledSharePct: 15,
    offlineCapable: false,
  },
  {
    key: "sms",
    name: "SMS / MMS fallback",
    fisherAction: "Text a short code with the position and an MMS photo.",
    why: "Works on the weakest signal and on non-smartphone handsets still in service on small boats.",
    limit: "Image quality is heavily compressed — a degraded photo weakens the classifier call, so it counts as a lower tier.",
    modelledSharePct: 8,
    offlineCapable: false,
  },
  {
    key: "offline",
    name: "Offline queue, uploaded on return",
    fisherAction: "Capture with the bot while out of signal; the report uploads when the boat regains data.",
    why: "Reports taken offshore at the moment of sighting are the most valuable and the least connectable. The queue protects them.",
    limit: "The report arrives hours late. Useful for the climatology and the next event, not for today's decision.",
    modelledSharePct: 5,
    offlineCapable: true,
  },
  {
    key: "vhf",
    name: "VHF radio to the shore station",
    fisherAction: "Call the harbour station on VHF; the station operator files the report with position and time.",
    why: "The rung that needs no mobile network at all — it is how fishing fleets already talk.",
    limit: "A voice report has no photo, so it can never carry a taxon call; it is a position-and-time signal only.",
    modelledSharePct: 2,
    offlineCapable: true,
  },
];

/** What a submitted report carries. Coarse position on purpose. */
export interface FisherSubmission {
  /** The simulated photograph's caption, as the crew would have written it. */
  caption: string;
  /** Coarse position, as it would be attached. */
  position: string;
  /** Coarse position precision note. */
  positionNote: string;
  /** Vessel token — a hash, not a name. */
  vesselToken: string;
  /** Local capture time. */
  capturedLocal: string;
  /** Sea state as the crew would describe it. */
  seaState: string;
  /** Free-text note — an annotation, never a datum. */
  note: string;
  /** Number of photos in the submission. */
  photoCount: number;
  /** Reported sighting extent, as the crew described it. */
  extent: string;
}

/** One simulated submission — the crew's side of the story. */
export const FISHER_SUBMISSION: FisherSubmission = {
  caption: "“brown streaks in the water off the port quarter, drifting in towards the intake”",
  position: "Coarse position · ~2 km offshore · Intake A approach",
  positionNote: "Rounded to ~1 km by design — a fine position is not needed and is data to protect.",
  vesselToken: "VSL-4F2A…9C (pseudonymous)",
  capturedLocal: "13 SEP 2026 · 06:42 local",
  seaState: "Slight sea, light chop, no swell",
  note: "“smell is normal, no fish kill visible”",
  photoCount: 3,
  extent: "Streaks ~200 m long, several parallel bands",
};

/** A stage in the report's journey from boat to intake decision. */
export interface PipelineStep {
  /** Offset from submission, in the crew's own words. */
  at: string;
  title: string;
  detail: string;
  /** What this stage is permitted to trigger. The honesty rule, per stage. */
  allowed: string;
  /** True when this stage needs a human on the plant side. */
  human: boolean;
}

/**
 * The pipeline. The `allowed` field is the load-bearing part: it is where the
 * design refuses to let a lone photo move anything irreversible.
 */
export const FISHER_PIPELINE: PipelineStep[] = [
  {
    at: "t+0",
    title: "Report received",
    detail:
      "Photo, coarse position, local time and vessel token land in the plant's intake queue. Nothing is acted on yet.",
    allowed: "Logged only. No response change.",
    human: false,
  },
  {
    at: "t+0:20",
    title: "Provenance stamped",
    detail:
      "The report is tagged UNVALIDATED FIELD PHOTO. That tag travels with it into every screen it reaches.",
    allowed: "Tag applied. No response change.",
    human: false,
  },
  {
    at: "t+2:00",
    title: "Classifier returns a provisional taxon call",
    detail:
      "The image classifier returns a taxon group and its own score. The score is carried through unmodified and is never read as a probability the bloom reaches the intake.",
    allowed: "Shown to the operator. Advisory only.",
    human: false,
  },
  {
    at: "t+5:00",
    title: "Corroboration gate",
    detail:
      "A single uncorroborated photo may only bias a cheap, reversible action. A second independent report, a satellite overpass or a buoy signal is what earns a stronger action.",
    allowed: "Cheap reversible bias at most. No throttle, no shutdown.",
    human: true,
  },
  {
    at: "t+15:00",
    title: "Decision layer applies the rule",
    detail:
      "The report updates the prior. The plant acts when the modelled probability clears the cost-loss threshold — and that threshold is a projection, not a measurement.",
    allowed: "Sequenced pretreatment response within the five standard options.",
    human: true,
  },
  {
    at: "t+15:05",
    title: "Regional bloom database",
    detail:
      "The screened report lands in the regional bloom-report database — one entry per coarse cell and day. This shared record, not any single plant's queue, is the asset.",
    allowed: "Stored and versioned. No response change.",
    human: false,
  },
  {
    at: "t+15:30",
    title: "Broadcast to every plant in the area",
    detail:
      "Corroborated anomalies are pushed to all desalination intakes in range — and back to the crews as the shared map. One report serves every intake; the shared map is part of what a fisher gets back.",
    allowed: "Advisory data to subscriber plants. Never a control signal — each plant's own decision layer and a human decide.",
    human: true,
  },
  {
    at: "t+?",
    title: "Plant confirmation closes the loop",
    detail:
      "The plant's own sample is the only thing that confirms a taxon. Until it lands, the report stays a provisional call and is labelled as one.",
    allowed: "Confirmed record. Feeds the next event's prior.",
    human: true,
  },
];

/** A rung on the verification ladder. */
export interface VerificationTier {
  key: string;
  label: string;
  name: string;
  /** What satisfies this tier. */
  evidence: string;
  /** What this tier may trigger. The permission, stated plainly. */
  mayTrigger: string;
  /** How many simulated reports sit at this tier. NOT measured. */
  modelledCount: number;
}

/**
 * The verification ladder. The permission column is the design's central
 * safety rule, and it is deliberately strict at the bottom.
 */
export const VERIFICATION_TIERS: VerificationTier[] = [
  {
    key: "t0",
    label: "T0",
    name: "Raw field photo",
    evidence: "One photo from one crew. Position and time as reported.",
    mayTrigger: "Logging and operator attention only. Cannot select a response.",
    modelledCount: 14,
  },
  {
    key: "t1",
    label: "T1",
    name: "Independently corroborated",
    evidence: "A second report from a different vessel, within a plausible drift distance and time.",
    mayTrigger: "May bias a cheap, reversible action — a sampling trigger or a depth-bias change.",
    modelledCount: 6,
  },
  {
    key: "t2",
    label: "T2",
    name: "Matched to an independent observation",
    evidence: "The report agrees with a satellite overpass or a buoy anomaly in the same window.",
    mayTrigger: "May feed the decision layer as one corroborated input among several.",
    modelledCount: 3,
  },
  {
    key: "t3",
    label: "T3",
    name: "Plant-confirmed",
    evidence: "The plant's own sample confirms the taxon or the toxin. This is the only confirmation.",
    mayTrigger: "Full weight. Closes the record and updates the next prior.",
    modelledCount: 1,
  },
];

/**
 * Participation and coverage — MODELLED PROJECTIONS for a design that has never
 * been deployed. NOT measured, NOT a participation rate, NOT a response rate.
 */
export const PARTICIPATION = {
  boatsInProgramme: 40,
  boatsNote: "Modelled: the active fleet working within ~15 km of the intake.",
  reportsPerMonth: 12,
  reportsNote: "Modelled steady-state: ~0.3 reports per boat per month. Unvalidated.",
  corroborationRatePct: 32,
  corroborationNote: "Modelled share reaching T1 or better. Unvalidated.",
  medianLatencyMin: 6,
  latencyNote: "Modelled boat-to-decision time. Depends on connectivity, not on the classifier.",
};

/** Panel-level honesty constants — kept in one place so they cannot drift. */
export const FISHER_PROPOSAL_NOTE =
  "Design proposal — not deployed. No fisher is enrolled, no app or bot is published, no channel is connected, and no report has been received. Every figure and every report on this panel is simulated.";

export const FISHER_LEK_SCOPE =
  "Fishers are validated at where and when, not at what. Fishers' local knowledge identified ciguatera hotspots carrying 35-fold more toxin-producing dinoflagellates than the areas they called cold (Puerto Rico, 21 commercial fishers) — a real spatial signal. No equivalent study validates taxon identification from a fisher's field photograph, and citizen-science programmes publicly warn that harmless duckweed and filamentous algae are routinely mistaken for cyanobacteria.";

export const FISHER_NOT_NOVEL =
  "The channel is not our idea. EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER and Mote's CSIC app already let the public report blooms by photo. What is not established is feeding such a report into a desalination intake's pretreatment decision — that integration is the only thing claimed here.";

export const FISHER_NO_ACCURACY_FIGURE =
  "We hold no accuracy figure for this classifier on fisher photographs. The confidence values shown are self-reported model outputs, not a calibrated accuracy. Until a pre-registered validation is run, no accuracy number may be quoted for this feature.";

export const FISHER_NOT_LAB_CONFIRMATION =
  "A photo taxon call is not a laboratory confirmation. It does not replace the plant's toxin monitoring, which continues regardless.";
