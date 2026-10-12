# CRITIC 4 — The Incumbent Speaks
## A hostile review from the product lead of a Gulf water-analytics / SCADA vendor

**Date:** Oct 12, 2026 · **Author:** product lead, incumbent vendor (sells into Gulf SWRO)
**Posture:** I already sell into these plants. I am not guessing at the buyer; I am the buyer's
existing supplier. Everything below is my commercial read unless labelled otherwise.

---

**VERDICT: IGNORE THEM — and quietly let the market teach them the lesson. Threat score: 2/10.**
They are not a competitor; they are a feature request I have not received yet. I would not build
their product today, would not acquire them, would not partner — but I would note the reference
plant and the pricing taxonomy, because that is the only asset they could ever make me want.

### The kill shot

The moment one operator asks me "can the platform tell us when a bloom justifies pre-dosing, and
which of our standard responses to run?", I add a cost-weighted threshold and a response table to
the dashboard my engineers already sit inside — one quarter, one engineer, on data I already hold
under the support contract. Their product then becomes a line in my next release note, with my
logo, my framework agreement and my field service behind it. The only reason I would not bother is
that the demand is unproven — which is exactly why they are a 2, not a 6.

### Ranked objections

**1. "Every incumbent either forecasts, or runs one fixed treatment train regardless of what is
blooming."**
*Counter:* The taxonomy they call proprietary is published — Chapter 9 of IOC/UNESCO–IDA Guide
No. 78, written by the pretreatment practitioners themselves (their E30–E35, grade A). That guide
states the no-lysis rule, the DAF/GMF/UF conditions and the containment actions in its own words.
It is the industry's public manual, not knowledge they mined. And the "fixed train" caricature is
false: DAF plants were designed *for* red tides (their E9, Ghallilah RAK), and seasonal bloom-mode
SOPs — raise coagulant, switch to DAF, suspend chlorination — already exist as general industry
practice. *Must prove:* that plants with the right train do **not** already vary method by species
and season — i.e. that they sell into a vacuum rather than an SOP they have not seen yet.

**2. "Nobody was found choosing whether to act now or wait, and which treatment for which species,
from a probabilistic forecast."**
*Counter:* An argument from absence — their own ledger grades it **X, "unproven novelty — treat as
risk, not asset"** (E21). A negative search result is a to-do, not a moat. The threshold they call
the differentiator, `p* = 1/(1+R)`, is textbook expected-value theory; any engineer tuning a
flow-paced dose already reasons "is acting worth the risk of not acting." *Must prove:* that no
plant or vendor does probabilistic act/wait today. Their own Q2 — ten operator conversations — is
the falsifier; if one plant says "we already do this," the thesis is dead.

**3. "Our moat is a calibrated cost pair measured on a real plant."**
*Counter:* That is a moat only against someone with no plant relationship. I hold the historian,
the dosing logs, the CIP records and the support contract for the plants I serve — the data they
beg for under NDA is what my service engineers already have. In the plants I cover, I am there
first by definition, so their per-plant calibration becomes *my* by-product. *Must prove:* a plant
relationship I do not already have, or a method so much better that a plant switches supplier to
get it. Neither is shown.

**4. "Our highest tier is Response Control — integration at SAR 250–600k plus a monthly fee."**
*Counter:* I would never let a third party's student-built layer touch my control loop, and no
sane plant would either. Write-back to a DCS needs a safety case, interlocks, SIL-rated logic,
commissioning and a liability chain ending in someone with insurance and a service organisation.
They have none. Their own architecture concedes it: "advice only, human-in-the-loop; write-back
only after the plant's own safety case." That is not a tier; that is a PDF. *Must prove:* a safety
case, commissioning record, functional-safety capability and indemnity — none producible by four
students in the timescale that matters.

**5. "We sell the decision downstream of the forecast the plant already gets."**
*Counter:* Then they are a feature on a feed *I* already integrate and *I* already pay for —
adding a rule to a pipeline I own. Sitting downstream of my own feed is the weakest possible
position: I can price their rule at zero and still win the account, because the plant trusts my
support contract more than a startup. *Must prove:* the decision layer is separable and valuable
enough to buy standalone, i.e. that a plant will run a second vendor's logic on my feed rather than
ask me to add it.

**6. "One plant per quarter realistically; CAC SAR 150–400k."**
*Counter (general procurement practice, labelled as such):* Gulf desalination is bought through
framework agreements, tenders and multi-year support contracts, with local-content and
service-organisation requirements. A vendor with no procurement vehicle, no pre-qualification, no
in-country service footprint and no reference plant does not get onto a framework — it gets
introduced to one sympathetic manager and stalls for years. Their CAC is the cost of conversations,
not of contracts. *Must prove:* a signed, paid, referenced deployment inside a procurement vehicle
— not an LOI.

**7. "Anyone can build a dashboard — but the threshold is per action."**
*Counter:* A per-action threshold is a lookup table of two or three numbers — a morning's work, not
a moat. Their hero slide is a config screen. *Must prove:* per-action thresholds are empirically
hard to set without their data — i.e. that they are not simply "cheap action, low bar; expensive
action, high bar," which any operator already knows intuitively.

### What is genuinely new

- **Applying an explicit expected-value threshold to a probabilistic HAB forecast, per response
  action, with the false-alarm cost (`C_fa`) as a first-class term.** I have not seen that
  productised; it is the one genuinely novel idea.
- **Selling the retrospective (P0) as the wedge** — an audit on the plant's own records before any
  subscription. A smart, honest GTM insight, well argued.
- **Insisting on calibration from a real cost pair, not literature defaults** — right instinct, rare
  in a student pitch.
- Everything else — the five responses, the no-lysis rule, species/method matching — is a
  re-labelling of published consensus, not new.

### Build vs buy — numbers I would actually use (ESTIMATE)

My engineering-order-of-magnitude estimate, not sourced, assuming I already hold the historian
feed, the forecast integration and the plant relationship.

- **Build:** 1–2 senior engineers, one quarter to an advice-only decision layer (threshold engine +
  response table + audit log), roughly **$60–150k** fully loaded; another quarter and **$100–200k**
  for safety-cased write-back with interlocks and commissioning.
- **Buy:** their P2 ask (SAR 250–600k one-time) buys the same advice-only layer at a *higher* price
  than building it, without the safety case. There is no buy case at their price.
- **Conclusion:** if demand appears, I build in one quarter for less than they charge to integrate.
  Their moat, on these numbers, is a quarter of one engineer.

### Confidence in my criticism

- **Sourced / high confidence:** taxonomy and no-lysis rule are published in Guide No. 78 (their
  E30–E35); their novelty claim is self-graded X (E21); write-back needs a safety case (their own
  architecture concedes it); Gulf forecasting is already deployed (E25–E27).
- **Judgement, labelled:** build cost and timeline, procurement friction, and the claim that
  operator SOPs already partly cover method selection are my commercial read from general industry
  practice — plausible and, I would bet, correct, but not evidenced in their ledger.
- **Where I could be wrong:** if their operator conversations (Q2) show plants truly run one fixed
  train with no seasonal SOP, their wedge is realer than I have allowed. That is the single test
  that would move me off IGNORE.
