"use client";
import {
  BookOpen,
  CheckCircle,
  Flask,
  Lightbulb,
  Warning,
  XCircle,
} from "@phosphor-icons/react";
import { SourceBadge } from "./ui";

type Grade = "A" | "B" | "C" | "D" | "X";

const PROVEN: { claim: string; source: string; grade: Grade }[] = [
  {
    claim: "TEP — not algal cells alone — is a primary RO membrane biofoulant",
    source: "Meng et al. 2020 · Water Research 181:115930",
    grade: "A",
  },
  {
    claim:
      "Full-scale pretreatment removes ~90% of chlorophyll/SDI but only ~30% of TEP",
    source: "Full-scale 300,000 m³/d SWRO plant (peer-reviewed)",
    grade: "A",
  },
  {
    claim: "TEP in RO feed tracks flux decline in a Red Sea SWRO pilot",
    source: "Li et al. 2016 · Desalination 383 (KAUST)",
    grade: "A",
  },
  {
    claim: "DAF is the standard separation for algal-laden water; Ghallilah (RAK) was designed with DAF for red tides",
    source: "WaterWorld/Aquatech · Desal. Water Treat. 245 (2022) 45",
    grade: "A",
  },
  {
    claim:
      "UF as bloom-mode pretreatment needed in-line coagulation; buffer-tank dosing was unstable at 1–4 mg Fe/L",
    source: "Evides Oosterschelde, three-year UF campaign",
    grade: "B",
  },
  {
    claim:
      "2021 Shuqaiq (Saudi Red Sea): the entire RO production system was suspended — ~28% of daily production lost, cause recorded as pretreatment clogging",
    source: "Desal. Water Treat. 252 (2022)",
    grade: "A",
  },
  {
    claim:
      "2008–09 Arabian Gulf: desalination plants shut for weeks–months; attributed to TEP and pretreatment clogging, not membrane death",
    source: "Richlen et al. 2010 · Li et al. 2016, Desalination 383 (KAUST)",
    grade: "A",
  },
];

const UNPROVEN: { claim: string; why: string }[] = [
  {
    claim: "That our response sequence lowers TEP/fouling load at plant scale",
    why: "Requires a pilot; the chemistry is strong, the field comparison is unmeasured.",
  },
  {
    claim: "A plant-level bloom-vs-cost time series from a Saudi or Gulf plant",
    why: "Does not exist publicly — this is the M1 data gate.",
  },
  {
    claim: "The site stratifies enough for depth selection to work",
    why: "In well-mixed shallow water the whole column is affected — depth selection is void there.",
  },
  {
    claim: "Any marine-HAB forecast accuracy figure",
    why: "We hold no verified figure; the paper v3 cited concerns a freshwater lake. We do not quote one.",
  },
  {
    claim: "That an operator will act on a fouling-cost number",
    why: "Falsified if 5+ conversations reject the premise — an active test, not an assumption.",
  },
];

const FORBIDDEN = [
  "“Zero TEP” — bloom water already carries dissolved TEP; we avoid adding it, nothing more",
  "“Membrane replacement will happen because of a bloom” — the best-documented event went the other way",
  "“TEP sensor” — direct online TEP measurement does not reliably exist; we use surrogates",
  "“0.4–0.8 mg Fe/L” — retracted in v4; the verified figure is 1–4 mg Fe/L, fixed by going in-line",
  "Any forecast-accuracy percentage, and any number we have not measured or graded",
];

/**
 * Evidence page.
 *
 * This is the discipline made visible. It exists so that the deck, the demo and
 * the team all hold the same line: what is proven, what is not, and what we are
 * therefore not allowed to claim.
 */
export function EvidencePanel() {
  return (
    <div className="evidence-page">
      <section className="evidence-intro">
        <div className="panel-heading">
          <div>
            <h2>
              <BookOpen size={19} weight="duotone" /> Evidence ledger
            </h2>
            <p>
              Every claim in this project is traced to a source and graded.
              Domain-expert judges punish over-claiming harder than they reward
              ambition — so this page is deliberately blunt.
            </p>
          </div>
          <SourceBadge status="DEMO" />
        </div>
        <div className="grade-legend">
          <span><b className="grade-a">A</b> peer-reviewed, replicated or independently monitored</span>
          <span><b className="grade-b">B</b> peer-reviewed single study or named institutional report</span>
          <span><b className="grade-c">C</b> vendor claim or first-principles estimate</span>
          <span><b className="grade-d">D</b> extrapolation — must be labelled</span>
          <span><b className="grade-x">X</b> no evidence exists</span>
        </div>
      </section>

      <section className="evidence-columns">
        <div className="evidence-col proven">
          <h3>
            <CheckCircle size={17} weight="fill" /> Proven
          </h3>
          <ul>
            {PROVEN.map((row) => (
              <li key={row.claim}>
                <div className="claim-row">
                  <span className={`grade grade-${row.grade.toLowerCase()}`}>
                    {row.grade}
                  </span>
                  <div>
                    <strong>{row.claim}</strong>
                    <small>{row.source}</small>
                  </div>
                </div>
              </li>
            ))}
          </ul>
        </div>

        <div className="evidence-col unproven">
          <h3>
            <Flask size={17} /> Not proven — and that is the point
          </h3>
          <ul>
            {UNPROVEN.map((row) => (
              <li key={row.claim}>
                <div className="claim-row">
                  <span className="grade grade-x">X</span>
                  <div>
                    <strong>{row.claim}</strong>
                    <small>{row.why}</small>
                  </div>
                </div>
              </li>
            ))}
          </ul>
          <div className="evidence-callout">
            <Lightbulb size={17} />
            <p>
              These gaps are answered by <b>one plant&rsquo;s data</b> plus a{" "}
              <b>field comparison</b> — far cheaper than any hardware pilot.
            </p>
          </div>
        </div>
      </section>

      <section className="evidence-forbidden">
        <h3>
          <XCircle size={17} weight="fill" /> Claims we are not allowed to make
        </h3>
        <ul>
          {FORBIDDEN.map((item) => (
            <li key={item}>
              <Warning size={14} /> {item}
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
