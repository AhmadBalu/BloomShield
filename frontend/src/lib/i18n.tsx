"use client";

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import { en, type Dict } from "./i18n-en";
import { ar } from "./i18n-ar";

export type Lang = "en" | "ar";

const STORAGE_KEY = "bs-lang";
const DICTS: Record<Lang, Dict> = { en, ar };

type Ctx = {
  lang: Lang;
  dir: "ltr" | "rtl";
  setLang: (l: Lang) => void;
  toggle: () => void;
  t: (key: string) => string;
};

const LanguageContext = createContext<Ctx | null>(null);

/** Runs before paint (injected in <head>) so the first frame is already RTL. */
export const langInitScript = `(function(){try{var l=localStorage.getItem("${STORAGE_KEY}");if(l!=="en"&&l!=="ar")l="en";var h=document.documentElement;h.lang=l;h.dir=l==="ar"?"rtl":"ltr";h.dataset.lang=l;}catch(e){}})();`;

export function LanguageProvider({ children }: { children: ReactNode }) {
  // Start "en" to match the server render, then adopt the stored choice.
  const [lang, setLangState] = useState<Lang>("en");

  useEffect(() => {
    const saved = window.localStorage.getItem(STORAGE_KEY);
    if (saved === "ar" || saved === "en") setLangState(saved);
  }, []);

  useEffect(() => {
    const html = document.documentElement;
    html.lang = lang;
    html.dir = lang === "ar" ? "rtl" : "ltr";
    html.dataset.lang = lang;
  }, [lang]);

  const setLang = useCallback((l: Lang) => {
    setLangState(l);
    try {
      window.localStorage.setItem(STORAGE_KEY, l);
    } catch {
      /* storage may be unavailable; the session still switches */
    }
  }, []);

  const toggle = useCallback(() => {
    setLang(lang === "ar" ? "en" : "ar");
  }, [lang, setLang]);

  const value = useMemo<Ctx>(() => {
    const dict = DICTS[lang];
    return {
      lang,
      dir: lang === "ar" ? "rtl" : "ltr",
      setLang,
      toggle,
      t: (key) => {
        const hit = (dict as Record<string, string>)[key] ?? (en as Record<string, string>)[key];
        if (hit === undefined && process.env.NODE_ENV !== "production") {
          // A missing key renders as its own key string — loud in dev, silent in prod.
          console.warn(`[i18n] missing key: ${key}`);
        }
        return hit ?? String(key);
      },
    };
  }, [lang, setLang, toggle]);

  return <LanguageContext.Provider value={value}>{children}</LanguageContext.Provider>;
}

export function useI18n() {
  const ctx = useContext(LanguageContext);
  if (!ctx) throw new Error("useI18n must be used inside <LanguageProvider>");
  return ctx;
}