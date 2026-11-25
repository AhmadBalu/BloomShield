"use client";
import { ArrowRight, Play } from "@phosphor-icons/react";
import { useI18n } from "@/lib/i18n";

export function Hero() {
  const { t } = useI18n();
  return (
    <section className="hero" id="top">
      <div className="wrap hero-grid">
        <div className="hero-copy">
          <span className="eyebrow">{t("hero.eyebrow")}</span>
          <h1 className="hero-title">
            {t("hero.title1")}
            <br />
            <span className="accent">{t("hero.title2")}</span>
          </h1>
          <p className="hero-lede">
            {t("hero.lede1")} <strong>{t("hero.ledeStrong1")}</strong>
            {t("hero.lede2")} <strong>{t("hero.ledeStrong2")}</strong> {t("hero.lede3")}
          </p>
          <div className="hero-actions">
            <a className="btn btn-primary" href="/demo">
              <Play size={16} weight="fill" /> {t("hero.cta1")}
            </a>
            <a className="btn btn-ghost" href="#number">
              {t("hero.cta2")} <ArrowRight size={16} />
            </a>
          </div>
          <ul className="hero-facts">
            <li>
              <strong>{t("hero.fact1v")}</strong>
              <span>{t("hero.fact1l")}</span>
            </li>
            <li>
              <strong>{t("hero.fact2v")}</strong>
              <span>{t("hero.fact2l")}</span>
            </li>
            <li>
              <strong>{t("hero.fact3v")}</strong>
              <span>{t("hero.fact3l")}</span>
            </li>
          </ul>
        </div>

        <figure className="hero-viz" aria-label={t("hero.figLabel")}>
          <HeroDiagram />
          <figcaption>{t("hero.caption")}</figcaption>
        </figure>
      </div>
    </section>
  );
}

function HeroDiagram() {
  const { t } = useI18n();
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
      <text x="18" y="140" className="hv-above">{t("hero.svg.surface")}</text>

      <g className="hv-bloom">
        {[
          [90, 78], [140, 96], [200, 74], [250, 100], [300, 80],
          [110, 120], [180, 118], [240, 128], [320, 112],
        ].map(([cx, cy], i) => (
          <circle key={i} cx={cx} cy={cy} r={10 + (i % 3) * 4} />
        ))}
      </g>
      <text x="330" y="66" className="hv-bloom-label">{t("hero.svg.bloom")}</text>

      <rect x="40" y="300" width="480" height="80" rx="10" className="hv-clean" />
      <text x="60" y="330" className="hv-clean-label">{t("hero.svg.clean")}</text>
      <text x="60" y="352" className="hv-clean-sub">{t("hero.svg.cleanSub")}</text>

      <rect x="250" y="150" width="60" height="230" rx="8" className="hv-intake" />
      <path d="M280 322 V250" className="hv-draw" />
      <text x="322" y="262" className="hv-intake-label">{t("hero.svg.draw")}</text>

      <rect x="360" y="300" width="150" height="80" rx="10" className="hv-plant" />
      <text x="435" y="334" textAnchor="middle" className="hv-plant-label">{t("hero.svg.plant")}</text>
      <text x="435" y="356" textAnchor="middle" className="hv-plant-sub">{t("hero.svg.plantSub")}</text>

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
