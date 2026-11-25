import type { Metadata } from "next";
import "@fontsource-variable/manrope";
import "@fontsource/ibm-plex-mono/400.css";
import "@fontsource/ibm-plex-mono/500.css";
import "@fontsource/ibm-plex-mono/600.css";
import "@fontsource/ibm-plex-sans-arabic/400.css";
import "@fontsource/ibm-plex-sans-arabic/500.css";
import "@fontsource/ibm-plex-sans-arabic/600.css";
import "@fontsource/ibm-plex-sans-arabic/700.css";
import "./v4.css";
import "./i18n.css";
import { LanguageProvider, langInitScript } from "@/lib/i18n";

export const metadata: Metadata = {
  title: "BloomShield v4 — price the bloom, stay ahead of it",
  description:
    "BloomShield v4 turns a harmful algal bloom into a cost number an operator can act on, and sequences a response that never adds lysis. Verified evidence, stated gaps, simulated numbers labelled.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" dir="ltr" suppressHydrationWarning>
      <head>
        {/* Set lang/dir before first paint so a stored Arabic preference does
            not flash LTR for a frame. */}
        <script dangerouslySetInnerHTML={{ __html: langInitScript }} />
      </head>
      <body suppressHydrationWarning>
        <LanguageProvider>{children}</LanguageProvider>
      </body>
    </html>
  );
}
