"use client";
import { useEffect, useState } from "react";
import {
  ArrowRight,
  Broadcast,
  Camera,
  CaretRight,
  CheckCircle,
  Clock,
  GlobeHemisphereEast,
  Info,
  MagnifyingGlass,
  MapPin,
  ShieldWarning,
  Users,
  WarningCircle,
} from "@phosphor-icons/react";
import {
  FISHER_CHANNELS,
  FISHER_LEK_SCOPE,
  FISHER_NOT_LAB_CONFIRMATION,
  FISHER_NOT_NOVEL,
  FISHER_NO_ACCURACY_FIGURE,
  FISHER_PIPELINE,
  FISHER_PROPOSAL_NOTE,
  FISHER_SUBMISSION,
  PARTICIPATION,
  VERIFICATION_TIERS,
} from "@/data/fisher-intake";
import { SourceBadge } from "./ui";

/**
 * Fisher intake — the boat side of the detection layer. SIMULATED.
 *
 * A fishing crew photographs discoloured water; the report travels to the plant
 * as position + time + photo; a classifier returns a provisional taxon call;
 * corroboration decides how much that call is allowed to move. The design rule
 * this panel exists to show: a lone uncorroborated photo can bias a cheap,
 * reversible action and nothing more.
 */
export function FisherIntakePanel() {
  const [submitted, setSubmitted] = useState(false);
  const [step, setStep] = useState(-1);

  /* Auto-walk the pipeline once a report is "sent" — the same automatic
     step-through the response panel uses. Client-only, so no hydration risk. */
  useEffect(() => {
    if (!submitted) return;
    if (step >= FISHER_PIPELINE.length - 1) return;
    const t = setTimeout(() => setStep((s) => s + 1), 1100);
    return () => clearTimeout(t);
  }, [submitted, step]);

  const running = submitted && step < FISHER_PIPELINE.length - 1;

  return (
    <section className="fi-panel panel" aria-label="Fisher intake channel">
      <div className="panel-heading fi-heading">
        <div>
          <span className="eyebrow">FISHER CHANNEL · COMMUNITY REPORT INTAKE</span>
          <h2>
            <Camera size={18} weight="duotone" /> A fishing crew reports a bloom
          </h2>
          <p>
            How a photo taken at sea becomes an intake decision — and what such a
            report is not allowed to change.
          </p>
        </div>
        <SourceBadge status="DEMO" />
      </div>

      <div className="fi-note fi-note-scope">
        <ShieldWarning size={16} weight="duotone" />
        <p>{FISHER_LEK_SCOPE}</p>
      </div>

      <div className="fi-grid">
        {/* ── Left: the crew's screen ─────────────────────────────── */}
        <div className="fi-phone-col">
          <div className="section-title">
            <h2>
              <Users size={15} /> The crew&rsquo;s screen
            </h2>
            <span>SIMULATED HANDSET</span>
          </div>

          <div className="fi-phone">
            <div className="fi-phone-bar">
              <span className="fi-phone-app">BloomShield · fisher bot</span>
              <span className="fi-phone-net">
                <Broadcast size={12} /> offshore
              </span>
            </div>

            <div className="fi-phone-steps" role="list">
              <span className="fi-pstep on" role="listitem">
                1 · Photo
              </span>
              <CaretRight size={11} />
              <span className="fi-pstep on" role="listitem">
                2 · Position
              </span>
              <CaretRight size={11} />
              <span className={`fi-pstep ${submitted ? "on" : ""}`} role="listitem">
                3 · Send
              </span>
            </div>

            <figure className="fi-shot">
              <div className="fi-shot-frame">
                <span className="fi-shot-tag">SIMULATED PHOTO</span>
                <Camera size={24} weight="duotone" />
                <span className="fi-shot-stripes" aria-hidden="true" />
              </div>
              <figcaption>{FISHER_SUBMISSION.caption}</figcaption>
              <span className="fi-shot-count">
                {FISHER_SUBMISSION.photoCount} photos · {FISHER_SUBMISSION.extent}
              </span>
            </figure>

            <dl className="fi-auto">
              <div>
                <dt>
                  <MapPin size={12} /> Position
                </dt>
                <dd>
                  {FISHER_SUBMISSION.position}
                  <small>{FISHER_SUBMISSION.positionNote}</small>
                </dd>
              </div>
              <div>
                <dt>
                  <Clock size={12} /> Captured
                </dt>
                <dd>{FISHER_SUBMISSION.capturedLocal}</dd>
              </div>
              <div>
                <dt>
                  <GlobeHemisphereEast size={12} /> Sea state
                </dt>
                <dd>{FISHER_SUBMISSION.seaState}</dd>
              </div>
              <div>
                <dt>
                  <Users size={12} /> Vessel
                </dt>
                <dd>{FISHER_SUBMISSION.vesselToken}</dd>
              </div>
              <div className="fi-auto-note">
                <dt>
                  <Info size={12} /> Note
                </dt>
                <dd>
                  {FISHER_SUBMISSION.note}
                  <small>
                    Free text is an unvalidated annotation — it is never treated as
                    a datum.
                  </small>
                </dd>
              </div>
            </dl>

            <div className="fi-send-row">
              <button
                type="button"
                className="fi-send"
                onClick={() => {
                  setSubmitted(true);
                  setStep(0);
                }}
                disabled={running}
              >
                {running ? (
                  <>
                    <span className="fi-send-spin" /> Sending…
                  </>
                ) : submitted ? (
                  <>
                    <CheckCircle size={15} weight="fill" /> Report sent
                  </>
                ) : (
                  <>
                    Send report <ArrowRight size={15} />
                  </>
                )}
              </button>
              <button
                type="button"
                className="fi-reset"
                onClick={() => {
                  setSubmitted(false);
                  setStep(-1);
                }}
              >
                Reset
              </button>
            </div>
            <p className="fi-send-note">
              Sending does not change the intake. It opens a report.
            </p>
          </div>

          {/* ── Channels ─────────────────────────────────────────── */}
          <div className="section-title fi-ch-title">
            <h2>How a report can reach the plant</h2>
            <span>5 RUNGS</span>
          </div>
          <ul className="fi-channels">
            {FISHER_CHANNELS.map((c) => (
              <li key={c.key} className={`fi-channel ${c.offlineCapable ? "off" : ""}`}>
                <div className="fi-ch-head">
                  <strong>{c.name}</strong>
                  <span className="fi-ch-share">~{c.modelledSharePct}%</span>
                </div>
                <p className="fi-ch-act">{c.fisherAction}</p>
                <p className="fi-ch-why">{c.why}</p>
                <p className="fi-ch-limit">
                  <WarningCircle size={11} /> {c.limit}
                </p>
                <div className="fi-ch-tags">
                  <span className="fi-chip">
                    {c.offlineCapable ? "works offline" : "needs data"}
                  </span>
                  <span className="fi-chip fi-chip-modelled">MODELLED</span>
                </div>
              </li>
            ))}
          </ul>
          <p className="fi-micro">
            Shares are modelled projections for a channel that is not connected.
            They are not measured traffic.
          </p>
        </div>

        {/* ── Right: what happens next ────────────────────────────── */}
        <div className="fi-flow-col">
          <div className="section-title">
            <h2>
              <MagnifyingGlass size={15} /> What happens next
            </h2>
            <span>{submitted ? "RUNNING" : "IDLE"}</span>
          </div>

          <ol className="fi-pipe">
            {FISHER_PIPELINE.map((s, i) => {
              const done = submitted && i <= step;
              const active = submitted && i === step;
              return (
                <li key={s.at} className={`fi-pipe-step ${done ? "done" : ""} ${active ? "active" : ""}`}>
                  <span className="fi-pipe-dot">
                    {done ? <CheckCircle size={12} weight="fill" /> : i + 1}
                  </span>
                  <div className="fi-pipe-body">
                    <div className="fi-pipe-top">
                      <strong>{s.title}</strong>
                      <span className="fi-pipe-at">{s.at}</span>
                    </div>
                    <p>{s.detail}</p>
                    <p className="fi-pipe-allowed">
                      {s.human ? (
                        <Users size={11} />
                      ) : (
                        <Info size={11} />
                      )}{" "}
                      {s.allowed}
                    </p>
                  </div>
                </li>
              );
            })}
          </ol>
          {!submitted && (
            <p className="fi-micro">
              Press <b>Send report</b> to walk the pipeline. Nothing here contacts a
              network or actuates a plant.
            </p>
          )}

          {/* ── Verification ladder ──────────────────────────────── */}
          <div className="section-title fi-tier-title">
            <h2>
              <ShieldWarning size={15} /> Verification ladder — what each tier may trigger
            </h2>
          </div>
          <div className="fi-tiers">
            {VERIFICATION_TIERS.map((t) => (
              <div key={t.key} className={`fi-tier fi-tier-${t.key}`}>
                <span className="fi-tier-label">{t.label}</span>
                <strong>{t.name}</strong>
                <p className="fi-tier-ev">{t.evidence}</p>
                <p className="fi-tier-may">
                  <ArrowRight size={11} /> {t.mayTrigger}
                </p>
                <span className="fi-chip fi-chip-modelled">
                  ~{t.modelledCount} reports · MODELLED
                </span>
              </div>
            ))}
          </div>

          {/* ── Participation ────────────────────────────────────── */}
          <div className="fi-part">
            <div className="fi-part-head">
              <h3>Participation — modelled, not measured</h3>
              <span className="fi-chip fi-chip-modelled">PROJECTION</span>
            </div>
            <div className="fi-part-grid">
              <div>
                <strong>{PARTICIPATION.boatsInProgramme}</strong>
                <span>boats in programme</span>
                <small>{PARTICIPATION.boatsNote}</small>
              </div>
              <div>
                <strong>{PARTICIPATION.reportsPerMonth}</strong>
                <span>reports / month</span>
                <small>{PARTICIPATION.reportsNote}</small>
              </div>
              <div>
                <strong>{PARTICIPATION.corroborationRatePct}%</strong>
                <span>reach T1 or better</span>
                <small>{PARTICIPATION.corroborationNote}</small>
              </div>
              <div>
                <strong>{PARTICIPATION.medianLatencyMin} min</strong>
                <span>boat to decision</span>
                <small>{PARTICIPATION.latencyNote}</small>
              </div>
            </div>
          </div>

          {/* ── What this is not ─────────────────────────────────── */}
          <div className="fi-note fi-note-limits">
            <WarningCircle size={16} weight="fill" />
            <ul>
              <li>{FISHER_NOT_NOVEL}</li>
              <li>{FISHER_NO_ACCURACY_FIGURE}</li>
              <li>{FISHER_NOT_LAB_CONFIRMATION}</li>
              <li>{FISHER_PROPOSAL_NOTE}</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
  );
}
