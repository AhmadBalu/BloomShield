"use client";
import { Clock, Info, WarningCircle } from "@phosphor-icons/react";
import {
  bandLabel,
  bandForChl,
  HEADLINE_FORECAST,
  MEASURED_CLIMATOLOGY,
  type Forecast,
} from "@/data/forecast";

const MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"] as const;

const BLOOM_DAYS = MEASURED_CLIMATOLOGY.bloomDaysByMonth as Record<string, number>;
const MAX_BLOOM_DAYS = Math.max(...MONTH_ORDER.map((m) => BLOOM_DAYS[m] ?? 0));

/** Timeline window used for the arrival marker (hours). */
const TIMELINE_HOURS = 12;

/**
 * Forecast alert banner — SIMULATED.
 * Announces an incoming bloom with a lead time and a probability, so the plant
 * can top up chemicals and prepare storage before arrival.
 */
export function ForecastPanel({
  forecast = HEADLINE_FORECAST,
}: {
  forecast?: Forecast;
}) {
  const probabilityPct = Math.round(forecast.probability * 100);
  const confidencePct = Math.round(forecast.confidence * 100);
  const arrivalPct = Math.min(100, (forecast.horizonHours / TIMELINE_HOURS) * 100);
  const chlBand = forecast.band ?? bandForChl(forecast.chlorophyllUgL);
  const arrivalTime = forecast.arrivalIso.slice(11, 16);

  return (
    <section
      className={`forecast-panel panel band-${chlBand}`}
      aria-label="Bloom forecast alert"
    >
      <div className="fc-head">
        <WarningCircle size={24} weight="fill" className="fc-head-icon" />
        <div className="fc-head-text">
          <span className="eyebrow">FORECAST ALERT · SIMULATED</span>
          <strong className="fc-headline">
            BLOOM EXPECTED IN ~{forecast.horizonHours} H
          </strong>
        </div>
        <span className="fc-badge" title="Modelled, not measured">
          SIMULATED
        </span>
      </div>

      <div className="fc-metrics">
        <div className="fc-metric">
          <span>Arrival probability</span>
          <strong>
            P = {probabilityPct}%
          </strong>
          <small>chance it reaches Intake A within {forecast.horizonHours} h</small>
        </div>
        <div className="fc-metric">
          <span>Surrogate agreement</span>
          <strong>{confidencePct}%</strong>
          <small>self-reported, not a calibrated accuracy figure</small>
        </div>
        <div className="fc-metric">
          <span>Chlorophyll-a</span>
          <strong>
            {forecast.chlorophyllUgL}
            <em> µg/L</em>
          </strong>
          <small>
            Category: <b className="fc-band-tag">{bandLabel(chlBand)}</b> ·
            surrogate, not a cell count
          </small>
        </div>
      </div>

      <div className="fc-timeline" aria-label="Arrival timeline">
        <div className="fc-track">
          <span className="fc-track-fill" style={{ width: `${arrivalPct}%` }} />
          <span className="fc-track-marker" style={{ left: `${arrivalPct}%` }}>
            <b>{forecast.horizonHours}h</b>
          </span>
        </div>
        <div className="fc-track-labels">
          <span>now</span>
          <span>
            <Clock size={12} /> {arrivalTime} UTC arrival
          </span>
          <span>+{TIMELINE_HOURS}h</span>
        </div>
      </div>

      {/* MEASURED, not assumed — the team's own 28.8-year Copernicus record for
          this box. This is the strongest fact in the project: the risk is a known
          seasonal window, so pre-positioning is schedulable rather than speculative. */}
      <div className="fc-measured" aria-label="Measured bloom climatology">
        <div className="fc-measured-head">
          <span>Measured bloom window — 28.8 years of satellite record, this site</span>
          <em className="rp-modelled">measured</em>
        </div>
        <div className="fc-months">
          {MONTH_ORDER.map((m) => {
            const n = BLOOM_DAYS[m] ?? 0;
            const h = MAX_BLOOM_DAYS ? Math.max(2, (n / MAX_BLOOM_DAYS) * 34) : 2;
            return (
              <span key={m} className={`fc-month ${n === 0 ? "zero" : ""} ${n >= 50 ? "peak" : ""}`}>
                <i style={{ height: `${n === 0 ? 2 : h}px` }} />
                <b>{m}</b>
                <u>{n}</u>
              </span>
            );
          })}
        </div>
        <p className="fc-measured-note">
          <b>Above 5 µg/L</b>, every bloom day in 28.8 years falls in{" "}
          <b>Nov–Apr</b>, peaking in <b>February</b>; <b>May–October records zero at
          that threshold</b>. A weak Jun–Oct signal appears only near the detection
          floor (≤1 µg/L) — and published work on this sea reports a second summer
          bloom, so we state ours as <b>threshold-dependent</b>, not absolute.
          Events are short — median <b>1 day</b> (longest 13) — so the decision
          window is days, and latency is the cost. Base rate above 5 µg/L:{" "}
          <b>{MEASURED_CLIMATOLOGY.baseRate[2].daysPct}%</b> of observed days, about{" "}
          <b>{MEASURED_CLIMATOLOGY.baseRate[2].eventsPerYear} events/year</b> — so an
          imminent-bloom alert is an <b>uncommon, high-information state</b>, not a
          routine one. (Note: this is the unconditional day-frequency, not a
          forecast skill figure; the two are different quantities and we do not
          conflate them.)
          Highest single-pixel value on record:{" "}
          <b>{MEASURED_CLIMATOLOGY.recordUgL} µg/L</b> ({MEASURED_CLIMATOLOGY.recordDate}).
          Source: {MEASURED_CLIMATOLOGY.source}.
        </p>
      </div>

      <p className="fc-why">
        <strong>Why this matters:</strong> a raw forecast stops here. The lead
        time is what lets the plant <em>top up chemicals, clear storage and
        roster the shift</em> before the bloom arrives. The cost driver is
        response latency — not membrane destruction. Shuqaiq, Saudi Red Sea,
        Aug 2021: the entire RO production system was suspended and ~28% of
        daily production was lost, with the cause recorded as pretreatment
        clogging (Desal. Water Treat. 252 (2022)) — the loss was production,
        chemicals and pretreatment overload.
      </p>

      <div className="fc-caveats">
        <span className="fc-caveat">
          <Info size={12} /> Modelled forecast — not a measurement.
        </span>
        <span className="fc-caveat">
          <Info size={12} /> No verified marine-HAB forecast accuracy is claimed;
          we hold no marine-HAB skill figure.
        </span>
        <span className="fc-caveat">
          <Info size={12} /> {forecast.speciesNote}
        </span>
      </div>
    </section>
  );
}