export type ResponseKey =
  | "conventional"
  | "intercept"
  | "capture"
  | "media"
  | "polish"
  | "pause";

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
  /** Basis for the modelled figures. Must name the citation anchor or say UNVERIFIED. */
  basis: string;
  naive?: boolean;
};

export const RESPONSES: MitigationResponse[] = [
  {
    key: "conventional",
    n: "00",
    name: "Conventional",
    tagline: "Kill the bloom",
    useWhen:
      "What many plants still default to under a bloom: dose an oxidant (chlorine, copper, ferrate) or cavitate the cells to kill the bloom.",
    does: "Killing the algae bursts the cells and releases their algal organic matter (AOM) — including the sticky transparent exopolymer particles (TEP) — straight into the feed. The IOC/UNESCO-IDA guide is explicit: chlorination destroys HAB cells, but 'broken cells will release AOM, causing downstream fouling', and 'the AOM is more important in terms of negative impacts than the intact cells, which are more easily removed during pretreatment' (IOC/IDA Guide No. 78, Ch.9 §9.11 p.307). It protects the intake while poisoning the membrane.",
    tepToMembrane: 88,
    uptime: 70,
    lysis: "High — by design",
    cost: "Low chemical · high membrane",
    basis:
      "Oxidative lysis converts cells to dissolved AOM; the AOM is the dominant downstream foulant (Guide §9.11). Modelled TEP-to-membrane figure is a projection, not measured.",
    naive: true,
  },
  {
    key: "intercept",
    n: "01",
    name: "Intercept",
    tagline: "Subsurface intake + depth-selective draw",
    useWhen:
      "A clean withdrawal point exists — a well, beach-well or seabed gallery (strong form), or a clean depth above/below the bloom (weak form).",
    does: "Lead with the documented strong form: a subsurface intake — well, beach-well or seabed gallery — acts as engineered pretreatment. It removes nearly all algae and >90% of bacteria, lowers SDI by 75–90% and virtually eliminates the sticky biopolymers that cause organic membrane biofouling (Missimer et al. 2013, Desalination 322:37-51); the guide concludes that most subsurface intakes 'would allow a SWRO plant to operate continuously during a bloom without interruption' (Ch.6 §6.6 p.199). Depth-selective draw is the weak form and has a hard limit: in well-mixed water it is void, and motile or diel-migrating species move through the water column, so a fixed deep intake is not a guarantee.",
    tepToMembrane: 12,
    uptime: 96,
    lysis: "None",
    cost: "Low opex · well capex",
    basis:
      "Subsurface intake removes nearly all algae and SDI −75–90% (Missimer et al. 2013, Desalination 322:37-51). Depth-selective draw is the weak form and is void in mixed water. Modelled TEP-to-membrane figure is a projection.",
  },
  {
    key: "capture",
    n: "02",
    name: "Capture",
    tagline: "Gentle coagulation + DAF",
    useWhen:
      "The bloom must be drawn in and cells plus particulate TEP need removing — the classic case for a heavy bloom.",
    does: "Low-dose Fe/Al coagulation with dissolved air flotation. DAF 'is a good choice for cell removal in areas likely to experience heavy algal blooms, as it lifts and removes cells from the seawater in a relatively gentle manner' (Ch.9 §9.11 p.307), and coagulation removes AOM better than the alternatives. Be honest about seawater, though: practical algal removal in seawater DAF is 40–50% and 'can be as low as 40%', versus 90–99% in freshwater; up to 99% is reachable only with optimised coagulation-flocculation, and full-scale seawater experience is 'very limited' (Ch.9 §9.5.4/§9.5.6 pp.277-278).",
    tepToMembrane: 34,
    uptime: 92,
    lysis: "Low — controlled",
    cost: "Medium · chemicals + DAF",
    basis:
      "Seawater DAF 40-50% cell removal typical, up to 99% optimised (IOC/IDA Guide No.78 Ch.9 §9.5.4,§9.5.6). Remaining TEP reaching membrane is a MODELLED projection, not measured.",
  },
  {
    key: "media",
    n: "03",
    name: "Media Filter",
    tagline: "Coagulation + granular media filtration",
    useWhen:
      "You want the workhorse: standard coagulation and filtration already fitted at most SWRO plants, tuned for a bloom.",
    does: "Coagulation plus granular media filtration (GMF) is 'the most commonly used source water pretreatment process for SWRO desalination plants today' (Ch.9 §9.6.1). Algal removal spans 20–90%+ depending on species and size; TOC removal is 20–30% for a single-stage dual-media filter and 40–60% with a deep two-stage system, where the first (coarse) stage removes 60–80% of total solids and the second stage >99%. It is robust but blunter on cells than a membrane barrier: dual media removes ~74% of algae where UF reaches 99%+ (Gustalli et al. 2013) (Ch.9 §9.6.1/§9.6.6).",
    tepToMembrane: 28,
    uptime: 91,
    lysis: "Low — controlled",
    cost: "Low · coagulant + filters",
    basis:
      "GMF algal removal 20-90%+, TOC 20-30% single-stage / 40-60% two-stage (Guide §9.6). Modelled TEP is a projection.",
  },
  {
    key: "polish",
    n: "04",
    name: "Polish",
    tagline: "Coagulation + UF/MF",
    useWhen:
      "A fine dissolved/colloidal residue is left after capture, or ultrafiltration is already the plant's pretreatment.",
    does: "Coagulation plus ultrafiltration/microfiltration removes >99% of HAB cells and is stabilised by coagulation at 0.5–1.5 mg Fe/L (Ch.9 §9.8.5 p.296). It is not lysis-free by nature: shear and pressure can damage cells and release AOM, and very large cells such as Noctiluca can plug UF fibres. To strip algal biopolymers by more than 80% needs 5–10 mg Fe/L, with the extra cost and sludge complexity that brings. Seawater reference case: a severe bloom made UF non-sustainable even at reduced flux and recovery until in-line coagulation at 0.5 mg/L Fe3+ was switched on, which stabilised permeability (Neumann et al., IDRA World Congress 2024, Abu Dhabi).",
    tepToMembrane: 14,
    uptime: 88,
    lysis: "Low — but shear-sensitive",
    cost: "Medium · membrane + backwash",
    basis:
      "UF >99% cell removal, 0.5-1.5 mg Fe/L (Guide §9.8.5); 70-90% COD removal in the Jamnagar DAF+GMF+UF pilot (IDRA WC2024). Modelled TEP is a projection.",
  },
  {
    key: "pause",
    n: "05",
    name: "Throttle",
    tagline: "Sealed / throttled intake",
    useWhen:
      "Extreme bloom — no safe draw point and no viable separation left.",
    does: "Containment, not treatment: throttle or stop the intake, and crucially suspend chlorination-dechlorination. Add a non-oxidizing biocide to the RO (e.g. DBNPA) instead of an oxidant, then CIP after the event — alkaline pH 12 for biofilm, ~2% citric acid for iron (Ch.9 §9.10.6/§9.10.7 pp.306-307). Lowering flux and recovery gives only minor benefit; optimising pretreatment is the better lever. The headline cost is production: in the 2021 Shuqaiq (Red Sea) event the entire RO production system was suspended, at ~28% of total daily production lost.",
    tepToMembrane: 0,
    uptime: 30,
    lysis: "N/A",
    cost: "High · lost production",
    basis:
      "Pause is a modelled production-tradeoff decision, not a removal figure. Shutdown scale anchored to Shuqaiq 2021 (~28% of daily production lost, Desal. Water Treat. 252 (2022)) and the 2008–09 Arabian Gulf shutdowns (Richlen et al. 2010).",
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
    source: "Full-scale 300,000 m³/d SWRO plant (peer-reviewed)",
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
    grade: "A",
    claim: "2021 Shuqaiq (Saudi Red Sea): the entire RO production system was suspended — ~28% of daily production lost, cause recorded as pretreatment clogging",
    source: "Desal. Water Treat. 252 (2022)",
  },
  {
    grade: "A/B",
    claim: "2008–09 Arabian Gulf: desalination plants shut for weeks–months; the shutdowns are attributed to TEP and pretreatment clogging, not membrane death",
    source: "Richlen et al. 2010 · Li et al. 2016, Desalination 383 (KAUST)",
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
