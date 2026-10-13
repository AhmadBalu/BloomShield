"use client";
import { ArrowRight, Play } from "@phosphor-icons/react";

export function Hero() {
  return (
    <section className="hero" id="top">
      <div className="wrap hero-grid">
        <div className="hero-copy">
          <span className="eyebrow">Bloom-cost control layer · Miyahthon 3 · v4</span>
          <h1 className="hero-title">
            Price the bloom.
            <br />
            <span className="accent">Stay ahead of it.</span>
          </h1>
          <p className="hero-lede">
            A bloom does not have to destroy a membrane to cost an operator money. In
            August 2021 it cost Shuqaiq&rsquo;s RO system its uptime on Saudi Arabia&rsquo;s
            own Red Sea coast — <strong>~28% of daily production</strong>, with pretreatment
            clogging the recorded cause. BloomShield turns a bloom into a{" "}
            <strong>cost number</strong> and sequences a response that keeps the
            pretreatment train ahead of it — <strong>without ever adding lysis</strong>.
          </p>
          <div className="hero-actions">
            <a className="btn btn-primary" href="/demo">
              <Play size={16} weight="fill" /> Run the response demo
            </a>
            <a className="btn btn-ghost" href="#number">
              See the number <ArrowRight size={16} />
            </a>
          </div>
          <ul className="hero-facts">
            <li>
              <strong>~28%</strong>
              <span>of Shuqaiq&rsquo;s daily production lost, Aug 2021</span>
            </li>
            <li>
              <strong>~30%</strong>
              <span>of TEP removed by conventional pretreatment</span>
            </li>
            <li>
              <strong>Zero oxidant</strong>
              <span>lysing cells adds the foulant</span>
            </li>
          </ul>
        </div>

        <figure className="hero-viz" aria-label="Bloom response diagram">
          <HeroDiagram />
          <figcaption>
            The bloom approaches the intake (left). BloomShield prices it, draws the clean
            depth, and sequences the plant&rsquo;s own unit processes — while the oxidant
            stays where it is.
          </figcaption>
        </figure>
      </div>
    </section>
  );
}

function HeroDiagram() {
  return (
    <svg viewBox="0 0 560 420" className="hero-svg" role="img" aria-hidden="true">
      <defs>
        <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#0c2a37" />
          <stop offset="100%" stopColor="#061620" />
        </linearGradient>
        <linearGradient id="shield" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#43e8d8" />
          <stop offset="100%" stopColor="#2fd0a0" />
        </linearGradient>
      </defs>

      <rect x="0" y="0" width="560" height="420" rx="16" fill="url(#sea)" />
      <line x1="0" y1="150" x2="560" y2="150" className="hv-line" />
      <text x="18" y="140" className="hv-above">SURFACE</text>

      <g className="hv-bloom">
        {[
          [90, 78], [140, 96], [200, 74], [250, 100], [300, 80],
          [110, 120], [180, 118], [240, 128], [320, 112],
        ].map(([cx, cy], i) => (
          <circle key={i} cx={cx} cy={cy} r={10 + (i % 3) * 4} />
        ))}
      </g>
      <text x="330" y="66" className="hv-bloom-label">HAB bloom · drifting in</text>

      <rect x="40" y="300" width="480" height="80" rx="10" className="hv-clean" />
      <text x="60" y="330" className="hv-clean-label">CLEAN LAYER · drawn</text>
      <text x="60" y="352" className="hv-clean-sub">bloom stays out of the plant</text>

      <rect x="250" y="150" width="60" height="230" rx="8" className="hv-intake" />
      <path d="M280 322 V250" className="hv-draw" />
      <text x="322" y="262" className="hv-intake-label">dispatch this draw, no more</text>

      <rect x="360" y="300" width="150" height="80" rx="10" className="hv-plant" />
      <text x="435" y="334" textAnchor="middle" className="hv-plant-label">RO PLANT</text>
      <text x="435" y="356" textAnchor="middle" className="hv-plant-sub">production retained</text>

      <g transform="translate(456 40)">
        <path
          d="M34 0 L64 12 V40 C64 64 50 82 34 90 C18 82 4 64 4 40 V12 Z"
          fill="url(#shield)"
          opacity="0.16"
        />
        <path
          d="M34 6 L58 15 V40 C58 60 46 75 34 82 C22 75 10 60 10 40 V15 Z"
          fill="none"
          stroke="url(#shield)"
          strokeWidth="2"
        />
        <path d="M23 42 L31 50 L47 32" fill="none" stroke="#43e8d8" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
        <text x="34" y="112" textAnchor="middle" className="hv-shield-label">FCI</text>
      </g>
    </svg>
  );
}
