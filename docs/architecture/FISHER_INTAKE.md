# BloomShield v4 — Fisher Intake Channel
## How a photo taken at sea becomes an input to the intake decision

**Date:** Oct 13, 2026 · **Doc-set revision:** v4.8 (Oct 13, 2026) · **Author:** Ahmd + Hermes
**Companion to:** `DETECTION_LAYER.md` (the classifier) — this document is the **channel**: how
the photo physically travels from a boat at sea to the plant's decision surface.

---

## 0. Status banner (read this before any other line)

> **This is a design proposal, not a built system.** No fishers are enrolled. No app, bot or
> form is published. No reporting agreement exists with any coastguard, cooperative or shore
> station. **Every number in §7 is modelled, not measured.** The design and integration
> reasoning is graded **D** (our own reasoning, ledger **E54**). The channel pattern itself is
> **occupied prior art** — EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, the Mote Marine
> CSIC app, PICES-MAFF FishGIS, and community early-warning frameworks such as Gigila (Vanuatu)
> — catalogued and graded in `../research/FISHER_REPORTING_PRIOR_ART.md`. **We claim no novelty
> for the channel.** The only claim that survives is the **integration into an SWRO intake
> decision** (grade D), and the automated taxon call that rides on the channel remains
> **unvalidated** (E53, forbidden claim #16).

---

## 1. The one honest finding this channel is designed around

**Fishers are validated at WHERE and WHEN, not at WHAT.**

What the evidence supports:

- **Where and when — yes.** In Puerto Rico, 21 commercial fishers' local ecological knowledge
  identified ciguatera hotspots that later measured **~35-fold more** toxin-producing
  dinoflagellate cells than the areas those same fishers called "cold" (bioRxiv
  2021.10.10.463731 — cell counts and fish toxicity testing behind the finding; preprint, grade
  **B**). Blake et al., *Marine Policy* 2022 (doi:10.1016/j.marpol.2022.105253, grade **A**)
  shows fishermen's LEK reconstructs historical red-tide severity in the Gulf of Mexico. In the
  2016 southern Chile HAB crisis, fishing communities recognised environmental anomalies
  **before official confirmation** — "we knew something was happening even before we heard the
  word red tide" (*Front. Public Health* 2026, doi:10.3389/fpubh.2026.1872462, grade **A**) —
  while the same paper documents why trust and participation fail, which is why §7 and §9 exist.
- **What — no.** **No located study validates taxon identification from a fisher's field
  photograph.** The UK's own citizen-science programme (Bloomin' Algae, UKCEH, grade **B**)
  publicly warns that harmless duckweed and filamentous algae are routinely mistaken for
  cyanobacteria — by participants whose photos are then human-verified by experts.

**Design consequence (the whole channel follows from this):** the channel is built to capture
**presence, position and time** — *something discoloured, here, now* — from a population that is
genuinely good at that, and it is **not** built to deliver a taxon call from the fisher. The
taxon axis belongs to the classifier (itself unvalidated, E53) and ultimately to the plant's own
lab confirmation. Nothing in the channel treats the fisher's own naming of the discolouration
as a datum; their free text is an annotation, never an observation (§4).

---

## 2. What a fisher is validated for — and what they are not

| | Claim | Grade | Basis |
|---|---|---|---|
| **Validated for** | Anomaly **detection in space**: which coastal areas behave abnormally | **B** | Puerto Rico 35-fold hotspot finding (bioRxiv 2021.10.10.463731); Blake et al. 2022 |
| **Validated for** | Anomaly detection in **time**: noticing before official channels announce | **A** | Front. Public Health 2026 (southern Chile 2016) |
| **Validated for** | Historical/seasonal severity recall over a known area | **A** | Blake et al., *Marine Policy* 2022 |
| **NOT validated for** | Naming the **taxon** from a field photograph | **X** (absence) | No located study validates it; Bloomin' Algae's own documented confusions (duckweed, filamentous algae → reported as cyanobacteria) |
| **NOT validated for** | Any **concentration, extent or toxin** judgement from a photo | **X** (absence) | No located source supports it |
| **NOT validated for** | Reliability under deliberate or accidental misreporting at sea | **X** (absence) | Not studied in any located source |

Everything downstream of this table is designed so that a **T0 raw report** (§6) can only ever
do what the validated columns permit: mark *where* and *when* something looked wrong.

---

## 3. The channel ladder

**The primary rung is our own fisher app** (web prototype in the repo, `app/`): it collects the
richest payload and shows the crew the shared regional map in return. The messaging and radio
rungs below are **fallbacks** — for crews who will not install anything, and for the moment the
app has no backend and is not published.

Five rungs, ordered by what they cost the fisher in attention. Each exists because the sea does
not have uniform connectivity, and each has a stated limit.

| Rung | Channel | Why it exists | What it covers | Its limit |
|---|---|---|---|---|
| 1 (primary) | **Telegram bot** | Free, works on the cheap Android phones actually carried at sea, supports photo + location + structured prompts in one flow, and bot APIs are stable | Full payload (photo, coarse position, time, token, optional text) | Requires data connectivity at submission time; requires the fisher to install one app |
| 2 | **WhatsApp Business** | The app fishers already have open; zero new installs | Full payload via message template | Business-API template constraints; media compression degrades the photo; message format is freer and parses worse |
| 3 | **SMS/MMS fallback** | Where only 2G signal exists | Text payload always; photo only where MMS survives the operator | MMS delivery is unreliable and compressed; a photo-less SMS reduces the report to position + time + text |
| 4 | **Offline capture queue, uploaded on return** | The Gulf/Red Sea fishing day regularly ends out of signal range | Full capture at sea, queued on the device, uploaded when the phone next sees data | **Latency becomes hours** — the report arrives after the fishing day; it can still label an event (§6 T2) but cannot contribute to same-day corroboration |
| 5 | **VHF radio, relayed by a shore station** | The only channel that works with no phone, no data, and a dead battery | A voice report: position by reference point, time, "discoloured water" yes/no | **A VHF voice report can never carry a photo.** It is a position-time anomaly flag only (§6: it may open a corroboration window, never carry a taxon call) — and its transcription into the system is done by a human at the shore station, which is itself an unvalidated step |

The ladder is **not** five products; it is one intake schema with five transports. Rungs 3–5
exist so that the validated contribution (where/when anomaly) does not depend on smartphone
penetration — the Chile finding (§1) came from communities, not from app users.

---

## 4. Submission payload

| Field | Type | Notes |
|---|---|---|
| Photo | image (phone camera) | Uncontrolled, same limits as `DETECTION_LAYER.md` §3. Absent on rungs 3 (sometimes) and 5 (always) |
| Coarse position | lat/lon **rounded by design** to ~1 nautical mile, or a named coastal reference point | **A privacy decision, stated plainly:** a fine-grained position is a fishing-ground secret — publishing it can cost a fisher their livelihood, and precise tracks would identify individuals. The plant decision needs "near this stretch of coast", not metres. Coarse is not a compromise; it is the requirement |
| Local time | date + time (device clock) | Ties the report to a satellite overpass and to the plant's historian window |
| Vessel token | pseudonymous token | A hash, not a name, not a registration number. Enough to weight repeat reporters and detect duplicates; nothing else |
| Optional free text | short note | **Annotation, not datum.** May say "smell", "dead fish nearby", anything. It is stored, shown to the operator as colour, and never parsed into a measurement or a claim |

Nothing in the payload asks for catch data, catch size, species caught, income, gear or a name.
That is deliberate (§8).

---

## 5. Pipeline: receipt to decision, with a permission column

The t-offset timeline below is **modelled** (§7). The permission column is the load-bearing part:
it states, per stage, **what that stage MAY trigger** — and the hard rule is that a lone,
uncorroborated report can only bias a **cheap, reversible** action and can **never** cause a
throttle or a shutdown. Throttling and shutdown are the plant's containment levers; no
community channel reaches them.

| t-offset | Stage | What happens | **MAY trigger** | **MAY NOT trigger** |
|---|---|---|---|---|
| T+0 | Capture | Photo + coarse position + time + token taken on the vessel | nothing — capture only | anything |
| T+0–5 min | Transport attempt (rungs 1–3) | Submission queued or sent; rung 4 holds until return; rung 5 goes to the shore station | nothing | anything |
| On receipt +0–2 min | Ingest & dedupe | EXIF/device time check, duplicate collapse (same token + same coarse cell + same day), spatial cell assignment | a "received" acknowledgement to the fisher | any plant-facing signal |
| +2–10 min | Screen & classify | If the (unvalidated) classifier exists, it returns a taxon call tagged `UNVALIDATED_FIELD_PHOTO` (E53); if not, the report is a bare "discolouration reported at [coarse cell]" | an entry in the operator's **observation log** | any response selection |
| +10 min–24 h | Corroboration window (§6) | The report waits for a second independent vessel (T1), a matched satellite/buoy observation (T2), or is archived unmatched | T0 alone: a **cheap reversible nudge** — a coagulant stock top-up reminder, a request that the plant pull an intake lab sample | T0 alone: a throttle, a shutdown, any response selection, any message to the plant's control system |
| On T1/T2 corroboration | Elevated observation | The corroborated anomaly enters the risk layer as an observation (not a forecast) | an operator **attention flag**; scheduling a lab sample; feeding the labelled-event pipeline (E53 §5.3) | automatic act/wait escalation on its own |
| On T3 plant lab confirmation | Confirmation | Only the plant's own lab sample is confirmation (`DETECTION_LAYER.md` §6) | full response menu — **selected by the plant's own decision process**, under the act/wait rule `p* = 1/(1+R)` (valid only while R ≥ 9), and **authorised by a human** | nothing by the channel itself — the channel has no write path to plant control, ever |

**The fence, restated for this channel:** the fisher intake is **sensing** — a permitted
category, separate from treatment. It adds no device, adds nothing to the treatment path, and
never claims to control, reduce or optimise the fouling load. It measures where and when the
water *looks* wrong; it does not treat anything.

## 5b. Where the report goes — the regional database and the broadcast

The pipeline above ends at one plant's decision layer. The full architecture is broader, and the
broader part is the shared asset:

1. **Ingest.** Every submission — from the fisher app (primary), the messaging fallbacks, or the
   VHF relay — lands in **one regional bloom-report database**, deduplicated to one entry per
   coarse cell and day.
2. **Screen.** The deep-learning validity screen runs on each image: is this water, is this a
   surface feature, is it consistent with a bloom — producing the provisional taxon call of
   `DETECTION_LAYER.md`, tagged `UNVALIDATED_FIELD_PHOTO`. The screen **raises and lowers
   confidence; it never confirms** — no accuracy figure of ours exists, and a photo call is not a
   laboratory confirmation.
3. **Corroborate.** The T0–T3 ladder (§6) decides how much weight the entry carries.
4. **Broadcast.** Corroborated anomalies are **pushed to every desalination plant in the area**,
   not just the reporting crew's nearest intake — one report serves every intake in range. The
   same record goes back to the crews as the **shared regional map**, which is half the answer to
   "why would a fisher report?".

**Fences on the broadcast:** what is pushed is **advisory data** — an observation with a
verification tier and a timestamp. It is never a control signal, it carries no write path to any
plant's control system, and each receiving plant's own decision process (and a human) decides
what, if anything, to do. Unscreened and uncorroborated entries stay inside the database and are
not broadcast.

---
---

## 6. Verification ladder T0–T3

| Tier | What it is | Who supplies it | What that tier may trigger |
|---|---|---|---|
| **T0** | Raw photo/report from one vessel | The fisher | Observation log entry; a cheap reversible nudge (top-up reminder, lab-sample request). Never a response selection, never containment |
| **T1** | A **second independent vessel** reporting the same coarse cell and day (or a nearby cell within the tide window) | A different pseudonymous token | Operator attention flag; the anomaly becomes a candidate labelled event; classifier call (if any) may be shown as "two independent unvalidated reports" |
| **T2** | A **matched satellite/buoy observation** — a satellite chl-a/turbidity anomaly in the same coarse cell and day (our measured Fujairah record, E51, is the template), or an in-situ point reading | The existing monitoring stack (E25/E26) | Entry to the risk layer as a corroborated observation; strengthens the case for a plant lab sample |
| **T3** | **Plant sample confirmation** — microscopy / flow-imaging on the plant's own intake sample | The plant | The only tier that may be called *confirmation*. Full response menu, selected by the plant, human-authorised, under the act/wait rule (R ≥ 9 validity condition as above) |

A **VHF voice report (rung 5)** enters the ladder as T0 at best — position and time only, no
photo, no taxon, no colour fidelity — and its shore-station transcription is a human step that
can itself be wrong, so it is logged with the transcriber's identity.

---

## 7. Participation model — **MODELLED PROJECTIONS, not data**

Every number in this section is a **modelled assumption** (grade D), written down so it can be
falsified, not so it can be quoted. None of it is measured. None of it may appear on a slide
without its MODELLED label (forbidden claim #6).

| Parameter | Modelled value | Why this value | Honest basis |
|---|---|---|---|
| Enrolled fleet (pilot) | ~30–50 vessels near one plant coast | A single-coast pilot; small on purpose | our design assumption |
| Reports/month per fleet | 5–20, seasonal (concentrated in the region's Nov–Apr bloom season, E51) | Blooms are rare and seasonal; reports track events, not schedules | derived from E51 seasonality + assumption |
| Corroboration rate (T0 → T1 or T2) | 20–40% of T0 reports gain a second signal within 24 h | Assumes spatial clustering of real anomalies; **no data** | assumption |
| Median latency, photo to operator log | <15 min (rungs 1–2, connected) to **hours** (rung 4, on-return upload) | Transport-dependent (§3) | transport arithmetic, not measurement |
| Attrition | **Named as a real risk, not a footnote:** participation in reporting programmes decays — enthusiasm for an app drops after weeks, and the Chile evidence (§1) shows participation fails where trust fails. We model a decay to a fraction of initial reporters within months, and we do not have a measured retention curve from any comparable marine fisher programme | *Front. Public Health* 2026 documents participation/trust failure modes; no located source gives us a fisher-reporting retention number | assumption + documented risk |

**What breaks first if the modelled numbers are wrong:** participation. If reports/month falls
below the pre-registered floor (§11), the channel earns nothing and is switched off — it must
not persist as a feature that exists in demos only.

---

## 8. Consent, privacy and what the fisher is told

- **Data minimisation as design, not policy:** the payload (§4) contains no name, no vessel
  identity, no fine position, no catch data. Coarse position is a privacy decision with an
  operational justification, not a degradation (§4).
- **No catch data, ever.** Fishing grounds and catch are commercially sensitive; asking for
  them would poison participation and is not needed for where/when anomaly detection.
- **Pseudonymous token:** sufficient for duplicate detection and repeat-reporter weighting;
  re-identification is not possible from what we hold, and we do not hold what would make it
  possible.
- **What the fisher is told, in full:** what is collected (§4 fields), that their free text is
  stored as written, that a report never causes an automated action at the plant, that reports
  may be shown to the plant operator as observations with their coarse position, and how to stop
  participating. No promise of payment is made that the pilot cannot keep; if the pilot pays
  per report, that is stated up front and its gaming risk is accepted in §9.
- **Consent is individual and revocable:** leaving the programme removes the token's future
  validity; already-received reports are retained only in aggregated, de-identified form.

---

## 9. Failure modes

| Failure | Cause | Channel behaviour |
|---|---|---|
| **Misidentification** — duckweed, filamentous algae, sediment plume, fuel sheen, trawl mud reported as a bloom | The documented Bloomin' Algae confusions, plus marine look-alikes | The report is a where/when anomaly flag only (§2); the taxon axis never comes from the fisher; the corroboration gate (§6) is the filter |
| **Deliberate gaming** — a competitor, a grudge, or a per-report payment distorting reports | Incentive misalignment | Repeat-reporter weighting + T1 independence requirement (a different token); a lone token can never escalate past T0 |
| **Duplicates** — same event reported by several crews (or one crew, twice) | Natural behaviour | Dedupe on token + coarse cell + day at ingest (§5); duplicates are collapsed, not punished |
| **Connectivity** — no signal at the grounds | The sea | Rung 4 offline queue; rung 5 VHF. The cost is latency, paid openly (§3) |
| **Cry-wolf** — frequent uncorroborated reports erode operator trust and the operator stops reading the log | No cost to reporting | The permission column (§5) caps the damage: an uncorroborated report can only nudge a cheap reversible action. If the T0→T1/T2 corroboration rate falls below the pre-registered floor (§11), the channel is paused, not defended |
| **Silence** — fishers see nothing happen to their reports and stop reporting | The Chile paper's trust finding (§1); attrition (§7) | The "received" acknowledgement (§5) exists for this; and the honest answer is that we cannot fully prevent it — it is the named risk that the participation floor (§11) exists to catch |
| **Shore-station mis-transcription** (rung 5) | A human voice-relaying a position | Transcription logged with transcriber identity; a VHF report is T0 position-time only, so the worst case is a wrong coarse cell, which the corroboration gate absorbs |

---

## 10. What this is not

- **Not a built system.** No fishers enrolled, no app/bot published, no shore-station agreement.
- **Not novel as a channel.** EPA bloomWatch, UKCEH Bloomin' Algae, CyanoTRACKER, the Mote
  Marine CSIC app, PICES-MAFF FishGIS and the Gigila framework (Vanuatu) already put photo-based
  community reporting in the hands of coastal residents and fishers. Every one of them is
  freshwater-cyanobacteria or red-tide **public-health reporting**, and every one relies on
  **human expert verification** of the photo rather than an automated taxon call. **None feeds a
  desalination intake's pretreatment decision.** The channel is occupied; we claim no novelty
  for it (`../research/FISHER_REPORTING_PRIOR_ART.md`).
- **Not a fisher taxon-identification programme.** The fisher is validated at where and when
  (§1–2); the taxon call belongs to the unvalidated classifier (E53) and ultimately to the lab.
- **Not a laboratory confirmation.** A photo — or a hundred photos — is never confirmation
  (forbidden claims #16–#17). Only the plant's lab sample (T3) is.
- **Not a forecast.** It classifies and locates what already happened; it predicts nothing
  (forbidden claim #5 discipline applies).
- **Not a treatment input and not a device.** It adds nothing to the treatment path; it is
  sensing only (§5 fence).
- **Not a substitute for the plant's toxin monitoring.** A report of discoloured water raises
  the plant's own protocols; it never replaces them.
- **Not a source of catch data or surveillance of fishers.** See §8.

---

## 11. Validation plan — what would earn this channel a grade

The channel currently holds **grade D** (ledger **E54**). It earns a higher grade only against
**pre-registered thresholds**, stated here before any pilot exists so they cannot be moved after
the fact:

1. **Participation floor:** ≥ **10 distinct vessel tokens** submitting ≥ **1 report/month
   sustained over 3 consecutive months**. Below that, the channel has no statistical existence.
2. **Corroboration rate:** ≥ **50%** of T0 reports gain a T1 (second independent vessel) or T2
   (matched satellite/buoy) signal within 24 h. Below that, the channel is noise and is paused
   (§9, cry-wolf).
3. **Misidentification ceiling:** of T3-confirmed events, the share of T0/T1 reports that were
   **not** blooms (duckweed-class confusions, plumes, sheens) must stay below a pre-registered
   ceiling fixed with the plant before the pilot — and the ceiling is measured, not assumed.
4. **Taxon validation (the honest gap):** no threshold is offered here because **no located
   study validates taxon identification from a fisher's field photograph** (§2). If the
   classifier (E53) is ever built and validated, its accuracy floor is pre-registered in
   `DETECTION_LAYER.md` §10 — a fisher photo is just another uncontrolled field photo to it.

Meeting 1–3 earns the **channel** (where/when anomaly reporting at an SWRO coast) an upgrade
from D toward B on its own terms. The **integration claim** — that this channel materially
improves an SWRO intake decision — stays grade **D** until a pilot shows a corroborated report
arriving before the plant's own detection would have, with a measured timeline.

---

## 12. Graded evidence table

| Item | Grade | Source / where |
|---|---|---|
| Fishers identify **where and when** anomalies reliably (hotspots later measuring ~35× more toxin-producing cells; historical red-tide severity reconstruction) | **B** / **A** | bioRxiv 2021.10.10.463731 (preprint → B); Blake et al., *Marine Policy* 2022, doi:10.1016/j.marpol.2022.105253 (**A**) |
| Communities recognised the 2016 southern Chile HAB **before official confirmation**; trust/participation failure documented | **A** | *Front. Public Health* 2026, doi:10.3389/fpubh.2026.1872462 |
| **No validation of taxon ID from a fisher photo**; documented look-alike confusions (duckweed, filamentous algae → cyanobacteria) | **B** (the warning) / **X** (the absence) | UKCEH Bloomin' Algae (ceh.ac.uk/our-science/projects/bloomin-algae); absence-of-evidence stated as such |
| The channel pattern (photo + location citizen reporting, expert-verified) exists | **B/C** | EPA bloomWatch (**B**); Bloomin' Algae (**B**); CyanoTRACKER, IEEE 7809729 (**C**, not read at source); Mote Marine CSIC app (**C**); PICES-MAFF FishGIS (**B**) |
| Indigenous-indicator + science community early warning (Gigila, Vanuatu) | **A** | *Nature Comms Earth & Environment* 2024, doi:10.1038/s43247-024-01931-5 |
| The channel is occupied; **none** of the occupants feeds an SWRO intake decision; only the integration is ours | **D** | our reasoning; full table in `../research/FISHER_REPORTING_PRIOR_ART.md` |
| The channel design, ladder, payload, permission column, participation model, thresholds (this document) | **D** | our design, ledger **E54** |
| The taxon call riding on the channel | unvalidated, **D** design | ledger **E53**; `DETECTION_LAYER.md` |

---

## 13. Open items

- [ ] A shore-station / cooperative contact willing to host rung 5 (VHF relay) — without it, rung 5 is paper.
- [ ] Legal/data-governance review of the payload under KSA data rules (`../regulatory/REGULATORY.md`), especially the pseudonymous-token claim.
- [ ] A pilot design that measures the §11 thresholds **as pre-registered** — including the misidentification ceiling, fixed with the plant before the first report.
- [ ] A retention measurement plan: the attrition curve (§7) is currently an assumption with no comparable marine source.
- [ ] Whether the region's existing community-reporting infrastructure (e.g. environmental-compliance channels) already receives fisher observations informally — if so, integrate rather than duplicate.
- [ ] The classifier question is entirely owned by `DETECTION_LAYER.md` (E53) and its prior art; this channel neither assumes nor awaits it.

---

*Related: `DETECTION_LAYER.md` (the classifier this channel feeds), `../research/FISHER_REPORTING_PRIOR_ART.md`
(the graded channel prior art), `../research/EVIDENCE_LEDGER.md` E54 and forbidden claim #17,
`../research/IMAGE_DETECTION_PRIOR_ART.md` (classifier prior art), `figures/fig09_detection_layer.svg`.*
