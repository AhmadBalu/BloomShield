"use client";

import { useI18n } from "@/lib/i18n";
import Scenario from "./Scenario";

export default function DemoPage() {
  const { t } = useI18n();
  const stats: [string, string][] = [
    [t("workspace.sixDaysShort"), t("workspace.firstAlert")],
    ["99%", t("workspace.peakChance")],
    ["44.1 µg/L", t("workspace.peakChl")],
    ["9%", t("workspace.operatingLabel")],
  ];

  return (
    <main className="wrap">
      <style>{`
        .sc { margin-top: 26px; }
        .sc-mapwrap { position:relative; height:430px; border:1px solid var(--line);
          border-radius:var(--radius); overflow:hidden; background:var(--panel-soft); }
        .sc-map { position:absolute; inset:0; z-index:0; background:#eceae3; }
        .pier-pin span { display:block; width:26px; height:26px; }
        .pier-pin span i { display:block; width:14px; height:14px; margin:6px; border-radius:50%;
          background:var(--c); box-shadow:0 0 0 5px rgba(201,100,66,.22), 0 0 0 1px rgba(0,0,0,.15); }
        .sc-overlay { position:absolute; top:18px; left:18px; z-index:500; min-width:196px;
          background:rgba(255,255,255,.95); backdrop-filter:blur(8px); border:1px solid var(--line);
          border-radius:12px; padding:16px 18px 15px; }
        .sc-odate { font-size:12px; letter-spacing:.09em; text-transform:uppercase; color:var(--muted); }
        .sc-op { font-size:46px; font-weight:600; letter-spacing:-1.6px; line-height:1.05;
          font-variant-numeric:tabular-nums; margin-top:4px; }
        .sc-op span { font-size:18px; font-weight:400; color:var(--muted); letter-spacing:0; margin-left:2px; }
        .sc-ocap { font-size:11.5px; color:var(--muted); line-height:1.4; max-width:170px; margin-bottom:10px; }
        .sc-overlay.alert .sc-op { color:var(--accent); }
        .sc-overlay.bloom .sc-op { color:var(--red); }
        .sc-chip { display:inline-block; font-size:10.5px; letter-spacing:.09em; text-transform:uppercase;
          padding:4px 9px; border-radius:999px; border:1px solid var(--line-strong); color:var(--muted); }
        .sc-chip.alert { border-color:var(--accent); color:var(--accent); background:var(--accent-soft); }
        .sc-chip.bloom { border-color:var(--red); color:var(--red); background:#f7e7e5; }
        .sc-placard { position:absolute; bottom:14px; left:18px; z-index:500; font-size:10.5px;
          letter-spacing:.1em; text-transform:uppercase; color:var(--text-soft);
          background:rgba(255,255,255,.92); padding:5px 10px; border-radius:6px; border:1px solid var(--line); }
        .sc-controls { display:flex; align-items:center; gap:16px; margin:16px 0 0; flex-wrap:wrap; }
        .sc-play { font:inherit; font-size:13px; padding:9px 16px; border-radius:999px;
          border:1px solid var(--line-strong); background:var(--panel); color:var(--text); cursor:pointer; }
        .sc-play:hover { border-color:var(--accent); color:var(--accent); }
        .sc-step { width:34px; height:34px; border-radius:50%; border:1px solid var(--line-strong);
          background:var(--panel); color:var(--text-soft); font-size:17px; line-height:1; cursor:pointer;
          display:grid; place-items:center; }
        .sc-step:hover { border-color:var(--accent); color:var(--accent); }
        .sc-range { flex:1; min-width:200px; accent-color:var(--accent); }
        .sc-count { font-size:12px; color:var(--muted); font-variant-numeric:tabular-nums; }
        .sc-row { display:grid; grid-template-columns:1fr; gap:18px; margin-top:20px; }
        @media (max-width:980px){ .sc-row{ grid-template-columns:1fr; } .sc-mapwrap{ height:360px; } }
        .sc-chart { background:var(--panel); border:1px solid var(--line); border-radius:var(--radius); padding:20px 22px; }
        .sc-chart-head { display:flex; justify-content:space-between; align-items:center; gap:10px;
          font-size:11px; letter-spacing:.09em; text-transform:uppercase; color:var(--muted); }
        .sc-legend { display:flex; align-items:center; gap:6px; text-transform:none; letter-spacing:0; font-size:11.5px; }
        .k-alert { width:14px; height:0; border-top:2px dashed var(--accent); display:inline-block; }
        .sc-area { width:100%; height:196px; margin-top:10px; display:block; }
        .sc-svgtext { font-size:10px; fill:var(--muted); }
        .sc-xaxis { display:flex; justify-content:space-between; font-size:10.5px; color:var(--muted); margin-top:2px; }
        .sc-note { font-size:14px; color:var(--text-soft); margin:14px 0 0; }
        .sc-action { font-size:13px; margin:12px 0 0; padding:11px 13px; border-inline-start:2px solid var(--accent);
          background:var(--accent-soft); border-radius:0 8px 8px 0; color:var(--text-soft); }
        .sc-maplegend { position:absolute; top:18px; right:18px; z-index:500; display:flex; align-items:center; gap:7px;
          font-size:10.5px; letter-spacing:.04em; color:var(--text-soft); background:rgba(255,255,255,.92);
          border:1px solid var(--line); border-radius:999px; padding:5px 11px; max-width:230px; line-height:1.3; }
        .sc-maplegend i { width:9px; height:9px; border-radius:50%; background:var(--accent); opacity:.55; flex:none; }
        .sc-log { list-style:none; padding:0; margin:22px 0 0; border-top:1px solid var(--line); }
        .sc-log li { border-bottom:1px solid var(--line); }
        .sc-log button { width:100%; display:grid; grid-template-columns:70px 62px 1fr 84px; gap:14px;
          align-items:center; padding:8px 4px; background:none; border:0; font:inherit; cursor:pointer;
          color:var(--muted); font-variant-numeric:tabular-nums; text-align:start; }
        .sc-log li.on button { background:var(--panel-soft); color:var(--text); }
        .sc-log li.alert button .sc-log-p { color:var(--accent); font-weight:600; }
        .sc-log li.bloom button .sc-log-p { color:var(--red); font-weight:600; }
        .sc-log-date { font-size:12.5px; }
        .sc-log-p { font-size:13px; }
        .sc-log-bar { height:4px; background:var(--panel-soft); border-radius:3px; overflow:hidden; }
        .sc-log-bar i { display:block; height:100%; background:var(--line-strong); }
        .sc-log li.alert .sc-log-bar i { background:var(--accent); }
        .sc-log li.bloom .sc-log-bar i { background:#8c4b42; }
        .sc-log-chl { font-size:12px; text-align:right; }
        .note-box { border:1px solid var(--line-strong); background:var(--panel-soft);
          border-radius:var(--radius); padding:18px 22px; font-size:12.5px; color:var(--muted); line-height:1.65; }
        @media (max-width:640px) {
          .sc-mapwrap { display:grid; grid-template-rows:240px auto auto; height:auto; }
          .sc-map { position:relative; grid-row:1; }
          .sc-placard { top:10px; bottom:auto; left:10px; }
          .sc-overlay { position:static; grid-row:2; min-width:0; border:0; border-radius:0; }
          .sc-maplegend { position:static; grid-row:3; max-width:none; border:0; border-radius:0; padding:8px 18px; }
          .sc-op { font-size:38px; }
          .sc-ocap { max-width:none; }
          .sc-step { width:44px; height:44px; }
        }
      `}</style>

      <div className="top">
        <div>
          <div className="brand">
            <h1 className="title">{t("workspace.sixDays")}</h1>
            <span className="tag">{t("workspace.scenario")}</span>
          </div>
          <p className="sub">
            {t("workspace.scenarioIntro")}
          </p>
        </div>

      </div>

      <p style={{ fontSize: 16, color: "var(--text-soft)", maxWidth: 720, margin: 0 }}>
        {t("workspace.eventIntro")}
      </p>

      <div style={{ display: "flex", gap: 40, flexWrap: "wrap", margin: "22px 0 0" }}>
        {stats.map(([v, l]) => (
          <div key={l}>
            <div style={{ fontSize: 22, fontWeight: 600, letterSpacing: "-0.4px",
                          fontVariantNumeric: "tabular-nums" }}>{v}</div>
            <div style={{ fontSize: 11.5, color: "var(--muted)" }}>{l}</div>
          </div>
        ))}
      </div>

      <Scenario />

      <h2 className="replay-lead">{t("workspace.leadTime")}</h2>
      <div className="grid g3">
        <div className="card">
          <h4>{t("workspace.pretreatment")}</h4>
          <p className="small">
            {t("workspace.pretreatmentBody")}
          </p>
        </div>
        <div className="card">
          <h4>{t("workspace.water")}</h4>
          <p className="small">
            {t("workspace.waterBody")}
          </p>
        </div>
        <div className="card">
          <h4>{t("workspace.decision")}</h4>
          <p className="small">
            {t("workspace.decisionBody")}
          </p>
        </div>
      </div>

      <div className="note-box" style={{ marginTop: 26 }}>
        <strong style={{ color: "var(--text-soft)" }}>{t("workspace.eventLimits")}</strong>{" "}
        {t("workspace.eventLimitsBody")}
      </div>

      <p className="small" style={{ marginTop: 22 }}>
        {t("workspace.eventSource")}
      </p>
    </main>
  );
}
