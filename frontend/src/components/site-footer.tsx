"use client";
import { ArrowRight, ShieldCheck } from "@phosphor-icons/react";
import { useI18n } from "@/lib/i18n";

export function SiteFooter() {
  const { t } = useI18n();
  const links = t("footer.links").split("|");
  const hrefs = ["#problem", "#system", "#number", "#evidence"];

  return (
    <footer className="footer">
      <div className="wrap">
        <div className="footer-cta">
          <div>
            <span className="eyebrow">{t("footer.eyebrow")}</span>
            <h2>{t("footer.title")}</h2>
            <p>{t("footer.body")}</p>
          </div>
          <a className="btn btn-primary" href="#number">
            {t("footer.cta")} <ArrowRight size={16} />
          </a>
        </div>

        <div className="footer-bar">
          <span className="brand small">
            <ShieldCheck size={18} weight="duotone" />
            Bloom<em>Shield</em>
          </span>
          <span className="footer-note">{t("footer.note")}</span>
          <span className="footer-links">
            {links.map((l, i) => (
              <a key={hrefs[i]} href={hrefs[i]}>
                {l}
              </a>
            ))}
          </span>
        </div>
      </div>
    </footer>
  );
}
