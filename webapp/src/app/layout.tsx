import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "BloomShield — bloom early warning for desalination intakes",
  description:
    "BloomShield — a response-timing and production-loss decision layer for desalination intakes, built on 13 years of public shore-station records. Research prototype.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}