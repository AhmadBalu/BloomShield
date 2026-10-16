# BloomShield v5 — MiyahThon Plan
## Track, schedule, deliverables, and the framing that fits a v5 (software-only, decision-layer) entry

**Date:** Oct 10, 2026 · **Status:** v5 (Oct 16, 2026) · **Verified schedule (SWIC):** Digital bootcamp Sep 13–17 ·
Riyadh in-person Oct 6–8 · Rabigh Oct 13–15 · shortlist Oct 22 · prototype phase Oct 25 – Nov 30 ·
final hackathon, Jeddah, Dec 14–16.

**⚠ Date discrepancy:** a second SWIC page shows finalists Nov 20 and the hackathon **Dec 8–10**
with ceremonial close Dec 10. **Confirm in writing with SWIC before booking anything.**
(Note: the team also has AquaSentinel commitments around Dec 8–10 — resolve the clash early.)

---

> **v5 note (2026-10-16).** The measured evidence is the California onset model: **69.4%
> precision @ 55.8% recall, ROC-AUC 0.887, 6 of 8 major blooms caught at the never-miss tier (7 of 8 with the ramp tier)**, on a 572-day unseen
> holdout (`../machine learning/bloom-onset-poc/POC_REPORT.md`). **Nothing is validated on Saudi
> water yet** (satellite-only Gulf replication = NO-SKILL) — the honest line is a station's own
> **12–24 months of records**. The product is the **decision layer** (free audit → Monitor
> subscription → success fee per validated catch → fleet licence); sensing is the customer's
> optional capital decision, not our offering.

---

## 1. Track choice

**Enter the desalination / sustainable production pillar (Pillar 2).** Rationale, unchanged from
the v2/v3 analysis: every CS team crowds the AI pillar; in the desalination pillar a software
control layer is the odd — and memorable — entry. Present AI and satellite data as *enablers*,
never as the product.

Secondary option: Pillar 5 (AI for water management), only if the desalination pillar is
oversubscribed with hardware-credible teams and our demo can be repositioned as AI-for-operations.

---

## 2. What judges reward (from the 2025 public record)

Winners were selected on **"technical and commercial viability"**, and 106 advisory sessions ran
with 22 experts — i.e. **the business model is judged**. Budget preparation accordingly: 50%
technology/evidence, 50% business model and delivery.

---

## 3. Deliverables by Dec (v4 scope)

| # | Deliverable | Why it wins | Status |
|---|---|---|---|
| 1 | **Working forecast-aware controller demo** — alert + decision layer + response, on a replayed event, offline-capable | Shows a *decision* (act/wait + method), not a slide | to build |
| 2 | **Retrospective report artefact** (real if G1 passes, SIMULATED if not, always labelled) | The product *is* the report | to build |
| 3 | **Dashboard (FrontEnd v4)** matching the current story | Existing lineage already looks serious | in progress |
| 4 | **Verified evidence deck** + 90-second backup video | Survives a hostile domain judge | to build |
| 5 | **Business model + unit economics** in a spreadsheet | Half the judged criteria | drafted (`../business/`) |
| 6 | **One operator conversation log** (≥5 conversations) | Proves the pain is real, not assumed | to run |
| 7 | **Decision-layer acceptance tests** (D1–D3: the threshold moves with the costs, no churn on noisy p, every figure reproducible) | Proves the decision rule is a *rule*, not a mood | to build |

**Explicitly not in scope for Dec:** physical devices, bench data, wet-lab work, plant
installation. All of those were ruled out for documented reasons (see `../research/INDEX.md`).

---

## 3b. Demo script (the live 90 seconds)

The demo must show the **forecast alert** and the **decision flipping at the threshold** — this is
what separates us from a forecasting entry:

1. **Alert** — the controller shows a bloom **~8 h** from the intake, **P = 62%**, with the lead
   time, the confidence/provenance tag, and the surrogates it rode in on (chl-a/turbidity/UV254).
2. **Decision** — the layer computes the threshold (**p\* ≈ 9%** at `R = 10`; valid only while
   `R ≥ 9`) and recommends **pre-dose now**: "the forecast is only 62%, but avoiding the hit is
   worth ~10× a false alarm." Because `R` is a **ratio**, an equal error in both costs cancels —
   what matters is whether the ratio holds; the ~10% headline holds **only while R ≥ 9**, and at
   **R = 2.5 the same rule says WAIT on a 10% signal (p\* = 28.6%)**.
3. **Slider** — drag **P down through the threshold** and the recommendation **flips from pre-dose
   to wait**. The flip point is shown, so the audience sees the decision is a rule, not a mood.
4. **Menu** — the recommendation names the method from the industry's own five (depth bias →
   coag + DAF → UF in-line → throttle), oxidant flat, no device.
5. **Report** — the FCI (one number + range + provenance tag) and the audit log of the decision.

Run it offline on a replayed dataset; no live API on stage.

---

## 4. Schedule to the final

| Window | Action |
|---|---|
| Oct 10–16 | Write the data request; draft the one-pager (AR/EN); FCI v0 with defaults |
| Oct 17–23 | Rabigh follow-ups (collect names/roles); send data requests; pipeline skeleton |
| Oct 24–30 | Replay engine on Sept 2026 + 2008–09; first operator calls |
| Oct 31–Nov 6 | Controller + guardrail tests + decision-layer tests (D1–D3); more operator calls |
| Nov 7–13 | Retrospective run #1 (public data); FrontEnd v4 content freeze |
| Nov 14–20 | **G1 read-out (Nov 15)**; unit economics signed off; LOI drafted |
| Nov 21–27 | Calibration or fallback labelling; 10th operator conversation |
| Nov 28–Dec 4 | Freeze demo + model; record backup video; rehearse twice |
| Dec 5–13 | Rehearse ×3; verify evidence ledger against the deck; confirm dates with SWIC |
| Dec 14–16 | Final hackathon |

---

## 5. Judge Q&A for this specific competition
Use `../pitch/PITCH_DECK.md` §4 verbatim, plus these competition-specific ones:

| Question | Answer |
|---|---|
| *"This is a water competition — where's the engineering?"* | "The engineering is the decision system: bloom-load indexing, a cost model with error bands, and a deterministic controller with a no-oxidant safety guardrail. The unit processes it sequences are already engineered in the plants — we make them respond on time." |
| *"What have you measured yourself?"* | "Nothing physical — and we won't pretend otherwise. What we *have* measured is the onset model on real historical bloom data: **69.4% precision @ 55.8% recall, ROC-AUC 0.887, 6 of 8 major blooms caught at the never-miss tier (7 of 8 with the ramp tier)**, on a 572-day unseen holdout (California); DISPATCH (CUSUM) episode precision 73%. It is **not** validated on Saudi water yet — our satellite-only Gulf test returned **NO-SKILL** — so the honest test is a station's own 12–24 months of records. Plus verified third-party evidence and a measurement protocol ready for the first plant that gives us records." |
| *"What's the national benefit?"* | "Resilience: Saudi plants are the world's largest desalinated-water producers; a bloom-induced outage is a water-security event, not just an OPEX line. Our layer is a cheap insurance policy that produces a documented record during abnormal events." |
| *"How is this different from the AI-startup entry?"* | "They forecast; we decide and time the response. Our own onset model is measured (69.4% precision / AUC 0.887 on a 572-day unseen holdout), and the demo takes that signal, adds a lead time and a probability, and thresholds it against the cost of a false alarm versus the cost of being hit — then picks the method, advisory only. And we've written down what would prove us wrong." |
| *"The forecast already says a bloom is coming — why do we need you?"* | "Because a forecast isn't a decision. Ours adds a lead time, a probability, and a rule: act when the hit is more likely than the false-alarm/hit ratio. In the demo the bloom is ~8 h out at P = 62% and the layer says pre-dose; drag P below ~9% (while R ≥ 9) and it flips to wait. That flip point is auditable." |

---

## 6. Must be true before the final
1. The demo runs offline on a replayed event, twice in a row, on the venue laptop.
2. Every quantitative claim is in the evidence ledger or tagged SIMULATED.
3. The team can name the buyer, the price and the pilot path without hesitation.
4. At least 5 operator conversations are logged, with their own words about bloom cost.
5. A written null-result story exists for each kill criterion (K1–K9) — judges trust teams that
   have thought about failing.
6. The demo shows the **forecast alert** (bloom in ~8 h, P = 62%) and the **probability slider
   flipping the decision at the threshold** — offline, twice in a row.

---

## 7. Risks specific to this competition

| Risk | Mitigation |
|---|---|
| Date confusion (Dec 8–10 vs 14–16) + AquaSentinel clash | Confirm with SWIC in writing this week |
| A hardware team dominates the desalination pillar visually | Own the "we're the decision layer" position; bring a live demo, not posters |
| Domain judge punishes a software-only entry | Lead with verified numbers and a pre-registered measurement protocol; never with ambition |
| Demo depends on external APIs on venue Wi-Fi | Offline replay mode, tested |
| Over-claiming under Q&A pressure | Rehearsal checklist in `../pitch/PITCH_DECK.md` §5 |
