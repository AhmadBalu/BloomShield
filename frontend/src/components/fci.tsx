"use client";
import Link from "next/link";
import { CaretRight, WarningDiamond } from "@phosphor-icons/react";
import { CONTROLLER_STATES, CORRECTIONS, FCI_EXAMPLE } from "@/data/bloomshield";
import { useI18n } from "@/lib/i18n";

export function Fci() {
  const { t } = useI18n();
  const sar = (n: number) => "SAR " + n.toLocaleString("en-US");
  const total = FCI_EXAMPLE.terms.reduce((a, term) => a + term.sar, 0);

  return (
    <section className="section" id="number">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">{t("fci.eyebrow")}</span>
          <h2>{t("fci.title")}</h2>
          <p>{t("fci.lede")}</p>
        </div>

        <div className="fci-grid">
          <article className="fci-card">
            <span className="eyebrow">{t("fci.exampleTag")}</span>
            <div className="fci-number">
              <strong>{sar(FCI_EXAMPLE.total)}</strong>
              <span className="fci-range">
                P10 {sar(FCI_EXAMPLE.range[0])} · P90 {sar(FCI_EXAMPLE.range[1])} · α{" "}
                {FCI_EXAMPLE.alpha}
              </span>
            </div>
            <div className="fci-meta">
              <span className="fci-tag simulated">{t("fci.simulated")}</span>
              <span className="fci-tag">{t("fci.plantTag")}</span>
              <span className="fci-tag">2.5 SAR/m³</span>
            </div>

            <ul className="fci-terms">
              {FCI_EXAMPLE.terms.map((term, i) => (
                <li key={term.name}>
                  <span>
                    {t(`fci.term.${i}.name`)}
                    <br />
                    <small>{t(`fci.term.${i}.basis`)}</small>
                  </span>
                  <span>{sar(term.sar)}</span>
                  <span className={`conf ${term.confidence.toLowerCase()}`}>
                    {t(`conf.${term.confidence}`)}
                  </span>
                </li>
              ))}
            </ul>
            <div className="fci-total">
              <span>{t("fci.attributed")}</span>
              <span>{sar(Math.round(total * FCI_EXAMPLE.alpha))}</span>
            </div>
            <p className="fci-note">
              <strong>{t("fci.claimLabel")}</strong> {t("fci.claimBody")}
            </p>
          </article>

          <article className="fci-card">
            <span className="eyebrow">{t("fci.controllerEyebrow")}</span>
            <ul className="states">
              {CONTROLLER_STATES.map((s) => (
                <li key={s.key} className={s.key}>
                  <span className="state-name">
                    {s.name}
                    <br />
                    <small>{s.trigger}</small>
                  </span>
                  <span className="state-body">
                    <strong>{s.posture && t(`ctl.${s.key}.posture`)}</strong>
                    <small>{t(`ctl.${s.key}.detail`)}</small>
                  </span>
                </li>
              ))}
            </ul>
            <p className="guardrail">
              <strong>{t("fci.guardrailLabel")}</strong> {t("fci.guardrailBody")}
            </p>
            <p className="fci-note">{t("fci.transitions")}</p>
          </article>
        </div>

        <div className="correction">
          <h3>{t("fci.correctionsTitle")}</h3>
          <ul>
            {CORRECTIONS.map((c, i) => (
              <li key={c.claim}>
                <strong>{t(`corr.${i}.claim`)}</strong> {t(`corr.${i}.correction`)}
              </li>
            ))}
          </ul>
          <p className="fci-note">
            <WarningDiamond size={14} weight="duotone" /> {t("fci.retractions")}
          </p>
        </div>
      </div>
    </section>
  );
}

export function FciStrip() {
  const { t } = useI18n();
  return (
    <div className="v4-banner">
      <strong>{t("fci.stripStrong")}</strong>
      <span className="v4-tag">{t("fci.stripTag")}</span>
      <span>{t("fci.stripBody")}</span>
      <Link className="v4-link" href="/">
        {t("fci.stripLink")} <CaretRight size={12} />
      </Link>
    </div>
  );
}
