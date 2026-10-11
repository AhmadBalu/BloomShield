export type ResponseKey = "conventional" | "intercept" | "capture" | "polish" | "pause";

export type MitigationResponse = {
  key: ResponseKey;
  n: string;
  name: string;
  tagline: string;
  useWhen: string;
  does: string;
  /** Percent of TEP load that reaches the RO membrane, 0–100 (modelled, SIMULATED). */
  tepToMembrane: number;
  /** Relative production uptime retained, 0–100 (modelled, SIMULATED). */
  uptime: number;
  lysis: string;
  cost: string;
  naive?: boolean;
};

export const RESPONSES: MitigationResponse[] = [
  {
    key: "conventional",
    n: "00",
    name: "Conventional",
    tagline: "Kill the bloom",
    useWhen: "What most plants do today: dose an oxidant or cavitate the cells.",
    does: "Killing the algae bursts the cells and releases their transparent exopolymer particles (TEP) straight into the feed — protecting the intake, poisoning the membrane.",
    tepToMembrane: 88,
    uptime: 70,
    lysis: "High — by design",
    cost: "Low chemical · high membrane",
    naive: true,
  },
  {
    key: "intercept",
    n: "01",
    name: "Intercept",
    tagline: "Depth-selective intake",
    useWhen: "The bloom is stratified — a clean layer exists above or below it.",
    does: "Draw only from the clean depth. The bloom never enters the plant, so nothing is dosed and nothing is lysed. Void in well-mixed water — say so.",
    tepToMembrane: 18,
    uptime: 96,
    lysis: "None",
    cost: "Low · valve + control",
  },
  {
    key: "capture",
    n: "02",
    name: "Capture",
    tagline: "Gentle coagulation + DAF",
    useWhen: "The bloom must be drawn in, and cells + particulate TEP need removing.",
    does: "Low-dose Fe/Al at the plant's own design range, low shear, no oxidant. Cells float out intact; particulate TEP goes with them. DAF is the proven separation for algal water.",
    tepToMembrane: 32,
    uptime: 92,
    lysis: "Low — controlled",
    cost: "Medium · chemicals + DAF",
  },
  {
    key: "polish",
    n: "03",
    name: "Polish",
    tagline: "UF + in-line coagulation",
    useWhen: "Dissolved / colloidal TEP is the residual foulant after capture.",
    does: "UF with in-line coagulation captures the residual fraction DAF misses — conventional pretreatment is measured removing ~90% of chlorophyll/SDI but only ~30% of TEP. Dose ranges come from the plant, not from us.",
    tepToMembrane: 12,
    uptime: 88,
    lysis: "Low",
    cost: "Medium · membrane + backwash",
  },
  {
    key: "pause",
    n: "04",
    name: "Throttle",
    tagline: "Sealed / throttled intake",
    useWhen: "Extreme bloom — no safe draw depth and no viable separation.",
    does: "Stop or throttle the intake until the bloom passes. Certain protection, at a production cost — and production is the headline cost, so we model the trade-off explicitly.",
    tepToMembrane: 0,
    uptime: 30,
    lysis: "N/A",
    cost: "High · lost production",
  },
];

export type ScenarioKey = "calm" | "watch" | "warning" | "critical";

export const SCENARIOS: {
  key: ScenarioKey;
  label: string;
  risk: number;
  note: string;
  recommended: ResponseKey;
}[] = [
  {
    key: "calm",
    label: "Calm",
    risk: 12,
    note: "No bloom signal. Clean column; normal operations.",
    recommended: "intercept",
  },
  {
    key: "watch",
    label: "Watch",
    risk: 42,
    note: "Satellite anomaly + rising chlorophyll. Pre-position now — response latency is the cost driver.",
    recommended: "intercept",
  },
  {
    key: "warning",
    label: "Warning",
    risk: 68,
    note: "Bloom confirmed offshore, drifting toward the intake.",
    recommended: "capture",
  },
  {
    key: "critical",
    label: "Critical",
    risk: 91,
    note: "Dense bloom at the intake. High TEP load in the feed; pretreatment is the constraint.",
    recommended: "polish",
  },
];

/* ------------------------------------------------------------------ evidence */

export const PROVEN = [
  {
    grade: "A",
    claim: "TEP — not algal cells alone — is a primary RO membrane biofoulant",
    source: "Meng et al. 2020 · Water Research 181:115930",
  },
  {
    grade: "A",
    claim:
      "Full-scale pretreatment removes ~90% of chlorophyll/SDI but only ~30% of TEP — the gap we manage",
    source: "Adom plant, Ashkelon, 300,000 m³/d",
  },
  {
    grade: "A",
    claim: "TEP in RO feed tracks flux decline in a Red Sea SWRO pilot",
    source: "Li et al. 2016 · Desalination 383 (KAUST)",
  },
  {
    grade: "A",
    claim: "DAF is the standard separation for algal-laden water; Ghallilah (RAK) was designed with DAF for red tides",
    source: "WaterWorld/Aquatech · Desal. Water Treat. 245 (2022) 45",
  },
  {
    grade: "B",
    claim: "UF as bloom-mode pretreatment needed in-line coagulation; buffer-tank dosing was unstable at 1–4 mg Fe/L",
    source: "Evides Oosterschelde, three-year UF campaign",
  },
  {
    grade: "B",
    claim: "Sept 2026: 5 of 6 Israeli coastal SWRO plants shut down; the six supply >60% of national drinking water",
    source: "CNN / BBC, Sep 2026",
  },
  {
    grade: "B",
    claim: "The ~$15M replacement-membrane stockpile went unused — the feared deterioration was not observed",
    source: "Calcalist, Oct 2026",
  },
];

export const UNPROVEN = [
  "That our response sequence actually lowers TEP/fouling load at plant scale — needs a pilot",
  "A plant-level bloom-vs-cost time series from a Saudi or Gulf plant (the M1 data gate)",
  "That depth selection works at a given site — it needs a stratified column, and mixed water voids it",
  "Marine-HAB forecast skill: we hold no verified accuracy figure and do not quote one",
  "That any operator will act on a fouling-cost number (falsified by 5+ conversations rejecting it)",
];

export const FORBIDDEN = [
  "“Zero TEP” — bloom water already carries dissolved TEP; we avoid adding it, nothing more",
  "“Membrane replacement will happen because of a bloom” — the best-documented event went the other way",
  "“TEP sensor” — direct online TEP measurement does not reliably exist; we use surrogates",
  "“0.4–0.8 mg Fe/L” — retracted in v4; the verified figure is 1–4 mg Fe/L buffer-tank dosing, fixed by going in-line",
  "Any forecast-accuracy percentage, and any number we have not measured or graded",
];

/* ------------------------------------------------------------------ v4: the number */

export type FciTerm = {
  name: string;
  sar: number;
  share: number;
  confidence: "High" | "Medium" | "Low";
  basis: string;
};

/** FCI worked example — SIMULATED. Inputs are literature defaults, not a real plant. */
export const FCI_EXAMPLE = {
  plant: "100,000 m³/d reference plant",
  event: "10-day moderate bloom event",
  alpha: 0.8,
  terms: [
    {
      name: "Production loss",
      sar: 375000,
      share: 0.42,
      confidence: "High",
      basis: "6 days at 25% capacity reduction × 2.5 SAR/m³",
    },
    {
      name: "Extra coagulant",
      sar: 15000,
      share: 0.02,
      confidence: "High",
      basis: "10 mg/L extra over 10 days",
    },
    {
      name: "Extra other chemicals",
      sar: 5000,
      share: 0.01,
      confidence: "High",
      basis: "plant log assumption",
    },
    {
      name: "CIP events",
      sar: 307500,
      share: 0.34,
      confidence: "Medium",
      basis: "3 extra CIPs × (chemicals + 6 h offline)",
    },
    {
      name: "Energy penalty",
      sar: 18900,
      share: 0.02,
      confidence: "Medium",
      basis: "+3% specific energy over 10 days",
    },
    {
      name: "Membrane amortisation",
      sar: 175781,
      share: 0.2,
      confidence: "Low",
      basis: "3 CIPs × 1.25% of element-set value — weakest assumption",
    },
  ] as FciTerm[],
  total: 897181,
  range: [640000, 1280000] as [number, number],
  counterfactual: 281894,
};

/* ------------------------------------------------------------------ v4: the controller */

export const CONTROLLER_STATES = [
  {
    key: "idle",
    name: "IDLE",
    trigger: "L = 0",
    posture: "Baseline operation",
    detail: "No bloom signal. Nothing changes.",
  },
  {
    key: "monitor",
    name: "MONITOR",
    trigger: "L < 0.5",
    posture: "Verify the signal",
    detail: "Satellite anomaly without plant confirmation — increase surrogate sampling, confirm with the plant's own observations.",
  },
  {
    key: "watch",
    name: "WATCH",
    trigger: "0.5 ≤ L < 1.5",
    posture: "Pre-position",
    detail: "Confirm stratification; prepare coagulant; bias the draw depth if a clean layer exists. This is the state that removes response latency.",
  },
  {
    key: "warning",
    name: "WARNING",
    trigger: "1.5 ≤ L < 2.5",
    posture: "Capture",
    detail: "Gentle coagulation + DAF, low shear, oxidant flat. Cells and particulate TEP out.",
  },
  {
    key: "critical",
    name: "CRITICAL",
    trigger: "L ≥ 2.5",
    posture: "Capture + polish",
    detail: "Add UF with in-line coagulation; consider controlled throttle. Coagulant stays inside the plant's design range.",
  },
  {
    key: "throttle",
    name: "THROTTLE",
    trigger: "limits breached",
    posture: "Protect quality",
    detail: "Reduce or pause intake; the FCI panel prices the production loss against the risk of breakthrough.",
  },
];

/* ------------------------------------------------------------------ v4: corrections */

export const CORRECTIONS = [
  {
    claim:
      "v3 pitched membrane replacement as the flagship cost.",
    correction:
      "Demoted. In the best-documented 2026 event the feared membrane deterioration never materialised — the loss was uptime, chemicals and pretreatment overload.",
  },
  {
    claim: "v3 cited a 0.4–0.8 mg Fe/L coagulation dose.",
    correction:
      "Retracted. The verified Evides figure is unstable buffer-tank dosing at 1–4 mg Fe/L, fixed by moving coagulation in-line.",
  },
  {
    claim: "v3 quoted a 45–60% forecast skill figure.",
    correction:
      "Retracted — the number is not in the cited paper, which concerns a freshwater lake. We now state forecast skill qualitatively and sell the cost layer instead.",
  },
];
