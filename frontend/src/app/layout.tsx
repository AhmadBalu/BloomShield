import type { Metadata } from "next";
import "@fontsource-variable/manrope";
import "@fontsource/ibm-plex-mono/400.css";
import "@fontsource/ibm-plex-mono/500.css";
import "@fontsource/ibm-plex-mono/600.css";
import "./v4.css";

export const metadata: Metadata = {
  title: "BloomShield v4 — price the bloom, stay ahead of it",
  description:
    "BloomShield v4 turns a harmful algal bloom into a cost number an operator can act on, and sequences a response that never adds lysis. Verified evidence, stated gaps, simulated numbers labelled.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body suppressHydrationWarning>{children}</body>
    </html>
  );
}
