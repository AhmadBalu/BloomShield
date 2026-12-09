"use client";

import { useI18n } from "@/lib/i18n";

import { useMemo, useState } from "react";

export type BloomEvent = {
  start: string; end: string; days: number; peak: number; mean: number;
  tier: "MAJOR" | "MEDIUM" | "SMALL"; month: number; exceed_p90: number; peak_date: string;
};
export type SiteHistory = {
  name: string; network: string; lat: number; lon: number;
  stats: {
    record_days: number; from: string; to: string; events: number;
    by_tier: Record<string, number>; by_year: Record<string, number>;
    by_month: Record<string, number>; max_chl: number; p90_by_month: Record<string, number>;
  };
  events: BloomEvent[];
};

const MONTHS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"];

export function BloomHistory({ sites, defaultSite = "newport" }: { sites: Record<string, SiteHistory>; defaultSite?: string }) {
  const { t, lang } = useI18n();
  const [siteKey, setSiteKey] = useState(defaultSite);
  const [tierFilter, setTierFilter] = useState<"ALL" | "MAJOR" | "MEDIUM" | "SMALL">("ALL");
  const [limit, setLimit] = useState(25);
  const tierLabels = { ALL: t("workspace.allEvents"), MAJOR: t("workspace.majorTier"), MEDIUM: t("workspace.mediumTier"), SMALL: t("workspace.smallTier") };
  const site = sites[siteKey];

  const events = useMemo(
    () => site.events.filter((e) => tierFilter === "ALL" || e.tier === tierFilter),
    [site, tierFilter]
  );
  const years = useMemo(() => Object.keys(site.stats.by_year).sort(), [site]);
  const maxYear = Math.max(1, ...Object.values(site.stats.by_year));
  const maxMonth = Math.max(1, ...Object.values(site.stats.by_month));

  return (
    <div className="grid" style={{ gap: 18 }}>
      <div className="card">
        <h3>{t("workspace.record")}</h3>
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap", alignItems: "center" }}>
          <select aria-label={lang === "ar" ? "محطة الرصد" : "Monitoring station"} value={siteKey} onChange={(e) => setSiteKey(e.target.value)}
                  style={{ padding: "7px 10px", borderRadius: 8, border: "1px solid var(--line-strong)", background: "#fff", fontFamily: "inherit", fontSize: 13 }}>
            {Object.entries(sites).map(([k, v]) => <option key={k} value={k}>{v.name}</option>)}
          </select>
          {(["ALL", "MAJOR", "MEDIUM", "SMALL"] as const).map((tier) => (
            <button key={tier} className="tab" style={{ borderBottomColor: tierFilter === tier ? "var(--accent)" : "transparent", color: tierFilter === tier ? "var(--text)" : "var(--muted)" }}
                    onClick={() => setTierFilter(tier)}>{tierLabels[tier]}</button>
          ))}
        </div>
        <div className="pills" style={{ marginTop: 14 }}>
          <span className="pill">{site.stats.record_days.toLocaleString()} {t("workspace.recordDays")}</span>
          <span className="pill"><bdi dir="ltr">{site.stats.from} → {site.stats.to}</bdi></span>
          <span className="pill">{site.stats.events} {t("workspace.periods")}</span>
          <span className="pill">{t("workspace.peakEver")} {site.stats.max_chl} {t("workspace.concentration")}</span>
          <span className="pill">{t("workspace.major")} {site.stats.by_tier.MAJOR ?? 0} {t("workspace.mediumCount")} {site.stats.by_tier.MEDIUM ?? 0} {t("workspace.smallCount")} {site.stats.by_tier.SMALL ?? 0}</span>
        </div>
        <p className="small" style={{ marginTop: 12 }}>
          {t("workspace.recordDefinition")}
        </p>
      </div>

      <div className="split">
        <div className="card" style={{ overflow: "hidden" }}>
          <h3>{t("workspace.events")}{events.length})</h3>
          <div style={{ maxHeight: 460, overflowY: "auto" }}>
            <div className="tablewrap">
<table>
              <thead>
                <tr><th>{t("workspace.start")}</th><th>{t("workspace.end")}</th><th>{t("workspace.days")}</th><th>{t("workspace.peakColumn")}</th><th>{t("workspace.meanColumn")}</th><th>{t("workspace.p90")}</th><th>{t("workspace.tier")}</th></tr>
              </thead>
              <tbody>
                {events.slice(0, limit).map((e) => (
                  <tr key={e.start}>
                    <td className="mono">{e.start}</td>
                    <td className="mono">{e.end}</td>
                    <td>{e.days}</td>
                    <td style={{ fontWeight: 600 }}>{e.peak}</td>
                    <td>{e.mean}</td>
                    <td>{e.exceed_p90}×</td>
                    <td><span className={`badge ${e.tier.toLowerCase()}`}>{tierLabels[e.tier]}</span></td>
                  </tr>
                ))}
              </tbody>
            </table>
            </div>
          </div>
          {events.length > limit && (
            <button className="refresh" style={{ marginTop: 14 }} onClick={() => setLimit(limit + 25)}>
              {t("workspace.showMore")}{events.length - limit} {t("workspace.remaining")}
            </button>
          )}
        </div>

        <div className="grid" style={{ gap: 18, alignContent: "start" }}>
          <div className="card">
            <h3>{t("workspace.annualEvents")}</h3>
            <div className="bars">
              {years.map((y) => (
                <div key={y} style={{ height: `${(site.stats.by_year[y] / maxYear) * 100}%` }}
                     title={`${y}: ${site.stats.by_year[y]} events`}>
                  <span>{y.slice(2)}</span>
                </div>
              ))}
            </div>
            <div style={{ height: 22 }} />
          </div>
          <div className="card">
            <h3>{t("workspace.monthlyEvents")}</h3>
            <div className="bars">
              {MONTHS.map((m, i) => (
                <div key={i} style={{ height: `${((site.stats.by_month[String(i + 1)] ?? 0) / maxMonth) * 100}%` }}
                     title={`${m}: ${site.stats.by_month[String(i + 1)] ?? 0} events`}>
                  <span>{lang === "ar" ? i + 1 : m}</span>
                </div>
              ))}
            </div>
            <div style={{ height: 22 }} />
            <p className="small">{t("workspace.monthlyThresholds")} {Object.entries(site.stats.p90_by_month).map(([m, v]) => `${m}:${v}`).join(" · ")} {t("workspace.concentration")}</p>
          </div>
        </div>
      </div>
    </div>
  );
}