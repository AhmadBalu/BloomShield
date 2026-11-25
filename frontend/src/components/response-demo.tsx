"use client";
import { useMemo, useState } from "react";
import { CheckCircle, Info, Warning } from "@phosphor-icons/react";
import {
  RESPONSES,
  SCENARIOS,
  type ResponseKey,
  type ScenarioKey,
} from "@/data/bloomshield";
import { useI18n } from "@/lib/i18n";

export function ResponseDemo() {
  const { t } = useI18n();
  const [scenarioKey, setScenarioKey] = useState<ScenarioKey>("warning");
  const [choice, setChoice] = useState<ResponseKey>("capture");

  const scenario = useMemo(
    () => SCENARIOS.find((s) => s.key === scenarioKey) ?? SCENARIOS[2],
    [scenarioKey],
  );
  const chosen = useMemo(
    () => RESPONSES.find((r) => r.key === choice) ?? RESPONSES[2],
    [choice],
  );

  const isRecommended = chosen.key === scenario.recommended;
  const verdict = chosen.naive
    ? t("demo.verdictNaive")
    : isRecommended
      ? t("demo.verdictMatch")
      : t("demo.verdictOther");

  return (
    <section className="section" id="demo">
      <div className="wrap">
        <div className="section-head">
          <span className="eyebrow">{t("demo.eyebrow")}</span>
          <h2>{t("demo.title")}</h2>
          <p>{t("demo.lede")}</p>
        </div>

        <div className="demo">
          <div className="demo-col">
            <span className="demo-label">{t("demo.step1")}</span>
            <div className="seg" role="radiogroup" aria-label={t("demo.bloomConditions")}>
              {SCENARIOS.map((s) => (
                <button
                  key={s.key}
                  type="button"
                  role="radio"
                  aria-checked={s.key === scenarioKey}
                  className={`seg-btn ${s.key === scenarioKey ? "on" : ""}`}
                  onClick={() => setScenarioKey(s.key)}
                >
                  {t(`scen.${s.key}.label`)}
                </button>
              ))}
            </div>

            <div className="risk-meter">
              <div className="risk-meter-top">
                <span>{t("demo.intakeRisk")}</span>
                <strong>{scenario.risk}%</strong>
              </div>
              <div className="risk-track">
                <span style={{ width: `${scenario.risk}%` }} />
              </div>
              <p className="demo-note">{t(`scen.${scenario.key}.note`)}</p>
            </div>

            <div className="rec">
              <Info size={15} weight="duotone" />
              <span>
                {t("demo.recommend")}{" "}
                <strong>{t(`resp.${scenario.recommended}.name`)}</strong>
              </span>
            </div>
          </div>

          <div className="demo-col">
            <span className="demo-label">{t("demo.step2")}</span>
            <div className="choice-list" role="radiogroup" aria-label={t("demo.response")}>
              {RESPONSES.map((r) => (
                <button
                  key={r.key}
                  type="button"
                  role="radio"
                  aria-checked={r.key === choice}
                  className={`choice ${r.key === choice ? "on" : ""} ${r.naive ? "naive" : ""}`}
                  onClick={() => setChoice(r.key)}
                >
                  <span className="choice-num">{r.n}</span>
                  <span className="choice-body">
                    <strong>{t(`resp.${r.key}.name`)}</strong>
                    <small>{t(`resp.${r.key}.tagline`)}</small>
                  </span>
                  <span className="choice-radio" aria-hidden="true" />
                </button>
              ))}
            </div>
          </div>

          <div className="demo-col demo-outcome">
            <span className="demo-label">{t("demo.step3")}</span>

            <div className="outcome">
              <div className="outcome-row">
                <span className="outcome-name">{t("demo.tepOut")}</span>
                <span className={`outcome-val ${barTone(chosen.tepToMembrane, true)}`}>
                  {chosen.tepToMembrane}%
                </span>
              </div>
              <div className="bar">
                <span
                  className={`bar-fill ${barTone(chosen.tepToMembrane, true)}`}
                  style={{ width: `${chosen.tepToMembrane}%` }}
                />
              </div>
            </div>

            <div className="outcome">
              <div className="outcome-row">
                <span className="outcome-name">{t("demo.prodOut")}</span>
                <span className={`outcome-val ${barTone(chosen.uptime, false)}`}>
                  {chosen.uptime}%
                </span>
              </div>
              <div className="bar">
                <span
                  className={`bar-fill ${barTone(chosen.uptime, false)}`}
                  style={{ width: `${chosen.uptime}%` }}
                />
              </div>
            </div>

            <div className={`verdict ${chosen.naive ? "bad" : isRecommended ? "good" : "neutral"}`}>
              {chosen.naive ? (
                <Warning size={16} weight="fill" />
              ) : isRecommended ? (
                <CheckCircle size={16} weight="fill" />
              ) : (
                <Info size={16} weight="duotone" />
              )}
              <p>{verdict}</p>
            </div>

            <p className="demo-note">
              {t("demo.lysis1")} <strong>{t(`resp.${chosen.key}.lysis`)}</strong>
              {t("demo.lysis2")}
            </p>
          </div>
        </div>

        <p className="demo-disclaimer">{t("demo.disclaimer")}</p>
      </div>
    </section>
  );
}

function barTone(value: number, lowerIsBetter: boolean) {
  const good = lowerIsBetter ? value <= 30 : value >= 80;
  const bad = lowerIsBetter ? value >= 60 : value <= 50;
  if (good) return "good";
  if (bad) return "bad";
  return "mid";
}
