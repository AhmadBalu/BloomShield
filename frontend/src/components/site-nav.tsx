"use client";
import { useEffect, useState } from "react";
import { ShieldCheck } from "@phosphor-icons/react";

const LINKS = [
  { href: "#problem", label: "The problem" },
  { href: "#system", label: "The system" },
  { href: "#number", label: "The number" },
  { href: "#evidence", label: "Evidence" },
];

export function SiteNav() {
  const [scrolled, setScrolled] = useState(false);
  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 24);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <header className={`nav ${scrolled ? "scrolled" : ""}`}>
      <div className="wrap nav-inner">
        <a className="brand" href="#top" aria-label="BloomShield home">
          <ShieldCheck size={24} weight="duotone" />
          <span>
            Bloom<em>Shield</em>
          </span>
        </a>
        <nav className="nav-links" aria-label="Sections">
          {LINKS.map((l) => (
            <a key={l.href} href={l.href}>
              {l.label}
            </a>
          ))}
        </nav>
        <a className="btn btn-primary nav-cta" href="/demo">
          Run the demo
        </a>
      </div>
    </header>
  );
}
