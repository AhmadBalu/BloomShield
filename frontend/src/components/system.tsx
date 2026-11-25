"use client";
import { Broadcast, Drop, Funnel, ShieldWarning, Waves } from "@phosphor-icons/react";
import { RESPONSES } from "@/data/bloomshield";
import { useI18n } from "@/lib/i18n";

const ICONS: Record<string, React.ReactNode> = {
  intercept: <Waves size={20} weight="duotone" />,
  capture: <Funnel size={20} weight="duotone" />,
  polish: <Drop size={20} weight="duotone" />,
  pause: <ShieldWarning size={20} weight="duotone" />,
};

export function System() {
  const { t } = useI18n();
  return (
    <section className="section" id="system">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">{t("system.eyebrow")}</span>
          <h2>{t("system.title")}</h2>
          <p>{t("system.lede")}</p>
        </div>

        <div className="tiers">
          <article className="tier">
            <div className="tier-top">
              <span className="tier-num">{t("system.layerA")}</span>
              <Broadcast size={20} weight="duotone" />
              <h3>{t("system.layerAName")}</h3>
            </div>
            <span className="tier-role">{t("system.layerARole")}</span>
            <ul>
              <li>{t("system.a1")}</li>
              <li>{t("system.a2")}</li>
              <li>{t("system.a3")}</li>
              <li>{t("system.a4")}</li>
            </ul>
            <p className="tier-out">{t("system.aOut")}</p>
          </article>

          <div className="tier-bridge" aria-hidden="true">
            <span className="tier-bridge-line" />
            <span className="tier-bridge-gate">{t("system.sequences")}</span>
            <span className="tier-bridge-line" />
          </div>

          <article className="tier">
            <div className="tier-top">
              <span className="tier-num">{t("system.layerB")}</span>
              <ShieldWarning size={20} weight="duotone" />
              <h3>{t("system.layerBName")}</h3>
            </div>
            <span className="tier-role">{t("system.layerBRole")}</span>
            <ul>
              <li>{t("system.b1")}</li>
              <li>{t("system.b2")}</li>
              <li>{t("system.b3")}</li>
              <li>{t("system.b4")}</li>
            </ul>
            <p className="tier-out">{t("system.bOut")}</p>
          </article>
        </div>

        <div className="responses-head">
          <span className="eyebrow">{t("system.menuEyebrow")}</span>
          <h3>{t("system.menuTitle")}</h3>
        </div>
        <div className="responses">
          {RESPONSES.filter((r) => !r.naive).map((r) => (
            <article className="response" key={r.key}>
              <span className="response-head">
                <span className="response-icon">{ICONS[r.key]}</span>
                <span className="response-num">{r.n}</span>
              </span>
              <h4>{t(`resp.${r.key}.name`)}</h4>
              <span className="response-tagline">{t(`resp.${r.key}.tagline`)}</span>
              <p>{t(`resp.${r.key}.does`)}</p>
              <dl className="response-specs">
                <div>
                  <dt>{t("system.lysis")}</dt>
                  <dd>{t(`resp.${r.key}.lysis`)}</dd>
                </div>
                <div>
                  <dt>{t("system.cost")}</dt>
                  <dd>{t(`resp.${r.key}.cost`)}</dd>
                </div>
              </dl>
            </article>
          ))}
        </div>

        <div className="problem-callout">
          <span className="rule-tag">{t("system.notBuildTag")}</span>
          <p>
            {t("system.notBuild1")} <em>{t("system.notBuildEm")}</em>{t("system.notBuild2")}
          </p>
        </div>
      </div>
    </section>
  );
}
