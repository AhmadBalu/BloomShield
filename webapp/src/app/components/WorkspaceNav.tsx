"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useI18n } from "@/lib/i18n";

export function WorkspaceNav() {
  const pathname = usePathname();
  const { t, lang, toggle } = useI18n();
  if (pathname === "/") return null;

  return (
    <nav className="workspace-nav" aria-label={t("workspace.mainNav")}>
      <Link className="wordmark" href="/">{t("workspace.brand")}</Link>
      <div className="workspace-links">
        <Link href="/Live" aria-current={pathname === "/Live" ? "page" : undefined}>
          {t("workspace.plantPanel")}
        </Link>
        <Link href="/demo" aria-current={pathname === "/demo" ? "page" : undefined}>
          {t("workspace.scenario")}
        </Link>
        <button type="button" className="lang-toggle" onClick={toggle}
                lang={lang === "ar" ? "en" : "ar"} aria-label={t("nav.langLabel")}>
          {t("nav.lang")}
        </button>
      </div>
    </nav>
  );
}
