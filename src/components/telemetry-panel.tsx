"use client";
import {
  ArrowDownRight,
  ArrowUpRight,
  BatteryHigh,
  Broadcast,
  Cpu,
  Sun,
  Waveform,
} from "@phosphor-icons/react";
import { FRAMES, SENSORS, SITE } from "@/data/scenario";
import { dutyStage } from "@/lib/replay";
import type { OperationsSnapshot, ReplayState } from "@/types/operations";
import {
  DataRow,
  formatTime,
  PanelHeading,
  SourceBadge,
  Sparkline,
  Tag,
} from "./ui";
export function TelemetryPanel({
  snapshot,
  detailed = false,
}: {
  snapshot: OperationsSnapshot;
  detailed?: boolean;
}) {
  return (
    <section className={`telemetry-section ${detailed ? "detailed" : ""}`}>
      <PanelHeading
        title="Local water conditions"
        subtitle="BS-01 sensor telemetry · reference ranges are demo baselines"
      >
        <SourceBadge status={snapshot.buoy.status} />
      </PanelHeading>
      <div className="sensor-grid">
        {SENSORS.map((sensor) => {
          const value = snapshot.buoy.data?.[sensor.key],
            abnormal =
              value !== undefined &&
              (value < sensor.range[0] || value > sensor.range[1]);
          const baseline = FRAMES[0].sensors[sensor.key],
            delta = value === undefined ? null : value - baseline;
          return (
            <article
              className={`sensor-card ${abnormal ? "abnormal" : ""}`}
              key={sensor.key}
            >
              <div className="sensor-title">
                <span>{sensor.short}</span>
                <span className={`sensor-condition ${abnormal ? "warn" : ""}`}>
                  {value === undefined
                    ? "NO DATA"
                    : abnormal
                      ? "ANOMALY"
                      : "NORMAL"}
                </span>
              </div>
              <div className="sensor-reading">
                <strong>
                  {value === undefined ? "—" : value.toFixed(sensor.decimals)}
                </strong>
                <span>{sensor.unit}</span>
              </div>
              <Sparkline
                values={snapshot.history[sensor.key]}
                color={abnormal ? "#f2af65" : sensor.color}
                large={detailed}
                label={`${sensor.name} simulated trend`}
              />
              <div className="sensor-footer">
                {delta !== null ? (
                  <>
                    <span>
                      {delta >= 0 ? (
                        <ArrowUpRight size={13} />
                      ) : (
                        <ArrowDownRight size={13} />
                      )}{" "}
                      {Math.abs(delta).toFixed(sensor.decimals)} {sensor.unit}{" "}
                      from baseline
                    </span>
                    {detailed && <small>Demo sequence</small>}
                  </>
                ) : (
                  <span>Awaiting telemetry connection</span>
                )}
              </div>
              {detailed && (
                <div className="reference-range">
                  Demo reference: {sensor.range.join("–")} {sensor.unit}
                </div>
              )}
            </article>
          );
        })}
      </div>
    </section>
  );
}
export function BuoyView({
  snapshot,
  state,
}: {
  snapshot: OperationsSnapshot;
  state: ReplayState;
}) {
  const data = snapshot.buoy.data;
  return (
    <>
      <div className="buoy-overview panel">
        <div className="buoy-identity">
          <div className="hardware-emblem">
            <Broadcast size={68} weight="duotone" />
          </div>
          <div>
            <span className="eyebrow">SINGLE INTEGRATED SMART BUOY</span>
            <h2>BloomShield Unit BS-01</h2>
            <p>Solar-powered sensing and localized intake response</p>
            <Tag tone={data ? "normal" : "watch"}>
              {data ? "Operational · simulated" : "Unavailable"}
            </Tag>
          </div>
        </div>
        <div className="buoy-facts">
          <DataRow label="GPS location">
            {SITE.buoy[0]}° N, {SITE.buoy[1]}° E
          </DataRow>
          <DataRow label="Deployment">Intake A · illustrative position</DataRow>
          <DataRow label="Latest telemetry">
            {formatTime(snapshot.buoy.observedAt)}
          </DataRow>
          <DataRow label="Source">
            <SourceBadge status={snapshot.buoy.status} />
          </DataRow>
        </div>
      </div>
      <div className="hardware-grid">
        {[
          {
            icon: BatteryHigh,
            title: "Battery reserve",
            value: data ? `${data.battery}%` : "—",
            note: "Solar + battery system",
          },
          {
            icon: Sun,
            title: "Solar charging",
            value: data ? `${data.solarWatts} W` : "—",
            note: data ? "Charging · simulated" : "No observation",
          },
          {
            icon: Cpu,
            title: "Controller",
            value: data ? data.controller : "Unavailable",
            note: "Local logging and trigger logic",
          },
          {
            icon: Waveform,
            title: "Ultrasonic transducer",
            value: data
              ? state.treatment === "stopped"
                ? "STOPPED"
                : dutyStage(state)
              : "Unavailable",
            note: "Operator-authorized only",
          },
        ].map((item) => (
          <article className="panel hardware-card" key={item.title}>
            <item.icon size={23} />
            <span>{item.title}</span>
            <strong>{item.value}</strong>
            <p>{item.note}</p>
          </article>
        ))}
      </div>
      <TelemetryPanel snapshot={snapshot} detailed />
      <div className="engineering-note">
        <ShieldNote />{" "}
        <p>
          BS-01 measures dissolved oxygen, pH, temperature, and turbidity.
          Chlorophyll-a comes from regional satellite observations. Sensor
          biofouling mitigation, marine housing, telemetry choice, and acoustic
          parameters remain engineering work.
        </p>
      </div>
    </>
  );
}
function ShieldNote() {
  return <Cpu size={21} />;
}
