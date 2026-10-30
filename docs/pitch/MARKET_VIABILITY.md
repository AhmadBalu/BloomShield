# BloomShield — Market Viability Assessment
## Can this actually be sold into the Saudi desalination market, given what the plants already run?

**Buyer note (corrected v4.4).** This file was originally framed around selling *to SWA*. That framing
was wrong and is retired. **SWA** regulates the sector and procures **capital projects** — it does not buy
operational software. **SWPC** tends the PPP/IWP projects and writes the specs — a gate, not a buyer. The
**buyers are the plant operators/developers** running 25-year build-own-operate contracts (ACWA Power,
TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih, Metito), whose operations and performance
functions decide when to start pretreatment. The score below is unchanged by the correction — the
distance-to-sale is the same or slightly better, since an operator can grant a records retrospective
without a procurement process, which SWA cannot.

**Date:** Oct 12, 2026 · **Status:** v4.5 · **Scope:** the commercial-viability question only
**Doc-set revision:** v4.5 (Oct 12, 2026).
**Revision note:** v4.4 adds §3.6 (named commercial prior art). This assessment was first written *before* the prior-art search completed, so it described the layer above us as only *academically* occupied. It is also **commercially** occupied, and §3.6 now names who.
**Companion to:** `../business/BUSINESS_MODEL.md`, `GTM.md`, `SAUDI_FIT.md`, `../research/EVIDENCE_LEDGER.md`,
`../critique/CRITIC_4_INCUMBENT.md`, `../critique/CRITIC_5_EVIDENCE.md`

> **What this document is.** A buyer-side viability assessment. It answers one question — *can this be
> sold to SWA/SWCC today, given the installed plant and the buyer's own stated position* — and it answers
> it the same way the rest of the doc set answers everything: every claim to a source, every source to a
> grade, every modelled number labelled. It is written to survive an auditor, not to win a slide. Where
> the honest answer is "no, not today," it says so.

> **Rules this document obeys (from `EVIDENCE_LEDGER.md` §2).** We do not claim day-level *event*-forecast skill;
> we do not
> propose a physical device; we do not claim a TEP sensor or "zero TEP"; we do not claim membrane
> replacement happens because of a bloom; we quote no *day-level event-forecast* accuracy figure —
> but we do quote our own measured **onset** model (73.9% precision at 61.5% recall, ROC-AUC 0.899,
> 10 of 10 majors (peak ≥35 µg/L) caught before onset, plus 2 of 2 medium on a 572-day unseen California holdout; the satellite-only Gulf
> replication was an honest no-skill), always with its site and holdout attached and never as a Gulf
> figure; every savings figure is
> labelled **SIMULATED** or **ESTIMATED**; no market size without a source; and **no endorsement,
> approval, partnership or support by SWCC, SWA, MEWA, Monsha'at, KAUST or any university is claimed or
> implied — alignment with stated priorities only.** Where `p*` appears, it carries its condition: the
> "act early" headline holds **only while R ≥ ~9**.

---

## 0. THE VERDICT — UP FRONT

| Dimension | Score | One-line justification |
|---|---|---|
| **(a) Fit with their installed technology** | **7 / 10** | The response set we sequence is their **own installed train** — DAF, granular media filtration and UF are already built at SWCC-scale plants, and at least one regional plant runs DAF on a **bypass that is out of service in normal operation**, so the exact lever we would move already exists physically. Software-only, no device, no new construction. |
| **(b) Readiness to actually sell** | **2 / 10** | No plant relationship, no data, no procurement vehicle, no reference plant — and the buyer's own experts name our integration blockers (legacy equipment, data consistency, specialist shortage) in public. A four-student team with a prototype does not get onto a Gulf utility framework, and today it has not had a single operator conversation. |
| **Overall business-readiness to sell into the Saudi IWP market today** | **4 / 10** | Technically adjacent and cheap to adopt; commercially unreachable today. The gap is **relationships and evidence**, not the technology — which is why the score can move, but not without one plant. |

**Read the 4/10 correctly.** It is not a technology verdict (that is the 7) and it is not a quality
verdict (the independent evidence audit scored the *evidence discipline* 6.5/10, `CRITIC_5_EVIDENCE.md`).
It is a **distance-to-sale** verdict: the artefact is close to the plant's installed reality and far from
the plant's procurement reality. The rest of this document is the evidence for both halves.

---

## 1. WHAT BLOOM-RELEVANT PRETREATMENT IS DOCUMENTED AT GULF PLANTS

The viability argument rests on documented cases, not on an assumption about every buyer: **at the
plants in the table below, the equipment a bloom response needs is built and documented** (grades A/B,
named sources). We do not sell treatment; we would sequence a treatment stage that these plants
operate. **Outside these documented cases this is unverified — do not generalise it to "the plant
already has it."**

### 1.1 The installed pretreatment

| Plant | Installed bloom-relevant pretreatment | Source | Grade |
|---|---|---|---|
| **Ras Al Khair** (SWCC flagship, described as the world's largest SWRO plant) | **Enflo-DAF dissolved air flotation + dual media filtration** | IWA *Water Practice & Technology* 7(4), "SWRO pre-treatment design and operation using Enflo-DAF technology" | **A** (peer-reviewed journal) |
| **Al-Zawrah** (FEWA, UAE — regional, not Saudi) | **DAF with flocculation and coagulation**; the DAF **"is equipped with a bypass line and will be out of service during normal operation"**, engaged **only during red tide periods** | IDA paper, "AL-ZAWRAH NEW 10 MIGD SWRO DESALINATION PLANT" | **B** (IDA conference paper, operator-authored) |
| **Sector-wide** | **DAF and ultrafiltration operation has trended upward since the severe Middle East HABs of 2008–09** | *Desalination* 2022, "Fouling control in SWRO desalination during harmful algal blooms: A historical review and future developments" | **A** (peer-reviewed review) |

The generic train a Gulf SWRO plant runs for blooms — **coagulation + DAF, coagulation + granular media
filtration, coagulation + UF/MF, and containment** — is the industry-standard set documented in
IOC/UNESCO–IDA Guide No. 78, Ch. 9 (grade **B**, consensus manual; `EVIDENCE_LEDGER.md` E30–E35). The
point of §1.1 is narrower: at SWCC-scale plants this is not theory — **the hardware is built**.

### 1.2 DAF is installed AND normally bypassed — and what that means

The Al-Zawrah source is the sharpest single fact in this document. A plant with a dissolved-air-flotation
stage does **not** run it all the time. It is **bypassed in normal operation** and brought online for red
tides. Flocculation and coagulation are switched on with it, **only during red tide periods**.

What that means, stated without inflation:

1. **There is a real, discrete operating decision inside the plant** — *bring the bloom-mode pretreatment
   online, or leave it bypassed* — and it is currently made by operators on judgement, ahead of a bloom.
2. **That decision is the one our product is about.** We do not need the plant to install anything: the
   DAF, the bypass line, the flocculation and the coagulation already exist (Al-Zawrah, grade B; Ras Al
   Khair DAF+GMF, grade A). We would move a **tap** and a **dose** through software.
3. **It reframes the sale honestly.** We are not selling a treatment and not selling a forecast. We are
   selling a **timing-and-method decision** on treatment stages the documented plants already
   operate.

**Honest limit on this section.** The Al-Zawrah bypass fact is from a **UAE** plant (FEWA), not a Saudi
one — it is the best-documented instance of the operating pattern, not proof that every SWCC plant
bypasses its DAF. The Ras Al Khair source is a design-and-operation paper; we have **not** established
from it whether Ras Al Khair's DAF is run continuously or also bypassed. §2 treats that gap as the
argument's falsifier, not as an inconvenience to hide.

### 1.3 What the sector's own review names as the next step — and why we must not over-read it

The same *Desalination* 2022 review (grade **A**) names the future direction of the field as
**"intelligent monitoring and prediction of HABs."**

We must read that precisely. The review points at **prediction**. **We do not sell a day-level event
forecast** — we consume a forecast the plant already receives (`PROBLEM_STATEMENT.md` §0) and we supply
the site's own risk from our measured **onset** model. So this sentence is *not* a
vindication of our pitch; if anything it is a caution, because the published direction of the field is
the layer **upstream** of us. It is honest to say the field is moving toward monitoring and forecasting,
that Saudi Arabia has already deployed monitoring and (reportedly) forecasting, and that our product sits
**downstream** of both. The value we claim is the decision the forecast leaves open — see §2.

---

## 2. THE STRONGEST PRODUCT ARGUMENT FOUND: THE "DAF BYPASS DECISION"

This is the best commercial argument the research produced, and it is the one to lead with. It is also
the one to attack hardest, because a judge will.

### 2.1 The argument

> A plant like Al-Zawrah runs its DAF **bypassed in normal operation** and brings the whole bloom-mode
> train — flocculation, coagulation, DAF — online **only for red tides** (IDA, grade B). Bringing it
> online is a **decision made under time pressure, ahead of a load**, and it is made **by operator
> judgement today**. That decision has a cost on both sides: run the train and you spend energy, coagulant
> and filter attrition on a bloom that may not reach you; leave it bypassed and you risk a production-loss
> event like Shuqaiq 2021, where RO production was suspended and ~28% of daily output was lost (grade A,
> E28). BloomShield prices both sides against the plant's own costs and turns the judgement call into an
> explicit **act-now / wait** recommendation, with the **method** selected for the species in the water.

### 2.2 Why this is a real, current, human-judgement decision

- **It recurs.** Blooms are a design condition on this coast, not a one-off: the sector review ties the
  upward trend in DAF/UF operation directly to the 2008–09 HABs (*Desalination* 2022, grade A), and
  Shuqaiq 2021 is a Saudi production-loss event within memory (grade A, E28). A recurring event forces a
  recurring decision.
- **It is asymmetric.** The cost of *not* being ready (a production-loss event) is plausibly larger than
  the cost of pre-positioning a cheap, reversible response. The controller's rule is exactly that
  asymmetry: **act when p > p\*, p\* = 1/(1+R), R = (C_hit − C_mit)/C_fa** — and the "act early" headline
  **holds only while R ≥ ~9**; a 2× error on both costs swings p\* from ~2.4% to ~28.6% and can reverse it
  whenever R drops below ~3 (`EVIDENCE_LEDGER.md` C13). The default R = 10 → p\* ≈ 9% is **SIMULATED**, not
  measured.
- **It is invisible to a raw forecast.** A forecast says a bloom is coming; it does not say whether a
  modest probability justifies the switch, or which of the installed responses to run for *this* taxon.
  That is the gap the decision layer fills.

### 2.3 Why it needs no hardware

Every lever in the argument is already installed at the plant. The DAF and its **bypass line** exist
(Al-Zawrah, grade B); dual-media filtration exists at SWCC scale (Ras Al Khair, grade A); coagulation is
baseline plant practice (Guide No. 78, grade B). BloomShield proposes **no physical device** — it is a
software decision layer that moves a tap and a dose. This is the whole reason the fit score is 7 and not
lower: adoption requires **no new construction and no imported hardware**, which matters directly to a
government buyer's procurement and local-content position (`SAUDI_FIT.md` §6).

### 2.4 WHAT WOULD FALSIFY THIS ARGUMENT (state it before a judge does)

The "DAF bypass decision" argument is only as strong as two facts, and **both are currently unproven for
Saudi plants**. If either falls, the argument weakens and we must say so:

1. **If plants actually run DAF continuously, the bypass decision does not exist.** The Al-Zawrah
   evidence is a **UAE** plant; we have not shown that a **Saudi** SWCC plant bypasses its bloom-mode
   pretreatment. If SWCC plants run DAF (or UF) continuously, there is no switch decision to automate,
   and the wedge in §2.1 largely disappears. *Status: unproven for Saudi plants.*
2. **If the switch decision is already automated, we compete with a control script.** If a plant's
   seasonal bloom-mode SOP is already a rule-chain in its SCADA (raise coagulant / switch to DAF /
   suspend chlorination on a trigger), then our competitor is an internal script, which is a much harder
   sale than competing with nothing (`PROBLEM_STATEMENT.md` §7, open item). *Status: unknown.*

**Grade of the argument itself:** the underlying facts are A (Ras Al Khair, the review) and B
(Al-Zawrah), but the *inference* — that the switch decision is real, recurring, judgement-based and
underserved — is **our reasoning, grade D**, and it is the single most important thing to test with a
plant. It is a hypothesis with strong supporting facts, not a demonstrated fact.

---

## 3. WHAT THEY ALREADY HAVE THAT COMPETES WITH US

A credible viability assessment concedes the buyer's existing capability in full. Three items compete
directly, and one shows how the buyer actually purchases.

### 3.1 The 2025 SWA AI strategy — the direction is national policy

A 2025 **Saudi Water Authority** report, **"AI Applications in The Desalination Industry,"** calls AI
integration **"a vital step."** (Source: Arab News, 14 Sep 2026, "How AI is reshaping the desalination
industry in Saudi Arabia," grade **B**.)

**Concede it plainly:** AI in desalination is not a gap we are filling — it is a **stated institutional
direction** the buyer is already moving on. Any pitch that implies the sector has not thought about AI
is wrong, and a judge will know it. Our honest position is alignment with that direction, **not** novelty
in it. (No endorsement, approval or support by SWA is claimed or implied.)

### 3.2 KAUST's own adoption assessment — the buyer's experts name the ceiling

The same Arab News piece (grade **B**) carries two KAUST-attributed assessments, both of which we should
quote against ourselves before a judge does:

- **Najat Amin (KAUST PhD):** *"Most implementations today sit somewhere between well-validated
  laboratory models and site-specific pilot projects, rather than routine deployment."*
- **Prof. Noreddine Ghaffour (KAUST)** names the obstacles: **the cost and complexity of upgrading
  existing plants**; that *"many facilities use older equipment and systems that may not easily connect
  with modern AI tools"*; that *"AI requires accurate, consistent data to make reliable predictions"*;
  and a **shortage of specialists who understand both AI and desalination.** He predicts AI-driven plants
  *"could handle most routine decision-making by the end of the decade, while engineers move into a
  supervisory role."*

**Concede it — and note what it does to us.** Ghaffour's list is not an argument *for* us; it is the
**buyer's own statement of our exact integration risk** (see §4.3). And his prediction — routine
decision-making handled by AI "by the end of the decade" — sets a **realistic adoption horizon that is
years out**, which is precisely why the readiness-to-sell score is 2. A judge who reads this assessment
learns that even the buyer's own experts expect slow, pilot-level adoption, not a fast product sale.

### 3.3 The published 2026 regional forecasting framework — the layer above us is academically occupied

**"Earth Observation-Based Machine learning for operational forecasting of harmful algal blooms in the
Arabian Gulf and Sea of Oman" (2026)** is a regional ML forecasting framework for this exact sea
(grade **A/B**, peer-reviewed; the repo's own `data/raw/gulf_oman/README.md` states the data box was
*"chosen to mirror the input set of"* that paper).

**Concede it fully.** The forecasting layer for the Arabian Gulf and Sea of Oman is **published,
regional and academically occupied**. This is not a gap we fill — it is a layer **upstream of us that
already has a peer-reviewed owner**. Our product consumes such forecasts; it does not compete with this
paper. It is also the reason we must never present "we predict blooms" as our contribution (forbidden
claim #5; `PROBLEM_STATEMENT.md` §0).

### 3.4 How the buyer actually purchases — established vendors

In **July 2026**, SWA signed a deal with **US-based Energy Recovery**, expected to contribute
**SR137 million (~$36.54M) to Saudi GDP by 2033** (Arab News, Sep 2026, grade **B**).

**Concede it.** SWA buys from **established international vendors** with track records, not from student
teams. This is evidence about *how the buyer buys*, and it is the market fact behind blocker #4 (§4.4).

### 3.5 One reported result that outruns anything we can claim

The same Arab News piece reports an AI-based monitoring deployment at **a Jeddah desalination company**
that reduced power consumption **7%**, cut chemical use **15%** and increased water production **8%** —
attributed as **"a reported example"** (grade **B/C** — attributed, not independently audited).

**Concede it.** These are **reported operational gains** in the buyer's own country, from AI deployments
already running. We have **no measured Saudi gain of any kind** — every Saudi-facing cost and saving figure we hold is **SIMULATED or
ESTIMATED**. (What we *do* hold measured — and never as a Saudi number — is our California **onset**
model: 73.9% precision at 61.5% recall, ROC-AUC 0.899, 10 of 10 majors (peak ≥35 µg/L) on a 572-day unseen holdout; the
satellite-only Gulf replication was an honest no-skill.) Any claim we make must sit below this line, and we should say so out loud rather than invite
the comparison.

### 3.6 The layer is COMMERCIALLY occupied, not just academically — the named incumbents

§3.3 establishes that the forecasting layer above us is academically occupied. A prior-art search
(Oct 2026) shows the **decision and monitoring layers are commercially occupied too**, by named
companies already selling into this region. This section exists because a judge will search these names,
and we would rather have already conceded them.

- **SEAWATCH® (Fugro)** — <https://seawatch.ai/industries/desalination>. Sells *"7-day forecasts of
  intake water quality parameters"* for desalination; states pre-treatment *"(DAF, chemical dosing) can
  be activated **before** the event arrives — not as an emergency response"*; offers *"caution and warning
  thresholds set together with your operations team"*; and a *"Historical earth-observation analysis…
  **up to 40 years of satellite data**"*. Case study: **LIVE since January 2025** at *"a major Middle East
  desalination plant"*, which previously had *"only hours of warning, **too late to activate Dissolved Air
  Flotation systems**."* **This is our DAF-activation argument and our satellite-climatology argument,
  already sold, already live in our region** (vendor material — grade **C**).
- **Spectromarine** — <https://spectromarine.com/>. *"Predictive biofouling control for SWRO
  desalination"*; ships an optical sensor (chlorophyll α/β, phycocyanin, DOM, TOC, turbidity) with
  *"operational integration… SCADA, PLC historian systems and real-time alerts"* and the positioning line
  *"**decision enablement, not reporting**."* Piloted 2023 (vendor material — grade **C**).
- **Luhede et al. 2025**, *Journal of Environmental Management* 373:123288 — peer-reviewed, and derives
  the **same act/wait cost threshold** we do (implied c/d ≈ 3/30 ≈ 10%) for a shellfish fishery.
  Grade **A**. The economics rule is not ours.

**Concede it, and state precisely what is left.** The surviving claim is a **domain transfer** — applying
cost-loss decision theory *at a SWRO intake*, with a no-lysis-constrained response menu — grade **D**,
and **not a moat**: an incumbent with the plant relationship can add it in a sprint. What is *not*
located anywhere is a source publishing that threshold **at a desalination intake**, and SEAWATCH is a
forecasting/alerting product that does not publicly derive an act/wait threshold from cost. That gap is
real but narrow, and calling it a moat would be a lie.

**Effect on the score.** None — downward pressure was already carried in §4.4 (thin moat). It is worth
saying plainly: the market is not empty, it is owned by companies with plant relationships we do not
have. That is the same problem the 2/10 in dimension (b) already describes.

---

## 4. THE FOUR BLOCKERS

These are the four reasons the readiness-to-sell score is 2, not 7. Each is stated with its evidence.

### 4.1 Blocker 1 — the forecast input may not reach plant operators

Our entire product **consumes a bloom forecast the plant already receives.** If the plant does not
receive one, we have no input.

- Saudi Arabia completed deployment of **35 smart monitoring buoys** across ~3,500 km of Red Sea and
  Arabian Gulf coastline in **July 2026**, deployed by the **National Center for Environmental
  Compliance (NCEC)** as part of a **marine and coastal pollution monitoring programme** (Arab News
  27 Jul 2026; The Saudi Times 26 Jul 2026; SPA — grade **B**, ledger E25).
- **The buoys belong to NCEC, not to SWCC operations.** They are an **environmental** monitoring asset.
- **Whether NCEC data feeds SWCC/SWA intake operations is NOT established.** We must say this plainly:
  there is no source in hand showing that the environmental monitoring feed is delivered to, or used by,
  plant intake control rooms.

**Why this is a blocker.** The related ledger claim (E27) that SWCC, ACWA Power and TAQA already run AI
intake-quality models predicting HABs 24–72 h ahead is graded **C — secondary industry analysis,
re-verify before quoting**. So the honest status is: monitoring is real and national (B), the *operational*
forecast that would be our input is **claimed but unverified** (C), and the link between the environmental
network and plant operations is **unknown**. Until that is verified, we cannot assume the plant receives
the forecast we consume.

### 4.2 Blocker 2 — the prediction layer is academically occupied

The forecasting layer for the Arabian Gulf and Sea of Oman is **published and peer-reviewed** (§3.3,
grade A/B), and the repo's own data box mirrors that paper's inputs. There is no room to claim novelty in
prediction, and the field's stated future direction is *toward* prediction and monitoring
(*Desalination* 2022, grade A). We are the layer **below** a solved layer — which is defensible, but it
means we cannot dress up prediction as our contribution, and it means an academic team could extend the
published framework toward the decision layer with no dependency on us.

### 4.3 Blocker 3 — the buyer's own experts name our exact blocker

Prof. Ghaffour's KAUST assessment (§3.2, grade B) is, item for item, a description of why BloomShield
would be hard to deploy:

| Our integration risk | Ghaffour's words (grade B) |
|---|---|
| Legacy plant systems may not connect to a new AI layer | *"many facilities use older equipment and systems that may not easily connect with modern AI tools"* |
| We need clean, consistent operational data to calibrate `R` | *"AI requires accurate, consistent data to make reliable predictions"* |
| We are a small team with no domain-specialist bench | a **shortage of specialists who understand both AI and desalination** |
| Upgrading existing plants is hard and costly | the **cost and complexity of upgrading existing plants** |

**Why this is a blocker.** The buyer's own domain experts have publicly stated the four conditions under
which a tool like ours does not get adopted. We cannot argue our way past that with a pitch; it is
answered only by a **plant that connects us anyway** (see §6, M1).

### 4.4 Blocker 4 — thin moat and incumbent purchasing behaviour

Two independent facts:

- **The moat is thin by our own admission.** The five responses and the no-lysis rule are the industry's
  **published consensus manual** (Guide No. 78, Ch. 9, grade **B**, E30–E35); the decision threshold
  `p* = 1/(1+R)` is **textbook expected-value theory**; the per-action threshold is "a lookup table of two
  or three numbers." What is ours — the calibrated cost pair `(C_hit, C_mit, C_fa)` and the
  species→method pricing — is a **switching cost, not a fortress**, and it is replicable by any competitor
  with the same plant relationship (`BUSINESS_MODEL.md` §5; `CRITIC_4_INCUMBENT.md` §7). The incumbent
  vendor who already holds the historian, the dosing logs, the CIP records and the support contract can
  add an advice-only decision layer in **~one quarter for an estimated $60–150k** (grade **D**, our
  hostile-incumbent reasoning, labelled).
- **The buyer buys from established vendors.** The July 2026 SWA–Energy Recovery deal (§3.4, grade B) is
  the pattern: framework-based, multi-year, established international suppliers. A four-student team with
  no procurement vehicle, no pre-qualification, no in-Kingdom service footprint and no reference plant
  does not get onto a Gulf utility framework — it gets introduced to one sympathetic manager and stalls
  (`CRITIC_4_INCUMBENT.md` §6, grade **D**, labelled).

**Why this is a blocker.** Even if the technology fits and the decision is real, the **route to a signed
contract** is closed today, and the technical moat is thin enough that the incumbent can match it. The
only honest defences are a **first reference plant**, **vendor-neutral independence**, and the
**accumulated plant history** — none of which we hold.

---

## 5. EVIDENCE QUALITY TABLE

Grades: **A** peer-reviewed/primary · **B** credible institutional/news · **C** secondary/industry, plausible but
unverified · **D** our own reasoning · **X** unverified/unknown.

| # | Claim / source | Grade | One-line note |
|---|---|---|---|
| M1 | **Ras Al Khair runs Enflo-DAF dissolved air flotation + dual media filtration** — IWA *Water Practice & Technology* 7(4) | **A** | Peer-reviewed journal, plant-specific; supports "the hardware is installed at SWCC scale." |
| M2 | **Al-Zawrah (FEWA, UAE): DAF on a bypass line, out of service in normal operation; DAF/flocculation/coagulation engaged only during red tides** — IDA paper | **B** | Operator-authored conference paper, not peer-reviewed; the single sharpest fact for §2, but **UAE, not Saudi**. |
| M3 | **DAF/UF operation has trended upward since the 2008–09 Middle East HABs; field's future direction named as "intelligent monitoring and prediction of HABs"** — *Desalination* 2022 review | **A** | Peer-reviewed review; note it points at **prediction**, i.e. upstream of us. |
| M4 | **2025 SWA report "AI Applications in The Desalination Industry" calls AI integration "a vital step"** — Arab News, 14 Sep 2026 | **B** | Credible national news reporting an institutional document; treat the report's existence as solid, its specifics as needing the primary document. |
| M5 | **KAUST quotes: adoption maturity "between well-validated laboratory models and site-specific pilot projects"; Ghaffour's four obstacles; "end of the decade" for routine AI decisions** — Arab News, 14 Sep 2026 | **B** | Attributed expert statements in credible news; the buyer's own experts naming our blockers. |
| M6 | **Reported Jeddah example: AI monitoring cut power 7%, chemicals 15%, raised production 8%** — Arab News, 14 Sep 2026 | **B/C** | Attributed as "a reported example," not audited; **do not quote as a benchmark**, and never as ours. |
| M7 | **2026 regional EO/ML HAB forecasting framework for the Arabian Gulf and Sea of Oman** | **A/B** | Peer-reviewed regional framework; the repo's Gulf of Oman box mirrors its input set (`data/raw/gulf_oman/README.md`). |
| M8 | **SWA–Energy Recovery deal, July 2026; expected SR137M (~$36.54M) to Saudi GDP by 2033** — Arab News, Sep 2026 | **B** | Credible news; evidence of how SWA buys (established vendors, framework scale). |
| M9 | **35 smart buoys across ~3,500 km of Red Sea + Arabian Gulf coast, deployed July 2026 by NCEC (environmental programme)** — Arab News 27 Jul 2026; The Saudi Times 26 Jul 2026; SPA | **B** | Ledger E25; **environmental, not operational**; ownership is NCEC, not SWCC. |
| M10 | **Whether NCEC buoy data feeds SWCC/SWA intake operations** | **X** | **Not established.** No source in hand. This is the hinge of blocker 1. |
| M11 | **SWCC/ACWA/TAQA run AI intake-quality models 24–72 h ahead** — industry analysis | **C** | Ledger E27; secondary; **re-verify before quoting**. The operational forecast we would consume is claimed, not confirmed. |
| M12 | **Alshahri et al. 2021, *Sep. Purif. Technol.* 256:117795 — DAF + liquid ferrate on AOM during blooms** | **A** | Peer-reviewed; relevant because ferrate is oxidative (lytic), reinforcing the no-lysis design rationale. |
| M13 | **Shuqaiq, Red Sea, Aug 2021: RO production suspended, ~28% of daily production lost, pumping to Asir/Jazan cut 30%** — *Desal. Water Treat.* 252 (2022) review | **A** | Ledger E28; the closest thing to a Saudi plant-level bloom cost; a production-loss event. |
| M14 | **2008–09 Gulf event: "70+ plants driven offline, losses above $200,000 per plant per day, emergency water imports"** — HABGuardAI Substack, Jan 2026 | **C — UNVERIFIED** | Secondary/enthusiast source. **Do NOT put on a slide without a primary source.** Report only as "reported." |
| M15 | **Guide No. 78 (IOC/UNESCO–IDA) Ch. 9: the five responses, no-lysis rule, containment actions** | **B** | Ledger E30–E35; consensus manual (regraded A→B in v4.2); the taxonomy is **public**, not proprietary. |
| M16 | **Incumbent build-vs-buy: ~1 quarter, est. $60–150k for an advice-only layer; Gulf procurement is framework-based** — `CRITIC_4_INCUMBENT.md` | **D** | Our hostile-incumbent reasoning, explicitly labelled; commercial judgement, not evidence. |
| M17 | **The "DAF bypass decision" argument (real, recurring, judgement-based, underserved)** | **D** | Our inference from M2/M3/M13; the load-bearing hypothesis to test with a plant (§2.4). |
| M18 | **`p* = 1/(1+R)`, default R = 10, p* ≈ 9%** | **D** | Modelled default, `EVIDENCE_LEDGER.md` E38/C13; **holds only while R ≥ ~9**; uncalibrated without one plant's records. |

**The line that outranks the table:** M14 (the "70+ plants / $200k per plant per day" figure) is **grade C
and unverified** — it came from a secondary enthusiast source and **must not appear on a slide without a
primary source.** The same applies to any ungraded savings figure anywhere in this project: label it
**SIMULATED / ESTIMATED** or leave it out.

---

## 6. WHAT WOULD MOVE THE SCORE — A LADDER

Each rung produces a **specific artefact** and moves the score a **specific, estimated** amount. Rungs are
split into what is **doable on public data already on disk** and what **needs a plant relationship**. All
score-moves are **ESTIMATED (grade D)**.

### 6.1 Rungs doable on public data (no plant relationship needed)

| Rung | Action | Artefact it produces | Est. score move | Why it is public-data-doable |
|---|---|---|---|---|
| **P1** | **Verify or kill E27** (SWCC/ACWA/TAQA 24–72 h intake models) to a **primary** source | A sourced B/A-grade statement, or an honest retraction | Readiness 2 → **3** if verified; stays 2 if it fails | The claim is in the public record at grade C; it needs a primary source, not a plant. **This directly tests blocker 1.** |
| **P2** | **Establish whether Gulf SWCC-scale DAF plants run continuously or bypassed** — mine the published design/operation literature (e.g. the Enflo-DAF paper for Ras Al Khair) | A sourced statement on Ras Al Khair's operating mode | Tech-fit confidence ↑; **readiness +0.5** | Plant design/operation papers are public; §2.4's falsifier #1 is testable without an operator. |
| **P3** | **Determine whether NCEC buoy/forecast data is published or open** | A sourced statement on data availability | Readiness +0.5 if open | NCEC/SPA publications are public; §4.1's hinge is partly testable. |
| **P4** | **Build the species→method table from public sources** (Guide No. 78 + Alshahri 2021) | A public-source taxonomy, graded D | Tech-fit unchanged; **readiness +0.5** (a checkable artefact) | All inputs are public; honest grade stays D. |
| **P5** | **Complete the p\*/R sensitivity analysis and pre-register it** | A published sensitivity table (already largely done, C13) | Readiness +0.5 (credibility, not sale) | Arithmetic on our own model; no data needed. |

**Ceiling of the public-data rungs: readiness ~2 → ~4.** They convert *assumptions* into *sourced
statements* and can **harden or kill** blockers 1 and 2 — but **no public-data rung reaches a sale**, and
none of them calibrates a single number in the cost model.

### 6.2 Rungs that need a plant relationship

| Rung | Action | Artefact it produces | Est. score move | Why it needs a plant |
|---|---|---|---|---|
| **M1** | **One operator signs an NDA and hands over 12–24 months of production / dosing / CIP / turbidity records** | Signed NDA + a filled data-request sheet | Readiness **2 → ~5** | The data is operational and confidential; it is the **entire gate** (`SAUDI_FIT.md` M1; `EVIDENCE_LEDGER.md` C13). |
| **M2** | **Run the P0 Bloom-Cost Retrospective on those records** | A real bloom-cost report, assumptions on page 1, published only with written consent | Readiness +1 | Requires the records from M1; converts SIMULATED numbers into measured ones. |
| **M3** | **Confirm the plant's actual bloom-mode SOP** — does the operator already vary method by species and season? | A sourced answer to the §2.4 falsifier #2 | Tech-fit ↑ if SOP is manual; **thesis dead if it is automated** | Only the plant knows its own SOP; this is the single test that can falsify §2. |
| **M4** | **One paid pilot** — the decision layer runs against the plant's own forecast | A measured avoided-cost number | Readiness **5 → ~7** | Requires M1–M3; the first measured number in the project. |
| **M5** | **One reference plant** — the pilot's result is referencable, with consent | A named, consented reference deployment | Readiness **7 → ~8–9** | A reference is a relationship, not an artefact; it is what shortens the next sale. |

**The honest reading of the ladder.** Every rung that moves the score **materially** (M1–M5) needs a plant
relationship, and today the project holds **none** — no NDA, no records, no introduction that became a
conversation (`SAUDI_FIT.md` §4.2). The public-data rungs are real and cheap, but they raise **credibility**,
not **readiness-to-sell**; they can confirm or kill blockers 1 and 2, and they cannot touch blockers 3
and 4 (the buyer's experts' conditions, and the thin moat against incumbents). **M1 is the whole game.**

**Kill criterion (pre-registered, `GTM.md` §7).** If, after 10 discovery conversations, **no operator can
name a cost they attribute to a bloom season**, the product thesis is falsified — not just the pitch —
and it must be reported as such.

---

## 7. THE HONEST PITCH FRAMING

What follows from this research, ready to say aloud (two to three sentences, no adjectives, every clause
traceable to a source above):

> *"SWCC-scale plants already own the equipment a bloom response needs — Ras Al Khair runs DAF and dual
> media filtration, and at Al-Zawrah the DAF sits on a bypass line and is brought online only for red
> tides. That 'bring it online' call is made by operators on judgement today, and it is exactly the
> decision we put a number against: we consume the bloom forecast the plant already receives, and we predict the site's own risk ourselves from our measured **onset** model — one
> we do not claim day-level *event*-forecast skill — and we tell the operator whether to act now or wait, and which of the responses they already
> own to run for the species in the water. We are not claiming a plant, a partnership, or a day-level event forecast, and
> we have no measured *Saudi* number yet — our California onset model is measured (73.9% precision / AUC 0.899 / 8-of-8 majors on a 572-day unseen holdout; the satellite-only Gulf replication was an honest no-skill) — we are claiming that the switch decision is real, recurring, and
> cheaper to get right than to get wrong, and the only way to prove it is one plant's records."*

**One sentence to add if a judge presses on viability** (because a judge will):

> *"Today we score ourselves 4 out of 10 on readiness to sell into this market: the technology fits what the plants
> already run, but we have no plant, no data and no route onto a framework — and the buyer's own experts
> have publicly named the exact conditions that keep tools like ours at pilot level. We would rather say
> that than pretend the score is higher."*

---

## 8. THE THREE THINGS THIS ASSESSMENT CANNOT CLAIM

Restated here so nothing in §1–§7 is read as more than it is:

1. **No forecast reaches a plant is *established*.** The operational forecast we consume (E27) is grade
   **C**, and whether the NCEC environmental network feeds plant operations is **unknown** (M10). Blocker 1
   stands.
2. **The "DAF bypass decision" is a hypothesis (grade D) with strong supporting facts (A/B).** It is
   falsifiable by two tests (§2.4), neither yet run on a Saudi plant.
3. **No number in this document is measured.** Every cost, threshold and score-move is **SIMULATED,
   ESTIMATED or grade D**. The only hard dependency — and the only thing that moves the score materially —
   is **one plant's records**.

*A reader who trusts this assessment should trust it precisely because it says these three things out
loud.*
