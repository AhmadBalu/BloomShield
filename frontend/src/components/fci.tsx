"use client";
import Link from "next/link";
import { CaretRight, WarningDiamond } from "@phosphor-icons/react";
import { CONTROLLER_STATES, CORRECTIONS, FCI_EXAMPLE } from "@/data/bloomshield";

export function Fci() {
  const sar = (n: number) => "SAR " + n.toLocaleString("en-US");
  const total = FCI_EXAMPLE.terms.reduce((a, t) => a + t.sar, 0);

  return (
    <section className="section" id="number">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">The number</span>
          <h2>Fouling-Cost Impact — the metric nobody sells.</h2>
          <p>
            Every incumbent sells &ldquo;we removed X% of algae&rdquo;. Nobody sells what a
            bloom is about to cost this plant, which response is cheapest, and whether the
            choice worked afterwards. That is the product — and the numbers below are
            simulated, which we label rather than hide.
          </p>
        </div>

        <div className="fci-grid">
          <article className="fci-card">
            <span className="eyebrow">Worked example · 10-day moderate event</span>
            <div className="fci-number">
              <strong>{sar(FCI_EXAMPLE.total)}</strong>
              <span className="fci-range">
                P10 {sar(FCI_EXAMPLE.range[0])} · P90 {sar(FCI_EXAMPLE.range[1])} · α{" "}
                {FCI_EXAMPLE.alpha}
              </span>
            </div>
            <div className="fci-meta">
              <span className="fci-tag simulated">SIMULATED · literature defaults</span>
              <span className="fci-tag">reference plant 100,000 m³/d</span>
              <span className="fci-tag">2.5 SAR/m³</span>
            </div>

            <ul className="fci-terms">
              {FCI_EXAMPLE.terms.map((t) => (
                <li key={t.name}>
                  <span>
                    {t.name}
                    <br />
                    <small>{t.basis}</small>
                  </span>
                  <span>{sar(t.sar)}</span>
                  <span className={`conf ${t.confidence.toLowerCase()}`}>
                    {t.confidence}
                  </span>
                </li>
              ))}
            </ul>
            <div className="fci-total">
              <span>FCI attributed to the bloom</span>
              <span>{sar(Math.round(total * FCI_EXAMPLE.alpha))}</span>
            </div>
            <p className="fci-note">
              <strong>Claim discipline:</strong> the model can show a large modelled
              difference between reacting at WATCH and reacting at CRITICAL. We do not pitch
              it. We claim only what a plant&rsquo;s own records later confirm — which is why
              the first deliverable is a free retrospective on their history, not a savings
              promise.
            </p>
          </article>

          <article className="fci-card">
            <span className="eyebrow">The controller · advisory in v4</span>
            <ul className="states">
              {CONTROLLER_STATES.map((s) => (
                <li key={s.key} className={s.key}>
                  <span className="state-name">
                    {s.name}
                    <br />
                    <small>{s.trigger}</small>
                  </span>
                  <span className="state-body">
                    <strong>{s.posture}</strong>
                    <small>{s.detail}</small>
                  </span>
                </li>
              ))}
            </ul>
            <p className="guardrail">
              <strong>Guardrail G-a:</strong> there is no branch that raises oxidant dose to
              lyse cells. The only path to more oxidant is a human-approved deviation, logged
              as an override. A controller that can add oxidant is a controller that can add
              the foulant.
            </p>
            <p className="fci-note">
              Transitions need persistence — 6 h to advance, 24 h to retreat — so a drifting
              bloom produces fewer, better-timed actions instead of reactive churn.
            </p>
          </article>
        </div>

        <div className="correction">
          <h3>Corrections we made getting here (v3 → v4)</h3>
          <ul>
            {CORRECTIONS.map((c) => (
              <li key={c.claim}>
                <strong>{c.claim}</strong> {c.correction}
              </li>
            ))}
          </ul>
          <p className="fci-note">
            <WarningDiamond size={14} weight="duotone" /> We keep the retractions on the site
            on purpose. A team that cites a number which is not in its own reference loses a
            domain judge&rsquo;s trust on the spot.
          </p>
        </div>
      </div>
    </section>
  );
}

export function FciStrip() {
  return (
    <div className="v4-banner">
      <strong>BloomShield v4</strong>
      <span className="v4-tag">demo numbers simulated</span>
      <span>
        The cockpit below sequences the response. The fouling-cost number lives on the
        landing page.
      </span>
      <Link className="v4-link" href="/">
        See the FCI model <CaretRight size={12} />
      </Link>
    </div>
  );
}
