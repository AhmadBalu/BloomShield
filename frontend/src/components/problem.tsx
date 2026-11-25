"use client";
import { ClockCountdown, Drop, Skull, WarningCircle } from "@phosphor-icons/react";
import { useI18n } from "@/lib/i18n";

export function Problem() {
  const { t } = useI18n();
  const points = [
    { icon: <ClockCountdown size={22} weight="duotone" />, title: t("problem.p1.title"), body: t("problem.p1.body") },
    { icon: <Drop size={22} weight="duotone" />, title: t("problem.p2.title"), body: t("problem.p2.body") },
    { icon: <Skull size={22} weight="duotone" />, title: t("problem.p3.title"), body: t("problem.p3.body") },
    { icon: <WarningCircle size={22} weight="duotone" />, title: t("problem.p4.title"), body: t("problem.p4.body") },
  ];

  return (
    <section className="section" id="problem">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">{t("problem.eyebrow")}</span>
          <h2>{t("problem.title")}</h2>
          <p>{t("problem.lede")}</p>
        </div>

        <div className="problem-grid">
          <div className="problem-number">
            <span className="eyebrow">{t("problem.verifiedTag")}</span>
            <strong>{t("problem.number")}</strong>
            <span className="problem-number-unit">{t("problem.numberUnit")}</span>
            <p>{t("problem.numberBody")}</p>
          </div>

          <ul className="problem-points">
            {points.map((p) => (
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
          <span className="rule-tag">{t("problem.reframeTag")}</span>
          <p>
            {t("problem.reframe1")} <em>{t("problem.reframeQ1")}</em>{" "}
            {t("problem.reframe2")} <em>{t("problem.reframeQ2")}</em> {t("problem.reframe3")}
          </p>
        </div>
      </div>
    </section>
  );
}
