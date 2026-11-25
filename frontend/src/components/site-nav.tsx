"use client";
import { useEffect, useState } from "react";
import { ShieldCheck, Translate } from "@phosphor-icons/react";
import { useI18n } from "@/lib/i18n";

export function SiteNav() {
  const { t, lang, toggle } = useI18n();
  const [scrolled, setScrolled] = useState(false);
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  const links = [
    { href: "#problem", label: t("nav.problem") },
    { href: "#system", label: t("nav.system") },
    { href: "#number", label: t("nav.number") },
    { href: "#evidence", label: t("nav.evidence") },
  ];

  return (
    <header className={`nav ${scrolled ? "scrolled" : ""}`}>
      <div className="wrap nav-inner">
        <a className="brand" href="#top" aria-label={t("nav.home")}>
          <ShieldCheck size={24} weight="duotone" />
          <span>
            Bloom<em>Shield</em>
          </span>
        </a>
        <nav className="nav-links" aria-label={t("nav.sections")}>
          {links.map((l) => (
            <a key={l.href} href={l.href}>
              {l.label}
            </a>
          ))}
        </nav>
        <div className="nav-actions">
          <button
            type="button"
            className="lang-toggle"
            onClick={toggle}
            aria-label={t("nav.langLabel")}
            lang={lang === "ar" ? "en" : "ar"}
          >
            <Translate size={16} weight="duotone" />
            <span>{t("nav.lang")}</span>
          </button>
          <a className="btn btn-primary nav-cta" href="/demo">
            {t("nav.cta")}
          </a>
        </div>
      </div>
    </header>
  );
}
