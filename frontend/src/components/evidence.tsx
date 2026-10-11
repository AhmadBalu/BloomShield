"use client";
import { CheckCircle, Flask, XCircle } from "@phosphor-icons/react";
import { FORBIDDEN, PROVEN, UNPROVEN } from "@/data/bloomshield";

export function Evidence() {
  return (
    <section className="section" id="evidence">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">Evidence ledger</span>
          <h2>What we&rsquo;re sure of — and what we&rsquo;re not.</h2>
          <p>
            Every claim on this site is graded A–X against a source, and the links that failed
            verification were retracted rather than reworded. Domain experts punish
            over-claiming harder than they reward ambition.
          </p>
        </div>

        <div className="evidence-grid">
          <div className="evidence-col">
            <h3 className="evidence-h proven">
              <CheckCircle size={18} weight="fill" /> Verified
            </h3>
            <ul>
              {PROVEN.map((p) => (
                <li key={p.claim}>
                  <span className={`grade g-${p.grade.toLowerCase()}`}>{p.grade}</span>
                  <div>
                    <strong>{p.claim}</strong>
                    <small>{p.source}</small>
                  </div>
                </li>
              ))}
            </ul>
          </div>

          <div className="evidence-col">
            <h3 className="evidence-h unproven">
              <Flask size={18} weight="duotone" /> Not proven — and that is the point
            </h3>
            <ul>
              {UNPROVEN.map((u) => (
                <li key={u}>
                  <span className="grade g-x">X</span>
                  <div>
                    <strong>{u}</strong>
                  </div>
                </li>
              ))}
            </ul>
            <div className="evidence-callout">
              Each of these is answered by <strong>one plant&rsquo;s records</strong> and a
              pre-registered test protocol — written before we see any data, so the result
              cannot be cherry-picked.
            </div>
          </div>
        </div>

        <div className="forbidden">
          <h3 className="evidence-h forbidden">
            <XCircle size={18} weight="fill" /> Claims we are not allowed to make
          </h3>
          <ul>
            {FORBIDDEN.map((f) => (
              <li key={f}>{f}</li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  );
}
