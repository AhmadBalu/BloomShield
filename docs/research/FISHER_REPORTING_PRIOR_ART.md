# Fisher / Community Reporting of Discoloured Water — Channel Prior Art

**Date:** Oct 13, 2026 · **Doc-set revision:** v4.8 (Oct 13, 2026)
**Purpose:** Establish, with graded and citable evidence, what already exists in fisher- and
community-based photo reporting of anomalous water — the **channel** that carries the photo
from a boat to wherever it is used — and what fisher local ecological knowledge (LEK) is and is
not validated for. Companion to `../architecture/FISHER_INTAKE.md` (the channel design) and
`IMAGE_DETECTION_PRIOR_ART.md` (the classifier prior art, separate deliverable).

**Evidence grades used (project standard):**
- **A** — peer-reviewed / primary, and the method or abstract was read.
- **B** — credible institutional report or authoritative source (not primary research), verified this round.
- **C** — vendor / app-store / secondary claim, plausible but not verified at source.
- **D** — our own reasoning.
- **X** — unverified / unreachable, or an absence stated honestly.

---

## BOTTOM LINE

**Verdict: the CHANNEL is occupied; the fisher-LEK evidence is real but supports only WHERE and WHEN, not WHAT; and nothing located connects any of it to a desalination intake decision.**

**Confidence: HIGH** on the channel being occupied; **HIGH** on the where/when-not-what boundary; **MODERATE** on the occupants' operational details, because several are app-store/vendor-facing and could not be read at source.

1. **The channel pattern is not ours to claim.** EPA **bloomWatch**, UKCEH **Bloomin' Algae**,
   **CyanoTRACKER**, the **Mote Marine CSIC app**, and the **PICES-MAFF FishGIS** programme all
   put photo-based water-anomaly reporting into the hands of citizens and fishers. The Gigila
   framework (Vanuatu) shows the community-early-warning integration pattern at the village
   level. We claim **no novelty** for the channel (forbidden claim #15 discipline applies).
2. **Every occupant is freshwater-cyanobacteria or red-tide PUBLIC-HEALTH reporting, and every
   one relies on HUMAN EXPERT verification** of the photo rather than an automated taxon call
   (FishGIS explicitly emails Foldscope images to a laboratory for human identification).
   None of them runs an automated classifier at the point of report.
3. **What fishers are actually validated for is where and when, not what.** The strongest
   quantitative support is the Puerto Rico ciguatera work: 21 commercial fishers' LEK identified
   hotspots that later measured **~35-fold more** toxin-producing dinoflagellate cells than the
   areas the same fishers called cold (bioRxiv 2021.10.10.463731 — cell counts plus fish
   toxicity testing; preprint, so grade **B**). Blake et al. (*Marine Policy* 2022) shows
   fishermen's LEK reconstructs historical red-tide severity in the Gulf of Mexico. The
   southern Chile 2016 crisis paper shows fishing communities recognised the anomaly **before
   official confirmation** — "we knew something was happening even before we heard the word red
   tide" — and the same paper documents why trust and participation fail.
4. **The taxon step is unvalidated from a fisher photo.** No located study validates taxon
   identification from a fisher's field photograph, and the UK's own programme (Bloomin' Algae)
   publicly warns that harmless duckweed and filamentous algae are routinely mistaken for
   cyanobacteria by reporters. Bloomin' Algae answers this with **expert human verification** —
   which is exactly the step we would be replacing with an **unvalidated classifier** (E53).
5. **The open sliver:** no located occupant feeds a **desalination intake's pretreatment
   decision**. That integration is ours — and it is **grade D**, our reasoning, not evidence.
   It is also **not a moat**: any of the occupants could add an industrial-intake feed.

**Consequence for the project:** describe the fisher intake honestly as *"an occupied
reporting-channel pattern, with an unvalidated automated taxon call and an unproven integration
into an SWRO intake decision (grade D), built on a fisher contribution that is validated for
position and time only."*

---

## GRADED FINDINGS TABLE

### A. The channel as it exists (citizen / fisher photo reporting systems)

| # | Programme | Operator / venue | What it collects | Verification model | Grade | Source |
|---|---|---|---|---|---|---|
| 1 | **EPA bloomWatch** | US EPA (institutional) | Photo + coordinates + surface conditions; a 3-photo protocol for suspected cyanobacteria blooms | Human review; dashboards; no automated taxon call published | **B** | epa.gov/habs/bloomwatch |
| 2 | **UKCEH Bloomin' Algae** | UK Centre for Ecology & Hydrology | Photo + location of suspected blue-green algae | **EXPERT verification**; a 'no bloom observed' zero-abundance feature; regional public maps; publicly warns duckweed and filamentous algae are routinely mistaken for cyanobacteria | **B** | ceh.ac.uk/our-science/projects/bloomin-algae |
| 3 | **CyanoTRACKER** | Academic (IEEE 7809729) | Web service + iOS/Android apps; photos + text reports for early detection of cyanobacterial blooms | Community reports feeding a map; expert/curatorial layer; no automated taxon call at the point of report | **C** (venue credible; paper not read at source) | IEEE 7809729 |
| 4 | **Mote Marine CSIC app** | Mote Marine Laboratory (Florida red tide) | Citizens report discoloured water, dead fish, respiratory irritation | Reports displayed (≈8 h display window); human-consumed, not automated | **C** (app-store/institutional claims not independently verified) | Mote Marine Laboratory |
| 5 | **PICES-MAFF FishGIS / Ciguatera project** | PICES / MAFF (Indonesia) | Smartphone tools — including Foldscope micrographs — in the hands of small-scale fishers, **trained**, feeding local decision-making | Images emailed to a laboratory (LIPI) for **expert identification** — human, not automated | **B** | meetings.pices.int (FishGIS Scientific Report) |
| 6 | **Gigila Framework (Vanuatu)** | *Nature Comms Earth & Environment* 2024, doi:10.1038/s43247-024-01931-5 | Community early-warning system **integrating indigenous indicators with science** | Structured integration of local observation with scientific monitoring | **A** (peer-reviewed; read at abstract/method level) | doi:10.1038/s43247-024-01931-5 |

### B. What fisher LEK is validated for

| # | Finding | Evidence | Grade | Source |
|---|---|---|---|---|
| 7 | Fisher LEK identifies ciguatera **hotspots** that measured **~35× more** toxin-producing dinoflagellate cells than areas the same fishers called cold; fish toxicity testing supports it | 21 commercial fishers, Puerto Rico; cell counts + toxicity | **B** (preprint, methods read) | bioRxiv 2021.10.10.463731 |
| 8 | Fishermen's LEK reconstructs **historical red-tide severity** (Gulf of Mexico) | Peer-reviewed | **A** | Blake et al., *Marine Policy* 2022, doi:10.1016/j.marpol.2022.105253 |
| 9 | Fishing communities recognised the 2016 southern Chile HAB anomaly **before official confirmation** | Peer-reviewed; direct testimony | **A** | *Front. Public Health* 2026, doi:10.3389/fpubh.2026.1872462 |
| 10 | The same Chile study documents **why trust and participation fail** in community monitoring | Peer-reviewed | **A** | *Front. Public Health* 2026, doi:10.3389/fpubh.2026.1872462 |
| 11 | **Taxon identification from a fisher's field photograph is NOT validated** — an absence, stated honestly | No located study; plus the Bloomin' Algae look-alike warning (#2) | **X** (absence) | absence-of-evidence; see limits below |

---

## WHAT IS GENUINELY OPEN

- **The SWRO-intake integration.** No located occupant feeds a desalination plant's pretreatment
  decision. This is the sliver our channel design targets — and it is **our reasoning, grade D**,
  until a pilot measures it (`FISHER_INTAKE.md` §11).
- **An automated taxon call at the point of report.** All occupants verify with humans. Whether
  an automated call can replace the expert step for *this* task is exactly the open question
  owned by `IMAGE_DETECTION_PRIOR_ART.md` and E53 — and the honest current answer is that it
  has not been shown.
- **Retention/attrition data for marine fisher reporting programmes.** The Chile paper documents
  failure modes qualitatively; no located source gives a measured retention curve for a marine
  fisher reporting programme.
- **Marine (as opposed to freshwater) community reporting at scale.** Occupants #1–#3 are
  freshwater-cyanobacteria programmes; #4–#5 are marine but human-verified and red-tide-scoped.

## LIMITS

- Occupants #3 and #4 are graded **C**: the programmes are real and citable, but their
  operational details come from the venue page or app-store text and were not independently
  verified at source this round. Do not quote operational specifics of #3/#4 on a slide.
- Finding #7 is a **preprint** — grade **B**, not A, regardless of how strong the cell counts are.
- The 35-fold figure is a **site-and-species-specific** result (ciguatera, Caribbean). It
  supports the *existence* of validated fisher spatial knowledge, not a transferable accuracy
  number for the Gulf or Red Sea.
- Finding #11 is an absence: our search did not locate such a validation. An absence is only as
  strong as the search behind it, and it is not evidence that no such study exists anywhere.

## WHAT WOULD FALSIFY

- A located study validating **taxon-level identification from uncontrolled fisher field
  photos** at useful accuracy would collapse the where/when-not-what boundary (§B #11) and
  change the channel design.
- A located occupant that already feeds an **industrial intake or pretreatment decision** would
  falsify the integration claim as ours.
- A measured **negative** on fisher spatial knowledge in a marine HAB context (hotspot claims
  that fail against cell counts) would undercut the channel's premise.
- Evidence that fisher reporting **reliably degrades** into gaming or noise under incentives
  would strengthen the cry-wolf failure mode beyond the mitigation in `FISHER_INTAKE.md` §9.

## WHAT WE COULD NOT REACH

- The CyanoTRACKer IEEE paper (#3) and Mote's CSIC app documentation (#4) beyond their public
  summaries — hence grade **C** and no operational claims quoted from them.
- The full text of the Puerto Rico preprint's statistical annex; the ~35× figure is from the
  abstract/results as read, and the preprint status caps the grade at B.
- Any Gulf/Red-Sea-specific fisher-LEK or community-reporting study. **None was located this
  round** — the regional evidence gap is real and is an open item for the pilot.

---

*Related: `../architecture/FISHER_INTAKE.md` (the channel design), `../research/EVIDENCE_LEDGER.md`
E54 and forbidden claim #17, `../research/IMAGE_DETECTION_PRIOR_ART.md` (classifier prior art),
`../architecture/DETECTION_LAYER.md` (the detection layer the channel feeds).*
