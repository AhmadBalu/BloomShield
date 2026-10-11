# BloomShield v4 — MiyahThon Plan
## Track, schedule, deliverables, and the framing that fits a v4 (software-only) entry

**Date:** Oct 10, 2026 · **Status:** v4 · **Verified schedule (SWIC):** Digital bootcamp Sep 13–17 ·
Riyadh in-person Oct 6–8 · Rabigh Oct 13–15 · shortlist Oct 22 · prototype phase Oct 25 – Nov 30 ·
final hackathon, Jeddah, Dec 14–16.

**⚠ Date discrepancy:** a second SWIC page shows finalists Nov 20 and the hackathon **Dec 8–10**
with ceremonial close Dec 10. **Confirm in writing with SWIC before booking anything.**
(Note: the team also has AquaSentinel commitments around Dec 8–10 — resolve the clash early.)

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
| 1 | **Working FCI + response demo** on a replayed event, offline-capable | Shows a decision, not a slide | to build |
| 2 | **Retrospective report artefact** (real if G1 passes, SIMULATED if not, always labelled) | The product *is* the report | to build |
| 3 | **Dashboard (FrontEnd v4)** matching the current story | Existing lineage already looks serious | in progress |
| 4 | **Verified evidence deck** + 90-second backup video | Survives a hostile domain judge | to build |
| 5 | **Business model + unit economics** in a spreadsheet | Half the judged criteria | drafted (`../business/`) |
| 6 | **One operator conversation log** (≥5 conversations) | Proves the pain is real, not assumed | to run |

**Explicitly not in scope for Dec:** physical devices, bench data, wet-lab work, plant
installation. All of those were ruled out for documented reasons (see `../research/INDEX.md`).

---

## 4. Schedule to the final

| Window | Action |
|---|---|
| Oct 10–16 | Write the data request; draft the one-pager (AR/EN); FCI v0 with defaults |
| Oct 17–23 | Rabigh follow-ups (collect names/roles); send data requests; pipeline skeleton |
| Oct 24–30 | Replay engine on Sept 2026 + 2008–09; first operator calls |
| Oct 31–Nov 6 | Controller + guardrail tests; more operator calls |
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
| *"What have you measured yourself?"* | "Nothing physical — and we won't pretend otherwise. What we have is verified third-party evidence, a prototype that runs on real historical bloom data, and a measurement protocol ready for the first plant that gives us records." |
| *"What's the national benefit?"* | "Resilience: Saudi plants are the world's largest desalinated-water producers; a bloom-induced outage is a water-security event, not just an OPEX line. Our layer is a cheap insurance policy that produces a documented record during abnormal events." |
| *"How is this different from the AI-startup entry?"* | "They predict; we price and act. And we've written down what would prove us wrong." |

---

## 6. Must be true before the final
1. The demo runs offline on a replayed event, twice in a row, on the venue laptop.
2. Every quantitative claim is in the evidence ledger or tagged SIMULATED.
3. The team can name the buyer, the price and the pilot path without hesitation.
4. At least 5 operator conversations are logged, with their own words about bloom cost.
5. A written null-result story exists for each kill criterion (K1–K5) — judges trust teams that
   have thought about failing.

---

## 7. Risks specific to this competition

| Risk | Mitigation |
|---|---|
| Date confusion (Dec 8–10 vs 14–16) + AquaSentinel clash | Confirm with SWIC in writing this week |
| A hardware team dominates the desalination pillar visually | Own the "we're the decision layer" position; bring a live demo, not posters |
| Domain judge punishes a software-only entry | Lead with verified numbers and a pre-registered measurement protocol; never with ambition |
| Demo depends on external APIs on venue Wi-Fi | Offline replay mode, tested |
| Over-claiming under Q&A pressure | Rehearsal checklist in `../pitch/PITCH_DECK.md` §5 |
