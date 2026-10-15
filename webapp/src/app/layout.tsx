import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "BloomShield — Newport Beach / Carlsbad",
  description:
    "Live harmful algal bloom onset forecast for the Carlsbad desalination plant corridor, built on 13 years of SCCOOS pier data. Research prototype.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}