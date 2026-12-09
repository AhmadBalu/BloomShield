"use client";

import { useI18n } from "@/lib/i18n";

import { useEffect, useRef, useState } from "react";
import { DAYS, META } from "./data";
import MapPanel from "./MapPanel";


export default function Scenario() {
  const { t, lang } = useI18n();
  const fmtDate = (iso: string) => new Date(iso + "T12:00:00Z").toLocaleDateString(
    lang === "ar" ? "ar-SA-u-ca-gregory" : "en-GB", { day: "numeric", month: "short", timeZone: "UTC" }
  );
  const [i, setI] = useState(8); // 7 Nov, the alert day
  const [playing, setPlaying] = useState(false);
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const day = DAYS[i];
  const alerted = day.p >= META.operatingPoint;
  const level: "quiet" | "alert" | "bloom" = day.bloom ? "bloom" : alerted ? "alert" : "quiet";

  useEffect(() => {
    if (!playing) {
      if (timer.current) clearInterval(timer.current);
      return;
    }
    timer.current = setInterval(() => {
      setI((v) => {
        if (v >= DAYS.length - 1) {
          setPlaying(false);
          return v;
        }
        return v + 1;
      });
    }, 900);
    return () => {
      if (timer.current) clearInterval(timer.current);
    };
  }, [playing]);

  const W = 640, Hh = 210, padX = 8, padY = 10;
  const top = 0.55;
  const x = (k: number) => padX + (k / (DAYS.length - 1)) * (W - padX * 2);
  const y = (p: number) => Hh - padY - (Math.min(p, top) / top) * (Hh - padY * 2);
  const line = DAYS.map((d, k) => `${k === 0 ? "M" : "L"}${x(k).toFixed(1)},${y(d.p).toFixed(1)}`).join(" ");
  const area = `${line} L${x(DAYS.length - 1).toFixed(1)},${Hh - padY} L${x(0).toFixed(1)},${Hh - padY} Z`;

  return (
    <section className="sc">
      <div className="sc-mapwrap">
        <MapPanel level={level} chl={day.chl} thr={day.thr} />
        <div className={`sc-overlay ${level}`}>
          <div className="sc-odate">{fmtDate(day.d)} 2025</div>
          <div className="sc-op">
            {(day.p * 100).toFixed(day.p < 0.01 ? 2 : 0)}
            <span>%</span>
          </div>
          <div className="sc-ocap">
            {day.bloom
              ? t("workspace.closed")
              : t("workspace.nextSeven")}
          </div>
          <div className={`sc-chip ${level}`}>
            {day.bloom ? t("workspace.bloomDay") : alerted ? t("workspace.alertOpen") : t("workspace.quietDay")}
          </div>
        </div>
        <div className="sc-placard">{t("workspace.eventPlace")}</div>
        <div className="sc-maplegend"><i /> {t("workspace.schematic")}</div>
      </div>

      <div className="sc-controls">
        <button className="sc-play" onClick={() => setPlaying((v) => !v)}>
          {playing ? t("workspace.pause") : t("workspace.play")}
        </button>
        <button className="sc-step" aria-label={t("workspace.previous")}
                onClick={() => { setPlaying(false); setI((v) => Math.max(0, v - 1)); }}>{lang === "ar" ? "›" : "‹"}</button>
        <button className="sc-step" aria-label={t("workspace.next")}
                onClick={() => { setPlaying(false); setI((v) => Math.min(DAYS.length - 1, v + 1)); }}>{lang === "ar" ? "‹" : "›"}</button>
        <input
          className="sc-range"
          type="range"
          min={0}
          max={DAYS.length - 1}
          value={i}
          onChange={(e) => { setPlaying(false); setI(Number(e.target.value)); }}
          aria-label={t("workspace.day")}
        />
        <span className="sc-count">{i + 1} / {DAYS.length}</span>
      </div>

      <div className="sc-row">
        <div className="sc-chart">
          <div className="sc-chart-head">
            <span>{t("workspace.dailyRisk")}</span>
            <span className="sc-legend"><i className="k-alert" /> {t("workspace.operatingPoint")}</span>
          </div>
          <svg viewBox={`0 0 ${W} ${Hh}`} className="sc-area" preserveAspectRatio="none">
            <line x1={padX} x2={W - padX} y1={y(META.operatingPoint)} y2={y(META.operatingPoint)}
                  stroke="#c96442" strokeWidth="1" strokeDasharray="5 4" vectorEffect="non-scaling-stroke" />
            <path d={area} fill="rgba(201,100,66,0.12)" />
            <path d={line} fill="none" stroke="#c96442" strokeWidth="2" vectorEffect="non-scaling-stroke" />
            <circle cx={x(i)} cy={y(day.p)} r="4.5" fill="#c96442" stroke="#fff" strokeWidth="1.5" />
            <text x={x(8)} y={Hh - 4} textAnchor="middle" className="sc-svgtext">{t("workspace.alertDate")}</text>
            <text x={x(15)} y={y(0.35)} textAnchor="middle" className="sc-svgtext">{t("workspace.onsetDate")}</text>
          </svg>
          <div className="sc-xaxis">
            <span>{fmtDate(DAYS[0].d)}</span>
            <span>{fmtDate(DAYS[6].d)}</span>
            <span>{fmtDate(DAYS[12].d)}</span>
            <span>{fmtDate(DAYS[18].d)}</span>
          </div>
          <p className="sc-note">{lang === "ar" ? day.noteAr : day.note}</p>
          {day.action && <p className="sc-action">{lang === "ar" ? day.actionAr : day.action}</p>}
        </div>

      </div>

      <ol className="sc-log">
        {DAYS.map((d, k) => (
          <li key={d.d} className={`${k === i ? "on" : ""} ${d.bloom ? "bloom" : d.p >= META.operatingPoint ? "alert" : ""}`}>
            <button onClick={() => { setPlaying(false); setI(k); }}>
              <span className="sc-log-date">{fmtDate(d.d)}</span>
              <span className="sc-log-p">{(d.p * 100).toFixed(d.p < 0.01 ? 2 : 0)}%</span>
              <span className="sc-log-bar"><i style={{ width: `${Math.min(100, d.p * 100)}%` }} /></span>
              <span className="sc-log-chl">{d.chl.toFixed(1)} {t("workspace.concentration")}</span>
            </button>
          </li>
        ))}
      </ol>
    </section>
  );
}
