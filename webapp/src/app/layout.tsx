import { WorkspaceNav } from "./components/WorkspaceNav";
import type { Metadata } from "next";
import "@fontsource/ibm-plex-sans-arabic/400.css";
import "@fontsource/ibm-plex-sans-arabic/500.css";
import "@fontsource/ibm-plex-sans-arabic/600.css";
import "@fontsource/ibm-plex-sans-arabic/700.css";
import "./globals.css";
import "./i18n.css";
import "./marine.css";
import { LanguageProvider, langInitScript } from "@/lib/i18n";

export const metadata: Metadata = {
  title: "BloomShield — bloom early warning for desalination intakes",
  description:
    "BloomShield — a response-timing and production-loss decision layer for desalination intakes, built on 13 years of public shore-station records. Research prototype.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" dir="ltr" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: langInitScript }} />
      </head>
      <body>
        <LanguageProvider><WorkspaceNav />{children}</LanguageProvider>
      </body>
    </html>
  );
}
