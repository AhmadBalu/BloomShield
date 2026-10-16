import Link from "next/link";

/* Surface: Decide / Learn. One idea per section, evidence over adjectives.
   Deliberately free of internals: no feature lists, no thresholds, no label
   definitions. What is shown is what we measured and what we ran it on. */

const STEPS = [
  { n: "01", t: "Read the water", d: "The plant's own intake record is the input. Nothing is bought to start — we begin with the history the plant already logs." },
  { n: "02", t: "Learn its rhythm", d: "Every site has a seasonal baseline. We learn the baseline and flag when the water departs from it in the direction that precedes a bloom." },
  { n: "03", t: "Decide, don't just alert", d: "A cost–loss rule weighs an avoided production loss against the price of a false alarm, and returns one answer: act now, or wait." },
  { n: "04", t: "Record it", d: "What was seen, what was recommended, what happened. The audit trail finance and regulators ask for after an event." },
];

const MEASURED = [
  { v: "0.899", l: "AUC", s: "Blind holdout — 572 days the model never saw during training." },
  { v: "73.9%", l: "precision at 61.5% recall", s: "Same holdout, at the operating point the decision layer uses." },
  { v: "10 days", l: "median first warning", s: "Median lead ahead of the event on 10 of 10 majors (peak ≥35 µg/L) in the untouched test period; range 2–30 days." },
  { v: "68", l: "bloom episodes catalogued", s: "2013–2026 across four public shore stations — 51 of them major. This coast does this every year." },
];

const NEGATIVES = [
  "Satellite alone: replicated on Gulf water and scored no better than chance. Ocean colour is context and tracking — it never feeds the onset model.",
  "Crossing to a new site is not free: without local calibration, transfer precision drops to about 58%.",
  "Untested on Saudi water. We have zero measurements there, and we say so rather than extrapolate.",
];

const SOURCES = [
  ["Shore-station fluorometer records", "Public network, ~4-minute sampling, 13 years, land-side piers."],
  ["Ocean colour", "Sentinel-3A OLCI daily chlorophyll, land-masked before use."],
  ["Sea-surface temperature", "Satellite and reanalysis fields, keyless and gap-free."],
  ["Toxicity nowcast", "NOAA C-HARM Pseudo-nitzschia probability — the toxicity layer we consume, never predict."],
  ["Species and toxin counts", "Weekly microscope counts and domoic acid from a public coastal monitoring programme."],
];

export default function Home() {
  return (
    <div className="wrap land">
      <nav className="nav">
        <span className="wordmark serif">BloomShield</span>
        <span className="navlinks">
          <a href="#reach">What we reached</a>
          <a href="#how">How it works</a>
          <a href="#limits">Limits</a>
          <Link className="navcta" href="/Live">Live plant →</Link>
        </span>
      </nav>

      <header className="hero">
        <p className="eyebrow">Harmful algal bloom early warning · desalination intakes</p>
        <h1 className="serif">
          The bloom is already in the water.<br />
          Know days before it reaches the intake.
        </h1>
        <p className="lede">
          BloomShield is a <b>response-timing and production-loss decision layer</b> for seawater
          desalination. It reads the water the plant already measures, learns that site&apos;s own
          seasonal rhythm, and turns a bloom risk into one operational answer: act now, or wait.
        </p>
        <p className="scope">
          It does not forecast the bloom, does not sell hardware, and does not treat your water.
          The plant keeps every lever; we make the timing call.
        </p>
        <div className="ctas">
          <Link className="btn" href="/Live">Open the live plant panel</Link>
          <a className="btn ghost" href="#reach">See what we measured</a>
        </div>
        <p className="provenance">
          Every number below is either measured on a blind holdout of real records, or a documented
          negative. Nothing is projected, and nothing is priced in this page.
        </p>
      </header>

      <section id="how" className="section">
        <h2 className="serif">How it works</h2>
        <p className="sectionlede">
          Four steps, no new physics. The plant&apos;s existing record is the input; the output is a timing
          decision a shift supervisor can act on.
        </p>
        <ol className="steps">
          {STEPS.map((s) => (
            <li key={s.n}>
              <span className="stepn mono">{s.n}</span>
              <h3>{s.t}</h3>
              <p>{s.d}</p>
            </li>
          ))}
        </ol>

        <div className="flow">
          <span className="chip">intake record</span>
          <i>→</i>
          <span className="chip">seasonal baseline</span>
          <i>→</i>
          <span className="chip">risk</span>
          <i>→</i>
          <span className="chip strong">decision</span>
          <i>→</i>
          <span className="chip">operator</span>
        </div>
      </section>

      <section id="reach" className="section">
        <h2 className="serif">What we reached</h2>
        <p className="sectionlede">
          Measured on 13 years of public real-world records, with the final test period held out
          completely — no tuning against it, no second look.
        </p>
        <div className="metrics">
          {MEASURED.map((m) => (
            <div className="metric" key={m.l}>
              <span className="metricv">{m.v}</span>
              <span className="metricl">{m.l}</span>
              <span className="metrics">{m.s}</span>
            </div>
          ))}
        </div>

        <div className="honest">
          <h3 className="honesthead">And the parts that did not work</h3>
          <ul>
            {NEGATIVES.map((n) => <li key={n}>{n}</li>)}
          </ul>
          <p className="small">
            We publish our negatives because a warning system is only worth trusting if its
            failures are on the record too.
          </p>
        </div>
      </section>

      <section className="section">
        <h2 className="serif">What it runs on</h2>
        <p className="sectionlede">
          Free and public data, plus the plant&apos;s own records. No purchase is required to run the
          version that produced the numbers above.
        </p>
        <ul className="sources">
          {SOURCES.map(([t, d]) => (
            <li key={t}>
              <span className="srct">{t}</span>
              <span className="srcd">{d}</span>
            </li>
          ))}
        </ul>
        <p className="small" style={{ marginTop: 14 }}>
          One sensor changes the accuracy materially — a fluorometer at the intake itself, because it
          measures the plant&apos;s own water instead of the water 35 km up the coast. That is the plant&apos;s
          capital decision, and the free audit tells us whether it is needed.
        </p>
      </section>

      <section id="limits" className="section">
        <h2 className="serif">What this is not</h2>
        <ul className="limits">
          <li><b>Not a control system.</b> It recommends. There is no write path anywhere in it.</li>
          <li><b>Not a toxin detector.</b> Chlorophyll measures biomass, not toxicity; toxicity is a separate, consumed signal.</li>
          <li><b>Not validated in the Gulf yet.</b> The method is portable; the numbers are not, until a site&apos;s own data exists.</li>
          <li><b>Not finished.</b> This is a research prototype with a working live panel, not a shipped product.</li>
        </ul>
      </section>

      <section className="ask">
        <div>
          <h2 className="serif">The ask is small and the first step is free</h2>
          <p>
            One plant, one dataset: 12–24 months of production, dosing, cleaning and turbidity records.
            We return a retrospective on what the last bloom actually cost that plant — free, under NDA,
            before anyone discusses a pilot.
          </p>
        </div>
        <Link className="btn" href="/Live">See the live panel first →</Link>
      </section>

      <footer className="foot">
        <b>BloomShield</b> — research prototype, Effat University, Jeddah.
        <br />
        Live data: SCCOOS/CALOOS shore stations · NOAA CoastWatch (Sentinel-3A OLCI, C-HARM) · open
        sea-surface temperature fields · public coastal cell-count monitoring.
        <br />
        Figures on this page are measured on a blind holdout of real records or reported as documented
        negatives. Method details are held back deliberately.
      </footer>
    </div>
  );
}
