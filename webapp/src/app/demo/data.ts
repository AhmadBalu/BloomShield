export type Day = {
  d: string; p: number; chl: number; thr: number; bloom: number;
  label: string; note: string; action?: string;
};

export const DAYS: Day[] = [
  { d: "2025-10-30", p: 0.0003, chl: 0.77, thr: 23.18, bloom: 0, label: "Quiet", note: "Chlorophyll 0.8 \u00b5g/L, well under the seasonal threshold. No alert." },
  { d: "2025-10-31", p: 0.0017, chl: 0.7, thr: 23.18, bloom: 0, label: "Quiet", note: "Flat. The model is quiet because the water is." },
  { d: "2025-11-01", p: 0.0029, chl: 0.47, thr: 22.33, bloom: 0, label: "Quiet", note: "Lowest reading of the run." },
  { d: "2025-11-02", p: 0.0051, chl: 0.68, thr: 22.33, bloom: 0, label: "Quiet", note: "Still under 1 \u00b5g/L." },
  { d: "2025-11-03", p: 0.0029, chl: 0.85, thr: 22.33, bloom: 0, label: "Quiet", note: "No signal." },
  { d: "2025-11-04", p: 0.0029, chl: 1.1, thr: 22.33, bloom: 0, label: "Quiet", note: "A slight upward drift, far below threshold." },
  { d: "2025-11-05", p: 0.0067, chl: 1.51, thr: 22.33, bloom: 0, label: "Quiet", note: "First day above 1.5 \u00b5g/L. Probability still under 1%." },
  { d: "2025-11-06", p: 0.0175, chl: 2.42, thr: 22.33, bloom: 0, label: "Quiet", note: "Chlorophyll doubles in a day. Probability rises to 2%, still below the operating point." },
  { d: "2025-11-07", p: 0.3575, chl: 4.38, thr: 22.33, bloom: 0, label: "Alert", note: "Chlorophyll doubles again. Probability jumps and crosses the 9% operating point.", action: "Alert raised. Verify the intake reading, bring coagulant forward, shorten the cleaning interval, tell the shift supervisor." },
  { d: "2025-11-08", p: 0.1952, chl: 6.08, thr: 22.33, bloom: 0, label: "Alert", note: "Probability falls back on a one-day dip, but stays above the operating point." },
  { d: "2025-11-09", p: 0.7722, chl: 9.12, thr: 22.33, bloom: 0, label: "Alert", note: "Chlorophyll has quadrupled in three days." },
  { d: "2025-11-10", p: 0.9004, chl: 12.18, thr: 22.33, bloom: 0, label: "Alert", note: "The ramp is no longer ambiguous." },
  { d: "2025-11-11", p: 0.991, chl: 16.96, thr: 22.33, bloom: 0, label: "Alert", note: "Peak probability, two days before the first bloom day; chlorophyll is closing on the seasonal threshold.", action: "Act. Draw from storage, run pretreatment at the high-AOM setting, hold the plant off the intake peak." },
  { d: "2025-11-12", p: 0.9362, chl: 22.02, thr: 22.33, bloom: 0, label: "Alert", note: "Chlorophyll is a fraction of a microgram under the threshold." },
  { d: "2025-11-13", p: 0.0004, chl: 27.02, thr: 22.33, bloom: 1, label: "Bloom day", note: "First bloom day: chlorophyll above the seasonal threshold. The alert has been open for six days." },
  { d: "2025-11-14", p: 0.0001, chl: 34.46, thr: 22.33, bloom: 1, label: "Bloom day", note: "The event is building." },
  { d: "2025-11-15", p: 0.0001, chl: 41.58, thr: 22.33, bloom: 1, label: "Bloom day", note: "Still climbing." },
  { d: "2025-11-16", p: 0.0002, chl: 43.16, thr: 22.33, bloom: 1, label: "Bloom day", note: "Peak of the event." },
  { d: "2025-11-17", p: 0.0008, chl: 44.08, thr: 22.33, bloom: 1, label: "Bloom day", note: "The last measured day of the episode.", action: "Sustain. The question is now how long the plant stays off the intake, not whether the bloom is coming." },
];

export const META = {
  station: "Newport Beach Pier (SCCOOS/CALOOS)",
  onset: "2025-11-13",
  firstAlert: "2025-11-07",
  leadDays: 6,
  peakChl: 44.08,
  peakP: 0.991,
  operatingPoint: 0.09,
  threshold: 22.33,
};
