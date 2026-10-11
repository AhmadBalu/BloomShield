"use client";
import { ClockCountdown, Drop, Skull, WarningCircle } from "@phosphor-icons/react";

const POINTS = [
  {
    icon: <ClockCountdown size={22} weight="duotone" />,
    title: "Latency is the cost",
    body: "Blooms outrun the pretreatment train. In Sept 2026 five of six Israeli coastal plants went offline within days — weeks later three were still at reduced output.",
  },
  {
    icon: <Drop size={22} weight="duotone" />,
    title: "TEP passes the pretreatment",
    body: "At full scale, conventional pretreatment removes ~90% of chlorophyll and SDI — and only ~30% of TEP, the polysaccharide that actually fouls RO membranes.",
  },
  {
    icon: <Skull size={22} weight="duotone" />,
    title: "Killing makes it worse",
    body: "Oxidants and cavitation lyse cells and release more TEP into the feed. Israel's own emergency answer was an aerial copper algicide spray — its results were never published.",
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
            <span className="eyebrow">Verified, Sept 2026</span>
            <strong>5 of 6</strong>
            <span className="problem-number-unit">Israeli coastal SWRO plants offline</span>
            <p>
              The six plants supply more than 60% of the country&rsquo;s drinking water. A
              ~$15M replacement-membrane stockpile was bought as insurance — and the feared
              deterioration was never observed. The loss was uptime, chemicals and
              pretreatment overload.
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
