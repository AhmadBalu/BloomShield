# BloomShield v4 — Detection Layer
## Photo-based bloom identification (community / fisher reporting + image classification)

**Date:** Oct 13, 2026 · **Doc-set revision:** v4.8 (Oct 13, 2026) · **Author:** Ahmd + Hermes
**Component:** a **design proposal — NOT built.** No classifier of ours exists; no accuracy
figure of ours is quoted anywhere in this document.

---

## 0. Status banner (read this before any other line)

> **This is a design proposal, not a built component.** We have no trained classifier, no
> labelled set, and no measured accuracy. The design and integration reasoning below is graded
> **D** (our own reasoning, ledger **E53**). Any classifier performance figure belongs to
> whoever published it, with **their** grade — the prior art is catalogued in
> `../research/IMAGE_DETECTION_PRIOR_ART.md` (a separate research deliverable) and must be
> cited and graded **there**, never reproduced here as if it were ours.

> **v4.8 addition — the key channel finding.** The community/fisher half of this feature is now
> bounded by a finding the research established: **fishers are validated at WHERE and WHEN, not
> at WHAT.** Fisher local ecological knowledge identifies *where* and *when* anomalies occur
> (hotspots later measuring ~35× more toxin-producing cells, Puerto Rico; historical red-tide
> severity reconstruction, Blake et al. 2022; pre-official recognition, Chile 2016), but **no
> located study validates taxon identification from a fisher's field photograph** — and the
> UK's own citizen-science programme (Bloomin' Algae) publicly documents routine look-alike
> misidentification. Every input in §3 therefore arrives as a where/when anomaly observation;
> the taxon axis is carried entirely by the (unvalidated) classifier and ultimately by the lab.
> The channel that transports the photo — the fisher intake — is specified in
> `FISHER_INTAKE.md` (§13 here), with graded prior art in
> `../research/FISHER_REPORTING_PRIOR_ART.md` and ledger entry **E54** / forbidden claim **#17**.

The feature is: **Photo-based bloom identification (community / fisher reporting + image
classification)**. A fisher, boat crew, plant intake operator or coastal resident photographs
discoloured water on a phone; an image classifier returns a taxon call; that call feeds
species-aware response selection and supplies labelled bloom events to the risk/prediction
layer.

---

## 1. What it is

The plant receives a bloom forecast and, from us, a decision. Both of those operate on a
**concentration** signal — chlorophyll-a, turbidity, a probability. Neither tells the operator
**which organism** is present, and the organism is what decides which of the five pretreatment
responses is the right one (see §5). The detection layer closes that specific gap with the
cheapest instrument available: a camera already in every pocket on the coast.

```
  coastal observer                 BloomShield                    downstream
  ┌──────────────┐        ┌───────────────────────────┐     ┌───────────────────────┐
  │ phone photo  │        │ image classifier          │     │ species-aware response │
  │ + location   │──────► │ → taxon call + confidence │────►│ selection (five levers)│
  │ + timestamp  │        │ + provenance = UNVALIDATED │     └───────────────────────┘
  └──────────────┘        └───────────────────────────┘     ┌───────────────────────┐
        community                  (design proposal)    ───►│ labelled bloom events  │
                                                             │ to risk / prediction   │
                                                             └───────────────────────┘
```

**The human contribution is a first-class input, not a workaround.** The photo is taken by
someone who is already on the water and can see what the satellite cannot resolve to a species
and what a single fixed buoy never reaches. It is a spatial, taxon-level observation bought for
the cost of a phone photo.

---

## 2. Why it earns its place

Each existing input is strong in one axis and blind in another:

| Input | Gives | Blind to |
|---|---|---|
| Satellite chl-a (our measured asset, E51) | concentration, wide area, daily | **species** — it returns a pigment number, not a taxon |
| Buoy / in-situ sensors (E25/E26; P3 hardware) | point chemistry, high cadence | **spatial extent** — one point, and only where the buoy floats |
| Lab sample from the intake | authoritative, taxon-confirmed | **latency and coverage** — it is a spot check, and it arrives after the fact |
| **A photo from the coast** | **taxon-level call**, cheap, needs no capital equipment, covers area no buoy reaches | accuracy — see §9 |

The **species** is the axis the response menu turns on: a buoyant dinoflagellate (*Cochlodinium*,
*Noctiluca*) and a diatom bloom can read identically on a chlorophyll sensor and are not the same
problem (see `../problem/PROBLEM_STATEMENT.md` §3.2). The photo supplies the missing axis, and — a
second benefit — it puts the coastal community into the monitoring loop, which matters in exactly
the places the monitoring network does not reach.

---

## 3. Inputs

| Field | Type | Notes |
|---|---|---|
| Photo | image (phone camera) | Uncontrolled: lighting, turbidity, colour cast, angle, resolution all vary |
| Coarse location | lat/lon, rounded, or a named coastal point | Rounded/coarse on purpose — a fine-grained position is not needed and is data to protect (§7) |
| Timestamp | local date + time | Ties the report to a satellite overpass and to the plant's historian window |
| Reporter id | pseudonymous token | A hash, not a name — enough to corroborate a repeat reporter, no more (data minimisation) |
| Optional free text | short note ("red streak along the channel, smell") | Treated as an unvalidated annotation, never as a datum |

Nothing here requires new hardware, an installation, or a plant intervention. That is the point
of the feature: **no capital equipment.**

---

## 4. Output schema

The classifier returns exactly one call per photo, with a provenance tag that travels with it
into every downstream consumer:

```json
{
  "taxon_class":  "DINOFLAGELLATE_BUOYANT | DIATOM | CYANOBACTERIA | UNKNOWN_BLOOM | NO_BLOOM",
  "confidence":   0.0,
  "provenance":   "UNVALIDATED_FIELD_PHOTO",
  "model_id":     "<classifier version string>",
  "window":       { "location": "<coarse point>", "timestamp": "<ISO-8601>" },
  "reporter":     "<pseudonymous token>"
}
```

- `taxon_class` — **bloom vs no bloom**, and among blooms: **buoyant dinoflagellate** (e.g.
  *Cochlodinium*, *Noctiluca*), **diatom**, or **cyanobacteria**; `UNKNOWN_BLOOM` exists so the
  classifier is never forced to name a taxon it cannot support.
- `confidence` — the classifier's own score, carried through **unmodified**. It is not
  re-interpreted as a probability that the bloom reaches the intake; those are different
  quantities and are kept separate.
- `provenance = UNVALIDATED_FIELD_PHOTO` — a hard flag, not a comment. Anything carrying this
  tag is **advisory only** and cannot by itself select a response (§6).
- `model_id` — so that a call made by a later classifier version can be told apart, and so a
  withdrawn version's calls can be re-flagged.

---

## 5. How the call flows into response selection

The taxon call is one **input** to the existing decision pipeline, not a new decision:

1. **Bloom vs no bloom** — corroborates (or contradicts) the concentration signal from the
   satellite and the forecast. A `NO_BLOOM` call against a satellite anomaly is a signal the
   anomaly may be a sediment plume or a colour artefact, not a bloom.
2. **Taxon among blooms** — biases **which** of the industry-standard five responses the
   controller proposes. The mapping is a *design rule* and is deliberately conservative:

   | Taxon call | Leans toward | Why (design reasoning, grade D) |
   |---|---|---|
   | Buoyant dinoflagellate | Coagulation + **DAF** (separate gently) | Buoyant cells are what flotation is for |
   | Diatom | Coagulation + **GMF** or **UF/MF** (separate / polish) | Non-buoyant, filterable; DAF is poor here |
   | Cyanobacteria | **Containment** + plant toxin protocol | Freshwater-typical; treat toxigenic by default and defer to the plant's toxin monitoring |

   The response menu itself is the plant's own levers (E30–E37); the detection layer changes
   **which** lever is proposed, never whether a device is added. The lever is still selected
   under the act/wait rule `p > p* = 1/(1+R)` (valid only while R ≥ 9), and its cost pair is
   unchanged by where the taxon call came from.
3. **Labelled bloom events** — a photo with a confident taxon call **and** a corroborating
   signal (a satellite anomaly in the same place and day, or a plant lab sample) becomes a
   labelled event that sharpens the risk/prediction layer. The taxonomy label is what the
   satellite record alone can never supply.

**The fence:** the detection layer proposes **which** response; it does not claim to control,
reduce or optimise the fouling load, and it adds nothing to the treatment path. It measures what
water *looks like*; it does not treat it.

---

## 6. Corroboration before trust

A single uncontrolled photo is a **lead**, not a fact. A taxon call is promoted from *advisory*
to *actionable* only when it is corroborated by at least one independent signal:

| Corroborating signal | What it adds | Strength |
|---|---|---|
| A **second photo** from a different reporter at/near the same place and day | Independently reproduces the call | moderate |
| A **plant lab sample** (microscopy or flow-imaging) of the intake | Authoritative confirmation of the taxon | strong — and it is the only thing that may be called *confirmation* |
| A **satellite anomaly** (chl-a / turbidity) in the same place and day | Places the call in space and time on a measured record (E51) | moderate |

The **promotion rule**, stated plainly: an uncorroborated call is shown to the operator as
`UNVALIDATED` and may bias a *cheap, reversible* action (a coagulant top-up) but may **not**
drive an *expensive, hard-to-reverse* one (a throttle or shutdown). A call corroborated by a
plant lab sample may drive the full menu. This mirrors the act/wait rule's own logic: the more
reversible and cheaper the response (lower `C_fa`), the lower the confidence it needs.

---

## 7. Human-in-the-loop rule

Unchanged from the rest of the system, and stricter here:

- **Every action is authorised by a human.** The detection layer produces a taxon call and a
  *proposed* response; a person decides.
- **The classifier never writes to plant control.** It is advisory, exactly like the decision
  layer.
- **A taxon call is never presented as a measurement of the plant's feedwater.** It is a
  community observation, tagged unvalidated, and it is never a substitute for the plant's own
  lab confirmation or its toxin monitoring.
- **Data minimisation:** reports carry a pseudonymous token and a coarse location. A fine
  position, a name, or a photo of an identifiable vessel is not needed and is not requested.

---

## 8. Failure modes

| Failure | Cause | System behaviour | Operator experience |
|---|---|---|---|
| Classifier wrong on an uncontrolled photo | lighting, turbidity, colour cast, angle | provenance tag stays `UNVALIDATED`; no response is selected off a single call (§6) | sees a "reported, unconfirmed" marker, not a recommendation |
| Cyanobacteria vs eukaryotic algae misclassified | the two can look alike in bulk in the field | `CYANOBACTERIA` calls default to the plant's **toxin protocol**, not to a chemistry change | sees a conservative default and a prompt to send a lab sample |
| Coordinated false reporting | one reporter, repeated | repeat-reporter weighting + corroboration gate; a lone, uncorroborated call never drives an irreversible action | sees the report but no action is proposed off it |
| Stale or out-of-season report | old image uploaded late | timestamp gates whether the call is tied to the live satellite window; an out-of-window call is archived, not acted on | sees it logged as historical, not as a live signal |
| Model version drift / retraining | a classifier is replaced | `model_id` on every call; calls from a withdrawn version are re-flagged, not silently re-trusted | sees the affected calls marked for review |
| Photo appears to show a bloom but the intake is unaffected | bloom offshore, intake elsewhere | the call biases selection only when it corroborates a signal near the intake's own location | sees the spatial check stated |
| **Classifier below its accuracy floor** (§10) | held-out accuracy under the pre-registered floor | output is **discarded for response selection** — downgraded to a "bloom reported, taxon unknown" flag that may corroborate a satellite anomaly but never selects a response | sees a generic bloom report, never a taxon-driven recommendation |

---

## 9. What this is not

- **Not a working classifier.** It is a design proposal. We have built no model and measured no
  accuracy.
- **Not a substitute for the plant's toxin monitoring.** Ever. A cyanobacteria call raises the
  plant's own toxin protocol; it does not replace it.
- **Not a laboratory confirmation.** A photo taxon call is an observation. Only a plant lab
  sample (microscopy / flow-imaging) may be called *confirmation*.
- **Not a TEP sensor and not a cell count.** It reads appearance, not transparent exopolymer
  particles and not a concentration. TEP is tracked only by surrogates (chlorophyll-a,
  turbidity, UV254, fluorescence) and remains untracked by a sensor.
- **Not a forecasting tool.** It does not predict an event. It classifies a photo that already
  exists.
- **Not a physical device and not a treatment input.** It measures what water looks like; it
  adds nothing to the treatment path.
- **Not a claim on accuracy.** No figure of ours is quoted. Prior-art performance, if any, is
  cited and graded in `../research/IMAGE_DETECTION_PRIOR_ART.md`.

**Limits that travel with the feature wherever it is described:**

1. Phone photos are **uncontrolled** — lighting, turbidity, colour cast, angle and resolution all
   vary, and none of them are the classifier's choice.
2. A **labelled training and validation set is required and does not exist yet.**
3. Discriminating **cyanobacteria from eukaryotic algae** from an uncontrolled field photo may be
   **flatly unreliable** — the honest expectation is that this class is the weakest.
4. **Species identity often needs microscopy or lab confirmation** that a photo cannot supply.
5. It is **not a substitute** for the plant's toxin monitoring or its lab confirmation.

---

## 10. Validation plan — what would earn this feature a grade

The feature currently holds **grade D** (our design and integration reasoning, ledger **E53**).
It earns a higher grade only by the following, in order:

1. **A labelled set.** A labelled, consented image set covering the target taxa and the
   confusable non-bloom conditions (sediment plumes, foam, glare), with a held-out partition
   that the developer never trains on.
2. **A held-out accuracy figure.** Reported **per class**, on the held-out partition, by whoever
   built and validated the classifier — with their grade attached. We do not quote a figure we
   have not measured as if it were ours.
3. **A pre-registered accuracy floor, stated before the model is trusted.** Our proposed floor —
   a **design decision (grade D), not a result** — is:

   > The bloom/no-bloom gate must reach held-out balanced accuracy **≥ 0.90**, and the
   > taxon-among-blooms call **≥ 0.80**, on the labelled set, before either is used for
   > response selection.
   >
   > **Below the floor, the classifier's output is discarded for response selection** — it
   > degrades to a generic "bloom reported, taxon unknown" flag, which may corroborate a
   > satellite anomaly but never selects a response (§8).

   These thresholds are our proposed acceptance criteria, chosen to be conservative; they are
   **not** a performance claim and are expected to be revised once a set exists.

**Also required before trust:** an explicit per-class confusion statement (especially
cyanobacteria vs eukaryotic algae), and a statement of the domain shift between the labelled set
and the phone cameras actually used on the coast.

---

## 11. Evidence and grade

| Item | Grade | Where |
|---|---|---|
| The feature as designed and integrated | **D** — our reasoning; not built, not validated | ledger **E53** |
| Any classifier performance figure | **the publisher's grade, not ours** | `../research/IMAGE_DETECTION_PRIOR_ART.md` |
| The species→response mapping (§5) | **D** — design rule over the guide's menu | E30–E37 |
| The satellite anomaly used for corroboration | **A/D** — authoritative dataset, our computation | E51 |
| The sensing-hardware neighbour (P3) | **C** | E52 |

---

## 12. Open items

- [ ] A labelled image set covering the target taxa and the confusable non-bloom conditions.
- [ ] A held-out, per-class accuracy figure — from whoever trains and validates the classifier.
- [ ] Re-derive the accuracy floor (§10) from the per-class confusion once a set exists.
- [ ] Prior-art catalogue and grading: `../research/IMAGE_DETECTION_PRIOR_ART.md`.
- [ ] Confirm the cyanobacteria class is not the flatly-unreliable one — or state that it is.

---

## 13. Pointer: the fisher intake channel (how the photo actually arrives)

This document specifies what is done with a photo once it exists. **How the photo travels from
a boat at sea to this layer is specified separately**, in `FISHER_INTAKE.md`: the channel ladder
(Telegram bot primary → WhatsApp Business → SMS/MMS fallback → offline capture queue uploaded on
return → VHF radio relayed by a shore station), the payload (photo, **coarse position by design**
— a privacy decision — local time, pseudonymous vessel token, free text as annotation-not-datum),
and the pipeline's **permission column**, which hard-caps what the channel may trigger: **a lone,
uncorroborated report may only bias a cheap reversible action and can never cause a throttle or
a shutdown.** The channel pattern itself is **occupied prior art** (EPA bloomWatch, UKCEH
Bloomin' Algae, CyanoTRACKER, Mote Marine CSIC, PICES-MAFF FishGIS, Gigila/Vanuatu — all
human-expert-verified public-health reporting, none feeding a desalination intake); we claim no
novelty for it, and only the SWRO-intake integration is ours, grade **D** (ledger **E54**,
forbidden claim **#17**). The governing finding carries into every §3 input here: the fisher is
validated at **where and when, not at what**.

---

*Related: `../architecture/SYSTEM_ARCHITECTURE.md` (where the layer sits), `../business/BUSINESS_MODEL.md`
(P5, the offered tier), `../architecture/FISHER_INTAKE.md` (the channel that transports the photo),
`figures/fig09_detection_layer.svg` (the pipeline), `../research/EVIDENCE_LEDGER.md`
E53/E54 and forbidden claims #16/#17.*
