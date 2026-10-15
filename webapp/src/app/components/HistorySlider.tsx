"use client";

/** History slider for the satellite panel.
 *
 * Stops run from the oldest archived year forward to "past 90 d" (the live window).
 * Pushing it all the way forward returns to the live 90-day view — labelled exactly that.
 */

export const SLIDER_STOPS = ["2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "past 90 d"];
export const LIVE_INDEX = SLIDER_STOPS.length - 1;

export function HistorySlider({
  value, onChange, busy,
}: { value: number; onChange: (i: number) => void; busy?: boolean }) {
  const live = value === LIVE_INDEX;
  return (
    <div style={{ marginBottom: 16 }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 6 }}>
        <span className="small" style={{ letterSpacing: ".04em" }}>Satellite history</span>
        <span
          className="tag"
          style={{
            borderColor: live ? "var(--accent)" : undefined,
            color: live ? "var(--accent)" : undefined,
            fontVariantNumeric: "tabular-nums",
          }}
        >
          {busy ? "loading…" : live ? "past 90 d" : `year ${SLIDER_STOPS[value]}`}
        </span>
      </div>

      <input
        type="range"
        min={0}
        max={LIVE_INDEX}
        step={1}
        value={value}
        onChange={(e) => onChange(Number(e.target.value))}
        aria-label="Satellite history range"
        style={{ width: "100%", accentColor: "var(--accent)", cursor: "pointer" }}
      />

      <div className="sliderstops" style={{ display: "flex", justifyContent: "space-between", marginTop: 2 }}>
        {SLIDER_STOPS.map((s, i) => (
          <button
            key={s}
            onClick={() => onChange(i)}
            className="small"
            style={{
              background: "none", border: "none", padding: 0, cursor: "pointer",
              fontVariantNumeric: "tabular-nums",
              color: i === value ? "var(--accent)" : "var(--muted)",
              fontWeight: i === value ? 600 : 400,
            }}
          >
            {i === LIVE_INDEX ? "90 d" : s}
          </button>
        ))}
      </div>

      <p className="small" style={{ marginTop: 8 }}>
        {live
          ? "Live window: the most recent 90 days of Sentinel-3A passes, land-masked, detection drawn with the box's own adaptive threshold."
          : `Archived year ${SLIDER_STOPS[value]}: Sentinel-3A OLCI, land-masked, same detector as the live view. Pick a day below to see that day's field and patches.`}
      </p>
    </div>
  );
}
