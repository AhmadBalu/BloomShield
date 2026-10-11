"use client";
import { Broadcast, Drop, Funnel, ShieldWarning, Waves } from "@phosphor-icons/react";
import { RESPONSES } from "@/data/bloomshield";

const ICONS: Record<string, React.ReactNode> = {
  intercept: <Waves size={20} weight="duotone" />,
  capture: <Funnel size={20} weight="duotone" />,
  polish: <Drop size={20} weight="duotone" />,
  pause: <ShieldWarning size={20} weight="duotone" />,
};

export function System() {
  return (
    <section className="section" id="system">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">The system</span>
          <h2>An intelligence layer, and the response it sequences.</h2>
          <p>
            We do not build unit processes, and we do not treat m³/s of water. We build the
            layer that prices the bloom and decides the order of operations — then hands the
            plant a recommendation with its reasoning attached.
          </p>
        </div>

        <div className="tiers">
          <article className="tier">
            <div className="tier-top">
              <span className="tier-num">LAYER A</span>
              <Broadcast size={20} weight="duotone" />
              <h3>Price &amp; decide</h3>
            </div>
            <span className="tier-role">Software · the product</span>
            <ul>
              <li>Bloom signal → exposure index, with confidence</li>
              <li>Fouling-Cost Impact in riyals, per candidate response</li>
              <li>Recommended mode, dose and timing — with the reasoning shown</li>
              <li>Auditable event log → the post-event retrospective</li>
            </ul>
            <p className="tier-out">Output: a decision and the evidence for it.</p>
          </article>

          <div className="tier-bridge" aria-hidden="true">
            <span className="tier-bridge-line" />
            <span className="tier-bridge-gate">sequences</span>
            <span className="tier-bridge-line" />
          </div>

          <article className="tier">
            <div className="tier-top">
              <span className="tier-num">LAYER B</span>
              <ShieldWarning size={20} weight="duotone" />
              <h3>Act</h3>
            </div>
            <span className="tier-role">Existing plant kit · we sequence it</span>
            <ul>
              <li>Depth-selective draw, where the column stratifies</li>
              <li>Gentle coagulation + DAF — low shear, no oxidant</li>
              <li>UF with in-line coagulation as the polish step</li>
              <li>Controlled throttle as the last resort</li>
            </ul>
            <p className="tier-out">
              Output: the plant&rsquo;s own train, responding on time.
            </p>
          </article>
        </div>

        <div className="responses-head">
          <span className="eyebrow">Layer B · the response menu</span>
          <h3>Four ways to answer a bloom — plus the one that makes it worse.</h3>
        </div>
        <div className="responses">
          {RESPONSES.filter((r) => !r.naive).map((r) => (
            <article className="response" key={r.key}>
              <span className="response-head">
                <span className="response-icon">{ICONS[r.key]}</span>
                <span className="response-num">{r.n}</span>
              </span>
              <h4>{r.name}</h4>
              <span className="response-tagline">{r.tagline}</span>
              <p>{r.does}</p>
              <dl className="response-specs">
                <div>
                  <dt>Lysis risk</dt>
                  <dd>{r.lysis}</dd>
                </div>
                <div>
                  <dt>Cost</dt>
                  <dd>{r.cost}</dd>
                </div>
              </dl>
            </article>
          ))}
        </div>

        <div className="problem-callout">
          <span className="rule-tag">WHAT WE DON&rsquo;T BUILD</span>
          <p>
            No hardware, no chambers, no chemicals of our own. Plant-scale physical treatment
            of bloom water was ruled out on throughput grounds and documented in the repo, and
            patented routes are deliberately avoided. Our contribution is the{" "}
            <em>decision layer: the metric, the species-to-method selection and the record</em>.
          </p>
        </div>
      </div>
    </section>
  );
}
