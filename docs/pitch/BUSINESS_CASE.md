# BloomShield — The Commercial Case
## The business half of the MiyahThon pitch. Judge-ready, self-contained, honest about the ceiling.

**Date:** Oct 12, 2026 · **Status:** v4.2 (own content) · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Companion to:** `PROMPT_JUDGES.md` (technical half)
**Scope of this document:** what we sell, to whom, for how much, why they buy, how big it can get, and what we cannot yet claim.

> **Read this first.** Every cost, price and margin figure below is a **modelled or estimated** number, not a measured one. There is **no plant data, no pilot, no paying customer and no signed LOI**. Where a figure is modelled we label it **SIMULATED** or **ESTIMATED** in the line itself. A judge who finds an inflated number should discount the whole deck; so we do not inflate. The ceiling is small and we state it out loud.

---

## 1. THE ONE-PAGER (scannable in 40 seconds)

| Question | Answer |
|---|---|
| **What is sold** | A **forecast-aware adaptive pretreatment controller** — a software **decision layer** for seawater reverse-osmosis (SWRO) desalination plants. It consumes the bloom forecast the plant **already receives** (we do **not** forecast) and answers the two questions the forecast leaves open: **(1) act now or wait?** and **(2) which of the industry's five standard responses to run?** |
| **What it is not** | Not just a forecast — a prediction **and** a decision layer. Not a treatment device. Not a chemical. **Software (P0–P2) plus optional water-quality sensing (P3)** — no proprietary treatment equipment, nothing added to the process train. |
| **To whom** | The operator of a large coastal SWRO plant that (a) already gets a 24–72 h bloom forecast and (b) owns the five-response pretreatment train. In the Gulf: SWCC-operated plants, ACWA Power / Marafiq / PPP SPVs, and the regional IOCs (Veolia Arabia, Doosan, Metito). |
| **At what price** | **P0 Bloom-Cost Retrospective** — SAR 60–120k, **one-off** (the wedge). **P1 Fouling-$ Copilot** — **SAR 15–35k per plant per month**, recurring (the engine). **P2 Advisory integration** — SAR 100–300k one-time (read-only API/historian connection + panel embedding; no write path to plant control) + SAR 15k/month (optional). **P3** share-of-savings alternative — 20–30% of verified avoided cost. *ESTIMATED.* |
| **Why they buy** | Because a bloom's damage is done by the organic matter released when cells are **lysed**, and the industry's own reference guide says so — so the right move is usually **not** to kill the bloom. Avoiding the hit saves far more than a false alarm costs, which means even a ~10% bloom probability justifies a cheap, reversible pre-dose. **The forecast gives a colour; we give a number to threshold against the plant's own costs.** *SIMULATED.* |
| **The number that carries it** | **Act when p > p\*, p\* = 1/(1+R), R = (C_hit − C_mit)/C_fa.** Defaults (all **SIMULATED**): C_hit − C_mit = 250,000 SAR, C_fa = 25,000 SAR → **R = 10 → p\* ≈ 9.1%**. **Condition:** the "act at ~10%" headline holds only while **R ≥ ~9**. At R = 2.5, p\* = 28.6% and the same rule says **wait** on a 10% signal. R is a ratio, so equal errors in both costs cancel — but the default is uncalibrated until one plant's records arrive. |
| **The ask (now)** | **Not a product sale.** Prize/grant funding to cover ~$150–600 of compute plus team travel for the hackathon stage. The real ask is an **introduction**: one plant, one dataset (12–24 months of production, dosing, CIP and turbidity records), under NDA. |

---

## 2. THE MARKET, SIZED HONESTLY

We deliberately **do not publish a TAM** we cannot source. The honest unit is **reachable plants**, not a market-size number.

### 2.1 Reachable plants

The buyer is a **large coastal SWRO plant that already receives a bloom forecast and owns the five-response train.** In the Gulf that is a **low-tens population**, concentrated among SWCC, ACWA Power, Marafiq, the PPP SPVs, and the regional IOCs. *ESTIMATE — we hold no sourced plant census and will not invent one.* This is a **few-buyer, government-anchored market**, which is both why it is slow and why one reference plant opens the rest.

### 2.2 Realistic 5-year capture and resulting ARR

| Scenario | Plants on P1 (yr 5) | ACV each | ARR (SAR) | ARR (USD ≈ SAR 3.75) |
|---|---|---|---|---|
| Conservative | 10 | SAR 300k | SAR 3.0M | **≈ $0.8M** |
| Optimistic | 20 | SAR 300k | SAR 6.0M | **≈ $1.6M** |

**So the ceiling is single-digit-$M ARR, and the top of the range is under $2M.** *ESTIMATED, and derived entirely from our own stated price and a "one plant per quarter" sales assumption — not from any market report.*

### 2.3 The obvious judge question: if the ceiling is ~$1M ARR, why is this worth doing?

Straight answer, no deflection:

1. **This is not a venture-scale business, and we will not pretend it is.** A fund that needs a $50–100M-ARR path cannot return its capital here. The honest commercial shape is a **small, profitable, niche B2B software company** — fundable by **grant, strategic or acquisition**, not by a venture cheque. Saying this is the point: a judge who sees the ceiling stated plainly trusts every other number in the deck.
2. **It is worth *winning the hackathon* because the judged criteria are technical AND commercial *viability* — and viability is not the same word as scale.** A working decision layer for a national water-security risk is a complete, buildable, cheap-to-falsify artefact. The competition rewards a defensible, well-evidenced business model, not the biggest TAM.
3. **It is worth *doing* because the underlying problem is a water-security event, not an OPEX line.** When a bloom takes plants offline (Shuqaiq, Red Sea, Aug 2021: RO production suspended, **~28% of daily production lost** and pumping to the Asir and Jazan regions cut **30%**; the 2008–09 Arabian Gulf: weeks to months of shutdowns), the loss is **uptime, chemicals and pretreatment overload** — not dead membranes. A cheap software layer that produces a documented decision during an abnormal event is national-resilience infrastructure. That is a real reason to build it, independent of whether it becomes a large company.
4. **The honest growth axis is not "all water."** It is **adjacent hazards on the same rails** — turbidity events, oil, brine intrusion, seasonal organic load. Same plant, same decision layer, more decisions. We treat that as an unproven expansion path, not a sized market.

---

## 3. UNIT ECONOMICS — THE ARITHMETIC, SHOWN

Every figure below is **ESTIMATED**. We show the working so a judge can check it.

### 3.1 The table

| Line | **P0 — Bloom-Cost Retrospective** | **P1 — Fouling-$ Copilot** |
|---|---|---|
| Price | SAR 60–120k **one-off** (mid **SAR 90k**) | SAR 15–35k/plant/month (mid **SAR 25k/mo**) |
| Annualised revenue | SAR 90k (non-recurring) | **ACV ≈ SAR 300k** |
| Incremental COGS | Analyst time (services-like) | 10–15%: cloud, model maintenance; Copernicus data = $0 |
| **Gross margin** | **ESTIMATED 30–50%** on a fully-costed basis (dominated by human analyst time). Cash-basis higher because student labour is in-kind — **do not bank on that.** | **ESTIMATED 85–90%** (software only) |
| CAC | shared | **SAR 150–400k** (high-touch, P0-led B2B) |
| Payback (on P1 gross profit alone) | — | see §3.2 |
| Renewal logic | — | switching cost rises with history depth; target >90% gross retention |

### 3.2 Payback — worked explicitly

Payback = CAC ÷ (ACV × gross margin). Using ACV = SAR 300k:

- **Low CAC, high margin:** 150,000 ÷ (300,000 × 0.90 = 270,000) = **0.56 yr ≈ 7 months**
- **Mid CAC, mid margin:** 275,000 ÷ (300,000 × 0.875 = 262,500) = **1.05 yr ≈ 12.6 months**
- **High CAC, low margin:** 400,000 ÷ (300,000 × 0.85 = 255,000) = **1.57 yr ≈ 18.8 months**

**Payback on P1 gross profit alone: ~7–19 months.** If a paid P0 also lands first (SAR 90k at, say, 40% margin = SAR 36k gross profit), payback shortens by roughly **2 months**. This is not "inside year one" in cash terms at the high end — we state the range, not the best case.

### 3.3 The honest read on CAC (this is where the business is fragile)

CAC of SAR 150–400k against an ACV of SAR 300k is **50–133% of first-year revenue**, and **57–153% of first-year gross profit**. At a "one plant per quarter" cadence, the company acquires ~4 plants/year ≈ **SAR 1.2M of new ARR against ~SAR 1.1M of CAC burn** — meaning **at this CAC the company does not self-fund; every plant is bought with investor money.** That is a disclosed problem, not a solved one. The only fix is to **cut CAC 3–5× through a signed channel** (a pretreatment EPC or a coagulant/membrane vendor attaching our decision layer to kit they already sell). Until that channel is *signed*, the CAC figure is the cost of conversations, not of contracts.

### 3.4 The one metric we actually run the business on

> **P0 → P1 conversion rate.** The number of paid P0 retrospectives that convert into a paid P1 subscription.

Not ARR. Not plant count. **Conversion**, because it is the single test of whether this is a software company or a consultancy (see §4). Our pre-registered target and falsifier:

- **Target:** ≥ **1 of the first 3** paid P0 audits converts to a paid P1 subscription within 12 months.
- **Falsifier:** if after **3 paid P0 audits none converts**, the model is a services firm, not software — and we will report that null result rather than rebrand it.

---

## 4. THE WEDGE — WHY THE FIRST SALE IS AN AUDIT

### 4.1 Why an audit is the right first sale

The **P0 Bloom-Cost Retrospective** asks the plant for its **own records** and returns a number: *what did your last bloom actually cost this plant* — CIP, chemicals, uptime, membrane amortisation — with every assumption on page one.

- **Cheap and checkable.** The buyer can dispute a coefficient; they cannot dispute that the records are theirs. Operators do not buy metrics they cannot check.
- **No integration, no hardware, no behaviour change.** It requires an NDA and a spreadsheet export. It does not touch the control room, so it dodges the safety case and the procurement vehicle entirely.
- **It is the demo.** The report *is* the product artefact — if the numbers are real, the recurring layer that produces them live sells itself.
- **It produces the calibration data.** The audit is where we measure the plant's **false-alarm cost (C_fa)** and **hit cost (C_hit)** — the pair that calibrates **R** and therefore **p\***. Without it, every threshold stays a modelled default.

### 4.2 The VC objection, answered head-on

> *"A one-off bespoke audit on one plant's records, delivered by humans, is a consultancy deliverable — 20–40% margin, not 85–90% — and the base rate is that one-off studies do not convert to software. They convert the vendor into a services firm."*

**That objection is correct about the base rate and we do not wave it away.** Our answer is structural, not rhetorical:

1. **We concede P0 is services-like.** Its margin is **ESTIMATED 30–50%**, not 85–90%. We do **not** claim P0 is the software business; we claim P0 is the **wedge into** the software business.
2. **The conversion is the whole thesis, and it is a testable, pre-registered event** (§3.4). We do not assert that P0 converts; we state the target (1 of first 3) and the falsifier (0 of 3 → it is a consultancy, report it).
3. **The design difference from a consultancy:** the audit is generated by the **same code** that becomes P1. It is not a bespoke human study; it is the retrospective mode of the software. The human cost is in getting the records, not in producing the report.
4. **We sell the audit below the software price to remove the budget friction**, and we offer **P3 (share-of-savings)** whenever procurement says "no budget," which converts a budget objection into a measurement problem — our strength.

**Bottom line:** if P0 does not convert, the VC is right and we are a consultancy. That is a live risk we name, not a risk we have eliminated.

---

## 5. THE MOAT, HONESTLY

### 5.1 What is actually defensible

| Asset | How defensible, honestly |
|---|---|
| **The calibrated cost pair (C_fa, C_hit) measured on one plant** | **Weak-to-moderate.** It is *this plant's* numbers. A competitor with the same relationship gets them in one pilot. Its value is that it makes *our* threshold defensible to *this* buyer — a switching cost, not a fortress. |
| **The operational response taxonomy priced per species** | **Weak.** The five responses and the no-lysis rule are the industry's **public manual** (IOC/UNESCO–IDA Guide No. 78, Ch. 9 — grade **B**). What is ours is the *pricing* of each method against the plant's cost structure, and the species→method mapping. Useful, not patentable. |
| **The auditable decision log** | **Moderate in a regulated market.** A logged, repeatable record of *why* the plant dosed or throttled on a probability is exactly the artefact a regulator or an insurer asks for after an event. It becomes more valuable the more events a plant logs. |

### 5.2 What is not defensible

**Anyone can build a dashboard.** A per-action threshold is a lookup table of two or three numbers — an afternoon's work. **We do not claim the code is the moat.** The physics is published; the threshold is textbook expected-value theory; the taxonomy is the industry's own manual.

### 5.3 The hardest commercial question in the deck: why doesn't the forecast provider just add this?

Because **they can, cheaply, and we cannot pretend otherwise.** An incumbent water-analytics / SCADA vendor who already holds the historian, the dosing logs, the CIP records and the support contract could add an advice-only decision layer with **1–2 engineers in one quarter for roughly $60–150k** (*ESTIMATE, from our own hostile incumbent review*). They hold the plant relationship, the sensors and the data clearance **before we do**. On these numbers, our moat against them is "a quarter of one engineer."

So the honest answer is not a defence of the moat — it is a **strategic repositioning**:

1. **We do not claim a durable technical moat against the incumbent.** We claim a **first-mover position on the reference plant** and on the **calibrated cost pair** that a competitor must replicate plant-by-plant.
2. **The defensible position is independence, not code.** We are a **plant-agnostic, vendor-neutral, auditable decision layer** — it runs on *any* vendor's forecast feed and does not lock the plant into one analytics stack. An operator who already distrusts a single-vendor bundle has a reason to buy us that the incumbent cannot offer.
3. **The winning move is to be acquired by, or partner with, exactly that incumbent** — not to out-engineer them (see §9). If the demand is real, the incumbent *is* the exit.
4. **This is the single biggest commercial risk in the deck.** We list it as such. The falsifier is our operator conversations (Q2): if a plant says "our SCADA vendor already does this," the thesis is dead and we report it.

---

## 6. COMPETITIVE LANDSCAPE

| Who | What they do today | What they do **not** do |
|---|---|---|
| **Forecast providers** (CMEMS, IEO, ASIMUTH bulletins) | Free/subsidised bloom forecasts | No cost translation, no response loop, no plant history, no act/wait rule |
| **Gulf operators' own AI intake models** (SWCC, ACWA Power, TAQA) | Predict HABs / high turbidity **24–72 h ahead** (grade **C**) | They predict **that** a bloom comes; they do **not** select the **method by species** or price **act-vs-wait** against the plant's own costs. **We consume their forecast and sit downstream of it — not against it.** |
| **SCADA / plant-historian vendors** | Trends, alarms, dashboards | No bloom-exposure model, no cost model, no method selection, no probabilistic act/wait rule |
| **The plant's own pretreatment train + seasonal SOP** | Dial up coagulant/oxidant by instinct and SOP | No economics, no per-species sequencing, no per-action threshold; the instinct route (oxidant) adds lysis |
| **Consultants / lab studies** | Ad-hoc bloom studies and jar tests | Not a recurring product; no control loop |

### The narrow gap, stated honestly

> **The "unoccupied space" version of this claim is retracted.** What was found: **SEAWATCH® (Fugro)** already sells 7-day desalination intake forecasts and states pretreatment (DAF, chemical dosing) "can be activated before the event arrives"; **Spectromarine** already sells "predictive biofouling control ... decision enablement, not reporting" (both vendor material, grade **C**); **Luhede et al. 2025** already applies the identical act/wait cost threshold, to a shellfish fishery (grade **A**).

We hold what survives as **grade D — a domain transfer, not an asset.** A negative search result is a to-do, not a moat — and here the search did not even come back negative. Possible explanations include "not worth doing" — we treat that as a live risk, not a compliment. The falsifier is ten operator conversations (Q2): if one plant says "we already vary method by species and season," the wedge is smaller than we claim.

**What is genuinely ours, in the words of our own hostile incumbent:** *at most* a **domain transfer (grade D)** — applying an explicit expected-value threshold to a probabilistic bloom forecast **at an SWRO intake**, per response action, with the false-alarm cost (C_fa) as a first-class term — and selling the **retrospective (P0) as the wedge**. The threshold itself is not novel (Luhede et al. 2025 applies it to a fishery; the cost-loss ratio is textbook), and everything else — the five responses, the no-lysis rule, species/method matching — is a re-labelling of published consensus.

---

## 7. THE GO-TO-MARKET PATH

The path is deliberately slow-honest: **Gulf water procurement is government-anchored, framework-based and measured in years, not quarters.** A vendor with no procurement vehicle, no pre-qualification and no reference plant gets introduced to one sympathetic manager and stalls. We plan for that.

| Stage | What happens | Deliverable we bring | Realistic timing |
|---|---|---|---|
| **0. Intro** | Mentor / SWCC introduction; 15 minutes | One-pager + verified Shuqaiq / 2008–09 timeline | Pre-final, Dec 2026 |
| **1. Discovery** | 30-minute, cost-questions-only conversations; we listen | Nothing — we learn their currency (uptime, chemicals, compliance) | Dec 2026 – Q1 2027 |
| **2. Data talk** | NDA + aggregated 12–24 months of records | Data request sheet; on-prem/aggregated ingestion design | Q1 2027 |
| **3. P0 retrospective** | **Free or subsidised on one event** — the wedge | Bloom-cost report, assumptions on page one | Q1–Q2 2027 |
| **4. Paid P1 pilot** | One plant, one paid subscription | Forecast-aware decision layer on one plant | Q2–Q3 2027 |
| **5. Reference plant** | Verified avoided cost; the plant becomes the proof | Post-event savings report | Q3–Q4 2027 |
| **6. Regional rollout** | Reference plant opens SWCC / ACWA / PPP SPVs | Attach via EPC / vendor channel | 2028+ |

**The funnel that produces stage 3:** 40 named targets → 12 conversations → 3 data conversations → 1 retrospective draft (from public data, on us) → 1 paid/subsidised P0 → 1 pilot LOI.

**Channel (the CAC fix, if it works):** a pretreatment EPC or coagulant/membrane vendor attaches our decision layer to kit they already sell — we get distribution, they get a differentiator. **Do not partner with a vendor whose revenue rises with over-dosing** (their volume fear is our value). **Until a channel is *signed*, CAC stays at SAR 150–400k and the company does not self-fund.**

**Kill criterion (pre-registered):** if, after 10 discovery conversations, **no operator can name a cost they attribute to a bloom season**, the pain is not owned by operations and the product thesis is falsified — not just the pitch. We report it as such.

---

## 8. THE FUNDING LADDER

### 8.1 What is needed **now** — the hackathon stage, not a product sale

> **Be explicit: the current ask is for the hackathon stage. We are not asking a judge to buy a product.**

| Item | Cost |
|---|---|
| Cloud compute + storage | $50–200/month |
| Copernicus / CMEMS data | $0 |
| Dashboard / visualisation tooling | $0 (open source) |
| Developer time | 4 students, in kind |
| **Total near-term cash** | **~$150–600** (compute) plus team travel |

The real ask at this stage is **non-cash**: an **introduction to one plant** and its records. Prize/grant money covers compute and travel; the introduction is what actually de-risks the project.

### 8.2 What is needed **later** — the pre-seed

| Round | Amount | Buys |
|---|---|---|
| **Pre-seed (2027)** | **SAR 600k–1.5M (~$160–400k)**, *or* a non-dilutive equivalent | One plant integration + two hires; convert one retrospective into one paid Copilot and one reference plant |
| **Seed-ready (post-pilot)** | Only if the pilot shows verified avoided cost | 2–4 plants on P1 |

### 8.3 Non-dilutive Saudi options (alignment, **not** endorsement)

For a company with this profile, **non-dilutive national capital exists** — **Monsha'at**, **KAUST Innovation**, **Wa'ed-type corporate venture**, and **national technology-development programs**. These are **available instruments we are aligned with**, not approvals and not endorsements. *(We name them because they exist; we claim no relationship and no support from any of them.)*

**The honest tell:** reaching for non-dilutive capital is itself the admission that this is **not a venture-scale business** (§2.3). Non-dilutive grants fund a research project or a services SME; they do not resolve the venture question. We would rather say that plainly than pitch a SAFE we cannot justify.

---

## 9. THE EXIT / WHY IT MATTERS

**Who acquires this, and why — stated without hype:**

- **The likely acquirer is the incumbent we already compete with in the analysis (§5.3):** a water-analytics / SCADA vendor, a pretreatment **EPC**, or a **coagulant / membrane supplier** that wants a decision layer as a feature on kit it already sells and plants it already serves.
- **Why they buy:** to add a **defensible, vendor-neutral decision layer** and the **calibrated cost pair + reference plant** to a product they already sell into these plants — cheaper than building and proving it themselves from scratch.
- **The honest multiple:** **ESTIMATED 2–4× ARR** *(from our own hostile investor review, not a sourced comparable)*. At $0.8–1.6M ARR that is roughly **$2–6M** — which, for a venture fund, is **likely less than capital raised**, and therefore not a venture exit. For a **grant- or strategic-funded** company it is a fine outcome.
- **The utility-alternative:** a national operator could build it in-house. That is a real substitute and we treat it as one.

**Why it matters regardless of exit:** Saudi Arabia is among the world's largest producers of desalinated water, and a bloom-induced outage is a **water-security event, not an OPEX line**. A cheap software layer that turns a forecast into a **documented, defensible decision** during an abnormal event is resilience infrastructure for the Kingdom — and it produces the audit trail that regulators and insurers ask for after the fact. That is the reason to build it; the exit is secondary.

---

## 10. THE THREE THINGS THIS BUSINESS PLAN CANNOT YET CLAIM

We end where the honest judge's scepticism starts. **These three are not caveats — they are the load-bearing unknowns.**

1. **It has no plant data.** There is no pilot, no plant records, and therefore **no measured number anywhere in this document.** Every cost, price, margin, threshold and ARR figure is **SIMULATED or ESTIMATED**. In particular, **R = 10 and p\* ≈ 9.1% are modelled defaults, not measurements** — and the "act at ~10%" headline holds **only while R ≥ ~9** (at R = 2.5, p\* = 28.6% and the rule says wait). The single hard dependency is one plant's false-alarm and hit records.
2. **It has no proven conversion and no paying customer.** There is **no LOI, no signed pilot, no paid P0, and no evidence that a retrospective converts to a subscription.** The entire software-vs-consultancy question rests on the **P0 → P1 conversion rate** (§3.4), which is currently **0-for-0** and unproven.
3. **It has no defensible moat against the incumbent who already owns the plant.** The taxonomy is the industry's published manual, the threshold is textbook expected-value theory, and the incumbent holds the historian, the sensors and the support contract. **On their numbers, they can build our advice-only layer in one quarter for less than we would charge to integrate it.** Our only honest defences are a first reference plant, vendor-neutral independence, and the calibrated cost pair — none of which we have yet.

**A judge who trusts this deck should trust it precisely because it says these three things out loud.**
