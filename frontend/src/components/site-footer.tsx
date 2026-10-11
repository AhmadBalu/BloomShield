"use client";
import { ArrowRight, ShieldCheck } from "@phosphor-icons/react";

export function SiteFooter() {
  return (
    <footer className="footer">
      <div className="wrap">
        <div className="footer-cta">
          <div>
            <span className="eyebrow">The ask</span>
            <h2>One plant&rsquo;s records turns this from a model into a product.</h2>
            <p>
              Twelve to twenty-four months of production, dosing, CIP and turbidity records —
              under NDA, aggregated, nothing raw leaving the site. In return: a retrospective
              on what the last bloom actually cost, free, with our assumptions on page one.
            </p>
          </div>
          <a className="btn btn-primary" href="#number">
            See the number <ArrowRight size={16} />
          </a>
        </div>

        <div className="footer-bar">
          <span className="brand small">
            <ShieldCheck size={18} weight="duotone" />
            Bloom<em>Shield</em>
          </span>
          <span className="footer-note">
            v4 · Miyahthon 3 · Jeddah, Dec 2026 — all demo figures simulated and labelled.
          </span>
          <span className="footer-links">
            <a href="#problem">Problem</a>
            <a href="#system">System</a>
            <a href="#number">Number</a>
            <a href="#evidence">Evidence</a>
          </span>
        </div>
      </div>
    </footer>
  );
}
