"use client";
import { ClockCountdown, Drop, Skull, WarningCircle } from "@phosphor-icons/react";

const POINTS = [
  {
    icon: <ClockCountdown size={22} weight="duotone" />,
    title: "Latency is the cost",
    body: "Blooms outrun the pretreatment train. In August 2021 a bloom suspended the entire Shuqaiq RO production system on Saudi Arabia's Red Sea coast — ~28% of daily production lost.",
  },
  {
    icon: <Drop size={22} weight="duotone" />,
    title: "TEP passes the pretreatment",
    body: "At full scale, conventional pretreatment removes ~90% of chlorophyll and SDI — and only ~30% of TEP, the polysaccharide that actually fouls RO membranes.",
  },
  {
    icon: <Skull size={22} weight="duotone" />,
    title: "Killing makes it worse",
    body: "Oxidants and cavitation lyse cells and release more AOM — the industry's own guide states the released AOM matters more than the intact cells. We never select an oxidant.",
  },
  {
    icon: <WarningCircle size={22} weight="duotone" />,
    title: "The record is thin",
    body: "Plants improvise under pressure and keep no comparable bloom-cost record. Nobody sells the number that would tell them what the next one is about to cost.",
  },
];

export function Problem() {
  return (
    <section className="section" id="problem">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">The problem</span>
          <h2>The bloom doesn&rsquo;t have to kill the membrane to cost you.</h2>
          <p>
            Bloom forecasts already exist and are free. What does not exist is the layer that
            answers the operator&rsquo;s actual question during those days: what is this going
            to cost me, what do I do first — and did it work?
          </p>
        </div>

        <div className="problem-grid">
          <div className="problem-number">
            <span className="eyebrow">Verified, Aug 2021 — Saudi Red Sea</span>
            <strong>~28%</strong>
            <span className="problem-number-unit">of Shuqaiq&rsquo;s daily production lost</span>
            <p>
              A bloom suspended the entire Shuqaiq RO production system; water pumped to
              the Asir and Jazan regions was cut 30%. The recorded cause was pretreatment
              clogging and unacceptable feedwater quality — not dead membranes.
            </p>
          </div>

          <ul className="problem-points">
            {POINTS.map((p) => (
              <li key={p.title}>
                <span className="problem-icon">{p.icon}</span>
                <div>
                  <h3>{p.title}</h3>
                  <p>{p.body}</p>
                </div>
              </li>
            ))}
          </ul>
        </div>

        <div className="problem-callout">
          <span className="rule-tag">THE REFRAME</span>
          <p>
            Stop asking <em>&ldquo;how do we remove the algae?&rdquo;</em> Ask{" "}
            <em>&ldquo;what will this bloom cost, and how do we respond before the train is
            swamped?&rdquo;</em> Those two questions lead to different operating plans — and
            the second one is measurable.
          </p>
        </div>
      </div>
    </section>
  );
}
