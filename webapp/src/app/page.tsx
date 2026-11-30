"use client";

import Link from "next/link";
import { useI18n } from "@/lib/i18n";

/* Surface: Decide / Learn. One idea per section, evidence over adjectives.
   Copy lives in lib/i18n.tsx so the page renders in English or Arabic. */

const STEP_NUMBERS = ["01", "02", "03", "04"] as const;
const SOURCE_NUMBERS = ["1", "2", "3", "4", "5"] as const;
const LIMIT_NUMBERS = ["1", "2", "3", "4"] as const;

export default function Home() {
  const { t, lang, toggle } = useI18n();

  return (
    <div className="wrap land">
      <nav className="nav">
        <span className="wordmark serif">BloomShield</span>
        <span className="navlinks">
          <a href="#reach">{t("nav.reach")}</a>
          <a href="#how">{t("nav.how")}</a>
          <a href="#limits">{t("nav.limits")}</a>
          <button
            type="button"
            className="lang-toggle"
            onClick={toggle}
            aria-label={t("nav.langLabel")}
            lang={lang === "ar" ? "en" : "ar"}
          >
            {t("nav.lang")}
          </button>
          <Link className="navcta" href="/demo">
            {t("nav.demo")}
          </Link>
          <Link className="navcta" href="/Live">
            {t("nav.live")}
          </Link>
        </span>
      </nav>

      <header className="hero">
        <p className="eyebrow">{t("hero.eyebrow")}</p>
        <h1 className="serif">
          {t("hero.h1a")}
          <br />
          {t("hero.h1b")}
        </h1>
        <p className="lede">
          {t("hero.lede1")} <b>{t("hero.ledeStrong")}</b> {t("hero.lede2")}
        </p>
        <p className="scope">{t("hero.scope")}</p>
        <div className="ctas">
          <Link className="btn" href="/Live">
            {t("hero.cta1")}
          </Link>
          <Link className="btn ghost" href="/demo">
            {t("hero.cta3")}
          </Link>
          <a className="btn ghost" href="#reach">
            {t("hero.cta2")}
          </a>
        </div>
        <p className="provenance">{t("hero.provenance")}</p>
      </header>

      <section id="how" className="section">
        <h2 className="serif">{t("how.title")}</h2>
        <p className="sectionlede">{t("how.lede")}</p>
        <ol className="steps">
          {STEP_NUMBERS.map((n) => (
            <li key={n}>
              <span className="stepn mono">{n}</span>
              <h3>{t(`step.${Number(n)}.t` as never)}</h3>
              <p>{t(`step.${Number(n)}.d` as never)}</p>
            </li>
          ))}
        </ol>

        <div className="flow">
          <span className="chip">{t("chip.1")}</span>
          <i>→</i>
          <span className="chip">{t("chip.2")}</span>
          <i>→</i>
          <span className="chip">{t("chip.3")}</span>
          <i>→</i>
          <span className="chip strong">{t("chip.4")}</span>
          <i>→</i>
          <span className="chip">{t("chip.5")}</span>
        </div>
      </section>

      <section id="reach" className="section">
        <h2 className="serif">{t("reach.title")}</h2>
        <p className="sectionlede">{t("reach.lede")}</p>
        <div className="metrics">
          {["1", "2", "3", "4"].map((i) => (
            <div className="metric" key={i}>
              <span className="metricv">{t(`m.${i}.v` as never)}</span>
              <span className="metricl">{t(`m.${i}.l` as never)}</span>
              <span className="metrics">{t(`m.${i}.s` as never)}</span>
            </div>
          ))}
        </div>

        <div className="honest">
          <h3 className="honesthead">{t("honest.head")}</h3>
          <ul>
            {["1", "2", "3"].map((i) => (
              <li key={i}>{t(`neg.${i}` as never)}</li>
            ))}
          </ul>
          <p className="small">{t("honest.small")}</p>
        </div>
      </section>

      <section className="section">
        <h2 className="serif">{t("runs.title")}</h2>
        <p className="sectionlede">{t("runs.lede")}</p>
        <ul className="sources">
          {SOURCE_NUMBERS.map((i) => (
            <li key={i}>
              <span className="srct">{t(`src.${i}.t` as never)}</span>
              <span className="srcd">{t(`src.${i}.d` as never)}</span>
            </li>
          ))}
        </ul>
        <p className="small" style={{ marginTop: 14 }}>
          {t("runs.small")}
        </p>
      </section>

      <section id="limits" className="section">
        <h2 className="serif">{t("limits.title")}</h2>
        <ul className="limits">
          {LIMIT_NUMBERS.map((i) => (
            <li key={i}>
              <b>{t(`lim.${i}.b` as never)}</b> {t(`lim.${i}.t` as never)}
            </li>
          ))}
        </ul>
      </section>

      <section className="ask">
        <div>
          <h2 className="serif">{t("ask.title")}</h2>
          <p>{t("ask.body")}</p>
        </div>
        <Link className="btn" href="/Live">
          {t("ask.cta")}
        </Link>
      </section>

      <footer className="foot">
        <b>BloomShield</b> — {t("foot.1")}
        <br />
        {t("foot.2")}
        <br />
        {t("foot.3")}
      </footer>
    </div>
  );
}
