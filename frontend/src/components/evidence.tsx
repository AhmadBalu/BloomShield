"use client";
import { CheckCircle, Flask, XCircle } from "@phosphor-icons/react";
import { FORBIDDEN, PROVEN, UNPROVEN } from "@/data/bloomshield";
import { FORBIDDEN_AR, PROVEN_AR, UNPROVEN_AR } from "@/data/bloomshield.ar";
import { useI18n } from "@/lib/i18n";

export function Evidence() {
  const { t, lang } = useI18n();
  const proven = lang === "ar" ? PROVEN_AR : PROVEN;
  const unproven = lang === "ar" ? UNPROVEN_AR : UNPROVEN;
  const forbidden = lang === "ar" ? FORBIDDEN_AR : FORBIDDEN;

  return (
    <section className="section" id="evidence">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">{t("evidence.eyebrow")}</span>
          <h2>{t("evidence.title")}</h2>
          <p>{t("evidence.lede")}</p>
        </div>

        <div className="evidence-grid">
          <div className="evidence-col">
            <h3 className="evidence-h proven">
              <CheckCircle size={18} weight="fill" /> {t("evidence.verified")}
            </h3>
            <ul>
              {proven.map((p) => (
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
              <Flask size={18} weight="duotone" /> {t("evidence.unproven")}
            </h3>
            <ul>
              {unproven.map((u) => (
                <li key={u}>
                  <span className="grade g-x">X</span>
                  <div>
                    <strong>{u}</strong>
                  </div>
                </li>
              ))}
            </ul>
            <div className="evidence-callout">
              {t("evidence.callout1")} <strong>{t("evidence.calloutStrong")}</strong>{" "}
              {t("evidence.callout2")}
            </div>
          </div>
        </div>

        <div className="forbidden">
          <h3 className="evidence-h forbidden">
            <XCircle size={18} weight="fill" /> {t("evidence.forbidden")}
          </h3>
          <ul>
            {forbidden.map((f) => (
              <li key={f}>{f}</li>
            ))}
          </ul>
        </div>
      </div>
    </section>
  );
}
