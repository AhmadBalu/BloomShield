"use client";
import { useState } from "react";
import {
  ArrowRight,
  Camera,
  CheckCircle,
  Clock,
  Crosshair,
  Info,
  MagnifyingGlass,
  MapPin,
  Question,
  ShieldWarning,
  Users,
} from "@phosphor-icons/react";
import { RESPONSES } from "@/data/bloomshield";
import {
  CALL_THRESHOLD,
  PHOTO_CONFIDENCE_LABEL,
  PHOTO_CONFIDENCE_SUBLABEL,
  PHOTO_NOT_LAB_CONFIRMATION,
  PHOTO_PROPOSAL_NOTE,
  PHOTO_REPORTS,
  type PhotoReport,
  type ReportLevel,
} from "@/data/photo-reports";
import { SourceBadge } from "./ui";

const LEVEL_COPY: Record<ReportLevel, string> = {
  bloom: "BLOOM",
  no_bloom: "NO BLOOM",
  uncertain: "UNCERTAIN",
};

/**
 * Community photo identification — SIMULATED.
 *
 * A fisher, boat crew, intake operator or coastal resident photographs
 * discoloured water; an image classifier returns a taxon call that drives the
 * species-aware response selection. Satellites give chlorophyll but no species,
 * a buoy gives point chemistry but no area — the species is what decides which
 * response is correct, so a cheap, area-wide, taxon-level photo is worth having.
 *
 * Every figure is simulated; no classifier is trained, hosted or running. The
 * confidence value is a SELF-REPORTED model output and is never presented as a
 * calibrated accuracy figure (same discipline as the forecast panel's
 * "Surrogate agreement" field). Where the classifier is not confident, the
 * report renders as UNCERTAIN and asks for a sample — it does not invent an
 * answer, propose no physical device, and make no novelty claim.
 */
export function PhotoDetectionPanel() {
  const [index, setIndex] = useState(0);
  const report: PhotoReport = PHOTO_REPORTS[index];
  const response =
    report.recommended != null
      ? RESPONSES.find((r) => r.key === report.recommended)
      : undefined;

  return (
    <section
      className={`photo-panel panel level-${report.level}`}
      aria-label="Community photo bloom identification"
    >
      <div className="panel-heading photo-heading">
        <div>
          <span className="eyebrow">COMMUNITY REPORT · PHOTO TAXON CALL</span>
          <h2>
            <Camera size={18} weight="duotone" /> Photo-identified bloom taxon
          </h2>
          <p>
            A phone photo is cheap, area-wide and taxon-level — the species call
            that picks the right response.
          </p>
        </div>
        <SourceBadge status="DEMO" />
      </div>

      {/* Report switcher — one frame per branch the classifier must resolve. */}
      <div className="pt-switch" role="radiogroup" aria-label="Example community reports">
        {PHOTO_REPORTS.map((r, i) => (
          <button
            key={r.id}
            type="button"
            role="radio"
            aria-checked={i === index}
            className={`pt-switch-btn ${i === index ? "on" : ""} level-${r.level}`}
            onClick={() => setIndex(i)}
          >
            <i className="pt-switch-dot" />
            {r.short}
          </button>
        ))}
      </div>

      <div className="pt-body">
        <figure className="pt-photo" aria-label="Simulated community photo">
          <div className={`pt-frame photo-${report.id}`}>
            <span className="pt-frame-tag">SIMULATED PHOTO</span>
            <span className="pt-frame-icon">
              <Camera size={26} weight="duotone" />
            </span>
            <span className="pt-frame-grid" aria-hidden="true" />
          </div>
          <figcaption className="pt-caption">
            <Crosshair size={12} />
            <span>{report.caption}</span>
          </figcaption>
        </figure>

        <div className="pt-readout">
          <div className="pt-provenance">
            <span className="pt-prov-item">
              <Users size={13} /> {report.reporter}
            </span>
            <span className="pt-prov-item">
              <MapPin size={13} /> {report.location}
            </span>
            <span className="pt-prov-item">
              <Clock size={13} /> {report.freshness}
            </span>
            <span className="pt-prov-item pt-prov-fresh">
              <i className="status-dot" /> provenance: community report ·
              unverified
            </span>
          </div>

          <div className="pt-call">
            <div className="pt-call-head">
              <span className="eyebrow">CLASSIFIER RETURN</span>
              <span className={`pt-level-badge level-${report.level}`}>
                {report.level === "uncertain" ? (
                  <Question size={11} weight="bold" />
                ) : (
                  <CheckCircle size={11} weight="bold" />
                )}
                {LEVEL_COPY[report.level]}
              </span>
            </div>
            <strong className="pt-call-name">{report.callLabel}</strong>
            {report.callGroup && (
              <span className="pt-call-group">{report.callGroup}</span>
            )}
            <p className="pt-call-trait">{report.taxonTrait}</p>
          </div>

          {/* Confidence — SELF-REPORTED model output, never an accuracy figure. */}
          <div className="pt-confidence">
            <div className="pt-conf-row">
              <span>
                {PHOTO_CONFIDENCE_LABEL}{" "}
                <Info size={12} aria-label={PHOTO_CONFIDENCE_SUBLABEL} />
              </span>
              <strong
                className={report.ambiguous ? "pt-conf-low" : "pt-conf-ok"}
              >
                {Math.round(report.confidence * 100)}%
              </strong>
            </div>
            <div className="pt-conf-track">
              <span
                className="pt-conf-fill"
                style={{ width: `${Math.round(report.confidence * 100)}%` }}
              />
              <span
                className="pt-conf-threshold"
                style={{ left: `${Math.round(CALL_THRESHOLD * 100)}%` }}
                title={`call threshold ${Math.round(CALL_THRESHOLD * 100)}% — below it the classifier returns no call`}
              >
                <b>{Math.round(CALL_THRESHOLD * 100)}%</b>
              </span>
            </div>
            <span className="pt-conf-sub">{PHOTO_CONFIDENCE_SUBLABEL}</span>

            <div className="pt-candidates">
              {report.candidates.map((c) => (
                <span key={c.label} className="pt-cand">
                  <span className="pt-cand-label">{c.label}</span>
                  <span className="pt-cand-track">
                    <i style={{ width: `${Math.round(c.score * 100)}%` }} />
                  </span>
                  <b>{Math.round(c.score * 100)}%</b>
                </span>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* How the taxon call connects to the response selection. */}
      <div className={`pt-response ${report.ambiguous ? "ambiguous" : ""}`}>
        <div className="pt-response-head">
          <MagnifyingGlass size={14} />
          <span className="eyebrow">
            TAXON → RESPONSE · SPECIES-AWARE SELECTION
          </span>
        </div>
        {report.ambiguous ? (
          <div className="pt-ambiguous">
            <ShieldWarning size={18} weight="fill" />
            <div>
              <strong>No confident call — confirm by sampling</strong>
              <p>{report.responseNote}</p>
            </div>
          </div>
        ) : (
          <>
            <div className="pt-response-map">
              <span className="pt-resp-from">{report.callLabel}</span>
              <ArrowRight size={15} />
              <span className="pt-resp-to">
                {response ? response.name : "—"}
                {response && <em>{response.tagline}</em>}
              </span>
            </div>
            <p className="pt-response-note">{report.responseNote}</p>
          </>
        )}
        {report.alternativeNote && (
          <p className="pt-response-alt">
            <b>Alternative:</b> {report.alternativeNote}
          </p>
        )}
        {report.caution && (
          <p className="pt-caution">
            <Info size={12} /> {report.caution}
          </p>
        )}
      </div>

      <div className="pt-caveats">
        <span className="pt-caveat">
          <Info size={12} /> {PHOTO_PROPOSAL_NOTE}
        </span>
        <span className="pt-caveat">
          <Info size={12} /> {PHOTO_NOT_LAB_CONFIRMATION}
        </span>
        <span className="pt-caveat">
          <Info size={12} /> No hardware is proposed or added to the treatment
          path — this is a sensing/reporting concept, and no forecast accuracy
          figure is claimed.
        </span>
      </div>
    </section>
  );
}
