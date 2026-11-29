# Review D — hostile panel read of the BloomShield deck

**Prepared for:** the presenting team, before the defence
**Basis:** `SLIDE_TEXT.md` (13 slides), `TermPaper/main.tex`, `THE_CASE_FOR_BLOOMSHIELD.md`,
`CASE_STUDY_CALIFORNIA.md`, plus `MODEL_CARD.md`, `POC_REPORT.md`, `PRESENTATION_TALK_TRACK.md`
and `train_champion.py`.
**Method note:** every number below was checked against the repo, and the committed trainer was
re-run (`python3 train_champion.py`, sklearn 1.9.1) on this machine. Where the re-run disagrees with
the deck, that is stated as a finding, not an opinion.

**Standing constraints honoured:** impacts are lost water production only; no ecological framing;
advisory only, no actuation path; no Israeli sources or cases.

---

## (a) The argument map, and where it breaks

The deck runs one chain:

| # | Slide | Move | Load-bearing claim |
|---|---|---|---|
| 1 | 00 | Hook | A bloom costs production days, not equipment |
| 2 | 01 | Frequency | ≈3.13/yr, all Nov–Apr — seasonal, not decadal |
| 3 | 02 | Mechanism | Pretreatment gets cells (90% chl) but not TEP (30%), so output falls |
| 4 | 03 | Gap | Forecasts exist; decisions don't |
| 5 | 04 | Concede | Skill decays with horizon, so we work short |
| 6 | 05 | Rule | p* = C_alarm/(C_miss + C_alarm), calibrated per plant |
| 7 | 06 | Product | Live, one screen, bilingual |
| 8 | 07 | Architecture | Intake record does the work; satellites set the stage; advisory only |
| 9 | 08 | Proof | 0.899 AUC, 10/10 majors, 10 d lead, 73.9% precision |
| 10 | 09 | Credibility | Four failures on the record |
| 11 | 10 | Moat | Not the model — the record, the calibration, the audit trail |
| 12 | 11 | Plan | Sequenced: get record → calibrate → pre-register → validate |
| 13 | Team | Ask | 12–24 months of one plant's records |

The chain is well-built at the level of a *story*. It breaks at five joints, and three of the breaks
are self-inflicted — the deck's own adjacent slides contradict each other.

**Break 1 — slide 2 → 3: frequency of a satellite threshold becomes frequency of a production loss.**
Slide 2 proves that a 5 µg/L chlorophyll threshold was crossed 3.13 times a year in one box. Slide 3
proves that algal material fouls membranes. Nothing joins them: there is no evidence that any of
those 90-odd crossings in 28 years cost a plant a day of output. The deck's own source document is
explicit that the figure is "a frequency, not a loss" (`THE_CASE`, §10). The bridge is asserted by
proximity, and a hydraulics panellist will walk across it and find no floor.

**Break 2 — slide 3 → 4: two different gaps, only one evidenced.**
Slide 3 establishes a *detection* gap (TEP passes). Slide 4 asserts a *decision* gap ("nobody answers
what it costs"). The evidence for the decision gap is that national services issue probabilistic
advisories twice weekly. That is evidence that forecasts are probabilistic, not that operators lack
decision support. The slide needs the operator-behaviour evidence the paper actually collected —
five-plus practitioners rejected the fouling-cost framing (paper §VII) — which is a *much* better and
much more uncomfortable fact, and it is buried in the paper rather than on the slide.

**Break 3 — slide 5 → 6: the honesty is spent, then spent again.**
Slide 5 concedes that skill decays with horizon and says "we don't sell a far look." Slide 6 then
introduces a threshold whose calibration requires two costs that no plant has supplied. The
concession is real; the slide after it asks the audience to accept an uncalibrated number as though
the concession had bought credibility for it.

**Break 4 — slide 6 → 9: the operating point is an assumption that gets reported as a result.**
p* ≈ 9% comes from 25k/250k SAR, which the case study labels *modelled, not measured at a named
plant*. Slide 9 then reports precision at "the 9% operating point" as a measured performance figure.
The measurement is real; the point it is measured at is an assumption. A panel that notices this can
make the whole results slide look derived rather than observed.

**Break 5 — slide 11 → 12: the moat is the ask.**
Slide 11 says the advantage is twelve to twenty-four months of a plant's record — data that "can't be
scraped, bought or synthesised." Slide 12 says step one is to go and get that record. So the moat is
a thing the team does not have, and the plan is to acquire it. Stated in that order it reads as
circular; stated the other way round ("the barrier is a data-sharing relationship, and we are asking
for the first one") it is honest and still defensible.

**Three places the deck undercuts itself**

1. **Slide 5 vs slide 9.** "We don't sell a far look… the horizon where the signal still holds"
   against "10 d median warning." If the horizon is seven days, a ten-day warning is not a longer
   look, it is a different metric — and it is the metric most exposed to attack.
2. **Slide 8 vs slide 10.** "The satellites just set the stage" against "satellite ocean colour
   merged into the model: 0.899 → 0.880, dead" and "satellite-only: no skill." Satellites did not set
   the stage; they were tested and removed twice. The honest line is "satellites are context and
   display; the model does not need them."
3. **Slide 11 vs slide 9.** "Almost nobody has the record" against a proof built entirely on free,
   public, downloadable pier data — the opposite of a moat.

**Where it overreaches**

- "No published system carries a calibrated cost–loss threshold for a specific intake" — a universal
  negative with no search protocol behind it.
- "Almost nobody has the record" — every plant has a historian. What is rare is *access*, not data.
- "Ten of ten major blooms" — true only under a tier definition that excludes the two events the
  seasonal-p90 definition calls misses.
- "With this plant's numbers → p* ≈ 9%" — there is no plant.
- "86 requirements specified before the first model line" — a checkable process claim with no dated
  artifact in the repo to support the ordering.

---

## (b) The 15 hardest questions, ordered by damage

Each answer is written to be spoken in 60–90 words. "**Exposed**" means the team cannot currently
answer it honestly *as the slide is worded* — the slide or the claim has to change.

---

### Q1. "Your forecast window is seven days. Where does a ten-day median warning come from?"

**Why it is dangerous.** It is arithmetic, it is checkable in ten seconds, and it is the headline on
the results slide. The committed trainer's `lead_days()` takes the *earliest single alert* in the 30
days before an episode start (`train_champion.py`, l.155–158, `cap=30`). So one isolated probability
spike three weeks early banks a 30-day "lead". That is a search window, not a warning.

**Answer.** "The validated claim is seven days, and the ten-day figure does not survive contact with
the code. Our lead metric took the earliest alert in a 30-day look-back, so a single spike counted.
Recomputed as an unbroken alert run into onset, the ten majors give a median of **3 days, range 1–8**
— which is exactly what a seven-day horizon should produce. The honest slide is: 10 of 10 majors
caught, median 3 days of sustained warning; the act-now tier gives 2–6 days at 73% precision."

**Why this answer works.** It concedes a real defect, replaces it with a number computed from their
own artifact, and the replacement is *consistent* with the model they described. A panel forgives a
corrected metric; it does not forgive a metric that contradicts itself. **Exposed** — the slide must
change before the defence, not during it.

---

### Q2. "How many blooms were in your holdout — ten, eight, or twelve?"

**Why it is dangerous.** The repo carries three event enumerations and the deck quotes only the most
flattering. `CASE_STUDY_CALIFORNIA` prints an eight-event table in which **M2 is missed and only six
of eight carry a lead**, then two sections later claims ten of ten. A panellist who has read the case
study (or asks a follow-up) has caught the team selecting a definition after the fact.

**Answer.** "Two label definitions, and we only ever quote one. Seasonal-p90 gives eight episodes; on
that set we catch six of eight and miss the sudden-onset event — M2, a two-day spike from a clean
baseline. The tier definition we fixed as canonical — episode peak ≥35 µg/L — gives ten majors, two
medium and twelve periods covered, and it reproduces from the committed trainer. The deck should print
the definition and the miss. Missing one sudden-onset event out of twelve is a defensible result;
hiding it is not."

**Why this answer works.** It shows command of their own artifacts and converts the weakest fact into
a credibility asset. **Exposed as worded** — "Ten of ten major blooms" with no definition invites the
follow-up that sinks it.

---

### Q3. "Which plant? Name one that has given you data, or a letter of intent."

**Why it is dangerous.** It goes to whether this is a product or a project. There is no plant, no
partner, no LOI, and no intake record anywhere in the repo. Every number comes from a pier 35 km from
Carlsbad. If the panel establishes this early, slides 6, 7 and 11 all become hypothetical.

**Answer.** "None, and that is the honest state. Our record is a shore station, not an intake — the
paper says so and quantifies the penalty: zero-label transfer to a second site holds 57.8% precision
at 5.4× enrichment, and the satellite-only Gulf replication failed outright. That is why the ask is
twelve to twenty-four months of one plant's intake, dosing and cleaning log rather than money for a
bigger model. This is a method result with a named next step, not a deployment."

**Why this answer works.** Pre-empting it removes its power. The failure to have a plant is only
fatal if the panel discovers it; volunteered, it is a scoping statement. Do not say "we are in
discussions" unless there is a name behind it.

---

### Q4. "Your label is chlorophyll above a seasonal percentile. Chlorophyll cannot tell a harmful bloom from a harmless diatom bloom. Why is that the right target for a desalination operator?"

**Why it is dangerous.** It attacks the validity of the dependent variable, not the model. The paper's
own mechanism section says the damage is TEP and algal organic matter; the model card says
"species-blind". A water-engineering panellist will see the gap instantly: the thing you predict is
not the thing that costs money.

**Answer.** "It is a proxy and we treat it as one. We justify it on production grounds, not ecology:
the operator's loss is pretreatment clogging, differential pressure and CIP frequency, and all three
rise with algal load regardless of species. What chlorophyll cannot tell you is whether a bloom is
toxic — and toxicity is not the loss we are selling against. The correct fix is a plant's own
turbidity, ΔP and cleaning log, which is precisely the record we are asking for."

**Why this answer works.** It re-anchors the label to lost production, which is the deck's stated
scope, and it makes the data request sound like a scientific necessity rather than a favour. Weak
point: they have no plant-side validation that chlorophyll load predicts CIP frequency — say
"expected", not "measured".

---

### Q5. "Nine percent. Whose numbers are those?"

**Why it is dangerous.** Slide 6 says "with this plant's numbers", and there is no plant. The pair
(25k SAR false alarm, 250k+ SAR missed day) is labelled *modelled* in the source document. A panel
that catches "this plant's" will discount every other number on the deck as rhetorical.

**Answer.** "Modelled: about 25,000 SAR for a day of mild precaution against 250,000-plus for a lost
production day, which gives 9.1%. No plant has supplied its pair. The design point is not the number —
it is that the rule consumes whatever pair the plant gives and refuses to emit a threshold when it has
none; the interface shows the probability and states that no threshold is available. The 9% is the
arithmetic worked through, and the slide should say 'modelled', not 'this plant's'."

**Why this answer works.** The refusal behaviour is genuinely unusual and defensible. It also shifts
the question from "is 9% right" to "does the system know when it doesn't know", which they win.
**Exposed as worded** — one word on the slide ("modelled") fixes it.

---

### Q6. "3.13 what per year? And how can you claim zero bloom days in May–October when a third of your days are missing?"

**Why it is dangerous.** Two independent errors on the same slide. 3.13 is **events** per year, not
bloom days (`THE_CASE`, §4 and §11). Mean event length is ~2.1 days, so the bloom-day rate is ~6.6/yr
— the deck understates its own frequency by half while calling it days. And the record has 6,714 valid
days of 10,503 (63.9%), so "zero days May–Oct" is zero *detected* days in a 64%-complete series.

**Answer.** "3.13 is events per year; at a mean length of about two days that is roughly six to seven
bloom days a year, and the slide mislabels it — we will fix it. On the season: 6,714 of 10,503 days
are valid, 63.9%. So the defensible statement is that no bloom day was *detected* outside
November–April in 28 years of observation, not that none occurred. With 36% missing data we cannot
claim an absolute absence, and we should not."

**Why this answer works.** Both corrections are cheap and both make the argument stronger (six to
seven days a year is a *better* frequency story than 3.13). The concession on coverage is what a
remote-sensing examiner wants to hear.

---

### Q7. "You say 'the Gulf'. Fujairah, Ras Al Khair, or the Red Sea? Those are three different seas."

**Why it is dangerous.** The frequency figure is a Fujairah box (56.8–57.6°E, 24.8–25.6°N,
multi-sensor, 1998–2026). The satellite-only failure is a Ras Al Khair box (26.5–28.0°N, 48.5–50.5°E,
Sentinel-3A only, 2,682 valid days). The anchor case, Shuqaiq, is Red Sea. The deck compresses all
three into "Gulf water", which looks like either carelessness or a deliberate blur.

**Answer.** "Three different waters, and we should have named them. Frequency is a Fujairah box,
1998–2026, multi-sensor. The satellite-only negative is a Ras Al Khair box, Sentinel-3A only, 2,682
valid days, 40% mean coverage. Shuqaiq — our anchor case — is Red Sea. What carries across is the
failure mode and the method, not a number: each is a turbid, dust-affected coastal box where daily
ocean colour is noise-dominated, lag-1 autocorrelation 0.24 against 0.83 at a shore station."

**Why this answer works.** It demonstrates they know their own geography and turns a blur into a
transferable mechanism. Concede that the three-box structure means no single site has both a frequency
estimate and a model result.

---

### Q8. "Prove that no published system carries a calibrated cost–loss threshold. Have you read the decision-support literature?"

**Why it is dangerous.** The deck asserts a universal negative ("no published system"). That is not
provable by inspection and it is the kind of claim an examiner enjoys falsifying with one citation
from flood or avalanche warning, where cost-loss ratios are standard. If the panel produces a
counter-example, slide 4 — the gap slide, the reason the product exists — collapses.

**Answer.** "It is a literature-search claim, not a proof, and we should phrase it that way. In the
systems we reviewed — NOAA's operational advisories, the transformer horizon models, the graph and
HABNet lines — the output is a probability, a risk class or a map; none pairs it with a specific
plant's cost pair. If you know a counter-example we want it. The defensible version is: cost–loss is
textbook, and we found no application at a desalination intake."

**Why this answer works.** Reframing from "nobody has" to "we found none" is unfalsifiable in the
right direction and invites the panel to help rather than attack. Do not defend the absolute.

---

### Q9. "Every plant has a historian. What exactly can't be bought?"

**Why it is dangerous.** "Almost nobody has the record" is false as written, and the panel knows it.
Plants log dosing, cleaning and turbidity as a matter of course. The real barrier is willingness to
share, which is a relationship, not a technology — and a relationship is a weak moat to present to a
panel that has seen a hundred student startups claim data advantages.

**Answer.** "Every plant has the data. Almost none will hand it over, and fewer have paired it with a
cost pair or an audit trail. So the moat as written is wrong — it is access plus calibration, not
exclusivity. A competitor with our model and no data-sharing agreement cannot issue a calibrated
decision; but neither can we until one plant signs. The honest framing is 'the barrier is a
relationship and a two-year record', and the plan on the next slide is how we start it."

**Why this answer works.** It is the only version that survives a follow-up, and it links directly to
slide 12. **Exposed as worded** — "almost nobody has the record" must go.

---

### Q10. "How many days a year does your system cry wolf, and what does the plant do on those days?"

**Why it is dangerous.** The deck reports 73.9% precision without saying it is *day-level*, not
event-level. At the 9% point the model raises 62 alert days in 572 (10.8%), of which roughly a quarter
are wrong — about 40 alert days and **~10 unnecessary response days per year**. That is real chemical
and CIP cost, and it is the number an operations manager will actually ask about.

**Answer.** "At the 9% point we raise about 40 alert days a year, and roughly a quarter are wrong —
call it ten unnecessary response days a year, each costing a day of mild precaution. That is the price
of never missing a major, and it is why there are two tiers: a watch tier that never misses, and a
CUSUM act-now tier that is right eight times in eleven for a plant that only wants to move when the
signal is sustained. The cost pair is what chooses between them."

**Why this answer works.** Owning the false-alarm burden is far stronger than quoting precision. It
also introduces the two-tier design, which is real and underused. State the numbers as approximate
unless re-derived.

---

### Q11. "You say 'pre-register, then validate'. Was the current result pre-registered?"

**Why it is dangerous.** Slide 12 promises pre-registration as a future step, which invites the
question of what the 572-day result was. There is no dated protocol in the repo. The split is frozen
and the trainer is deterministic, but the *evaluation choices* — the 30-day lead look-back, the
≥35 µg/L tier — were settled during analysis. If the panel establishes that, "no threshold was
selected on these days" starts to sound like a claim about the model only.

**Answer.** "The split is real: cutoff 2024-08-11, 572 days, and the trainer cannot touch them. What
is not documented is a timestamped protocol fixing the *evaluation* choices before we looked — the
30-day look-back and the 35 µg/L tier were settled during analysis. Every negative was
pre-registered with a kill criterion; the metric definitions were not. We can show the commit history,
we cannot show a frozen protocol, and we should stop implying the two are the same thing."

**Why this answer works.** The distinction between a frozen *split* and a frozen *protocol* is exactly
the one a methods examiner is testing. Conceding it precisely is more credible than a vague assurance.
**Exposed** — no artifact exists; do not claim one.

---

### Q12. "You report 0.979 in one place and 0.899 in another. What leaked, and how do we know 0.899 is clean?"

**Why it is dangerous.** Slide 10 says "stacked ensemble — leakage found — no gain" and stops. A panel
will assume the leakage was in the features and that the surviving model may share it. Worse, if they
re-run the committed trainer they get **0.904 AUC and 75.8% precision**, not 0.899 and 73.9%, because
of library drift — so "reproducible" is also on the table.

**Answer.** "The 0.979 came from a stacking attempt where the folds split by row rather than by time,
so the same episode sat in train and test. We caught it, rebuilt with a temporal split, and the
ensemble gave no gain over the plain gradient-boosted model — which is why we ship the simple one.
Nothing leaked in the features. On reproduction: the trainer is deterministic, but re-running it under
a newer sklearn moves the third digit; we should quote the run we can show, with versions pinned."

**Why this answer works.** "The leak was in the validation scheme, not the features" is the correct
and reassuring distinction, and it is true here. The version-drift concession is a software-engineering
credential, not a wound — provided they quote numbers they can reproduce live.

---

### Q13. "Ten events, one site, no confidence interval. What does '10 of 10' actually establish?"

**Why it is dangerous.** A 10-event denominator cannot support a detection *rate*. The Wilson 95%
interval on 10/10 starts at 72%. Day-level precision on 78 positives has a standard error near five
points. And the site is one pier — the paper says four stations, the model card says "ONE site's proxy
label", and the honest scope is one training site plus one transfer site.

**Answer.** "Ten events is a small denominator and we should not put a point estimate on it. The
Wilson bound on ten of ten starts near 72%, and day-level precision on 78 positives carries about a
five-point standard error. What the holdout supports is the direction and the operating behaviour —
that a sustained rise precedes major episodes and that the act-now tier is right about three times in
four — not a precise detection rate. We should report intervals and stop treating ten events as a
validated rate."

**Why this answer works.** Volunteering the interval is the single cheapest way to look like a
scientist rather than a salesperson. It also pre-empts the "four stations or one?" follow-up if they
say "one training site, one transfer site" plainly.

---

### Q14. "Cost–loss is a one-event, two-action formula. Real response is graded — DAF on, coagulant dose, CIP, cut recovery. And you apply it every day. Why is that adequate?"

**Why it is dangerous.** It challenges the modelling sophistication of the contribution, which is the
one thing the paper claims as novel. The rule is textbook; if the panel decides the adaptation is
trivial, the "cost-aware decision layer" framing loses its claim to originality.

**Answer.** "It is deliberately the simplest defensible version: one action, one threshold, because
the plant's SOP decides which lever to pull, and we do not want to model a control problem we are not
allowed to actuate. It is applied per day, so a plant acting on every alert pays the response cost
repeatedly — which is what the second tier is for. What it does not model is that cost depends on how
early you act and which lever; a graded cost–loss with a lead-time term is the obvious extension."

**Why this answer works.** "We are not allowed to actuate" is a legitimate architectural reason for a
coarse rule, and it ties back to FR-DEC-02. Naming the extension shows they know the limitation
without pretending to have solved it.

---

### Q15. "Who pays, how much, and why won't SWCC or the plant's own engineering team build this in a year?"

**Why it is dangerous.** There is no price, no buyer, no unit economics, and no answer to build-vs-buy.
The deck's economic argument is a cost *stack* (CIP ~34%, production loss ~42%) that is explicitly
modelled at a hypothetical 100,000 m³/day plant. A business panellist will ask for one number and get
a share of a modelled total.

**Answer.** "No signed plant and no price — that is the honest position. The buyer is an operations or
water-quality manager already running DAF and coagulation, paying for CIP cycles and lost output; we
would price against avoided response cost, not the whole event, because severe blooms shut you down
regardless. Why not in-house: the record exists but the calibration, the audit trail and the model
discipline do not, and it is a two-year build outside their engineering scope. The regulator claim is
a design argument; no regulator has seen it."

**Why this answer works.** "Priced against the addressable half, not the whole event" is a
sophisticated answer that a business examiner will respect more than a total-market figure. **Partly
exposed** — no price and no buyer; say so rather than inventing either.

---

## (c) Slide-by-slide demolition risk

| Slide | Topic | Risk | One-line reason |
|---|---|---|---|
| 1 | Hook: 28% / weeks–months | **2** | Well sourced, but "28% of one day's output" invites "so what, one day?" — the 30% cut to Asir and Jazan is the bigger number and isn't shown |
| 2 | Frequency: 3.13/yr | **5** | Mislabelled metric (events ≠ days), an absolute "zero days" claim on 64% coverage, and a box that isn't the box used anywhere else in the deck |
| 3 | Mechanism: 90% chl / 30% TEP | **2** | Strongest sourced slide (Meng, Li); only exposure is "which pretreatment train was that 90/30 measured on?" |
| 4 | The gap: forecast ≠ decision | **4** | Rests on an unprovable universal negative and ignores that forecasts *are* advisories; the operator-rejection finding is missing |
| 5 | Skill decays | **2** | Honest and well cited; minor date inconsistency (Adil 2025/2026) and no F1 values shown for a slide that promises them |
| 6 | Cost–loss rule, p* ≈ 9% | **4** | "With this plant's numbers" when there is no plant; the formula itself is textbook and safe, the ownership of the numbers is not |
| 7 | Product: live at bloom-shield.com | **3** | The site genuinely resolves (verified, HTTP 200); but the panel shows a pier, so "one screen, one decision" invites "for whose intake?" |
| 8 | Architecture, 86 requirements | **3** | 31 + 8 + 14 does not sum to 86; "before the first model line" is unverifiable; "satellites set the stage" contradicts slide 10 |
| 9 | Proof: 0.899 / 10 of 10 / 10 d | **5** | Two event definitions, a 7-day horizon sold as a 10-day lead, and day-level precision presented without its denominator |
| 10 | Four failures on the record | **2** | Best slide in the deck; only exposure is that "leakage found" invites "so is 0.899 clean?" — pre-empt it |
| 11 | Moat: the record | **5** | "Almost nobody has the record" is false, and the moat is the thing being asked for on slide 12 — circular as worded |
| 12 | Sequenced plan | **3** | Honest and specific, but "pre-register, then validate" implies the current result was not pre-registered |
| 13 | Team and the ask | **4** | No named plant, no LOI, no price, no timeline owner — the ask is credible but unevidenced |

**Aggregate:** three 5s (slides 2, 9 and 11) and three 4s. The deck would lose most of its marks in a
five-minute window on slides 2, 9 and 11 — and all three are fixable with wording, not new experiments.

---

## (d) Three places the deck is stronger than it realises

**1. The negative ledger — slide 10 should be earlier and more explicit.**
Four documented failures, one of them a caught leakage that had produced 0.979, is rare at any level
and vanishingly rare in a student deck. The team is currently using it as a humility gesture at slide
10, after the proof. It should be doing work *before* the proof: "here are four things that failed,
here is the one event we missed, now here is what survived." That sequence makes slide 9 credible
instead of boastful. Specifically: put **M2, the missed sudden-onset event, on slide 9 or 10 by name**.
A deck that names its own miss cannot be accused of cherry-picking, and the panel's next question
becomes "what would you need to catch it?" — which the team can answer (a plant's turbidity channel).

**2. The positive control is missing, and it is the best argument in the repo.**
`THE_CASE` §2 Case 7: Kuwait's Shuwaikh SWRO **avoided** the reduced production and shutdowns that hit
neighbouring plants, by running pretreatment in bloom mode. Case 8: at Sohar and Jamnagar, the
difference between the train that survived and the train that collapsed was **0.5 mg/L Fe³⁺ applied in
time**. That is causal proof that the lever is timing, not equipment — which is the entire thesis, and
it currently appears nowhere in the 13 slides. It belongs on slide 3 or 4 as the bridge from
"pretreatment fails" to "pretreatment fails *unless it is switched on early*". It also answers the
"why not just build better pretreatment?" objection before it is asked.

**3. The engineering discipline is a credential, not a footnote.**
A frozen 572-day split, a committed deterministic trainer, a browser implementation that matches the
Python model to 3.5e-18, and a UI that **refuses to emit a threshold when no cost pair is configured**
— that last one is a genuine design decision, not a feature. It is currently one clause on slide 8.
For a software-engineering panellist this is worth more than the AUC, because it demonstrates the thing
they are actually assessing: whether the team can build a system whose outputs are auditable. Give it a
line of its own, and pair it with the audit-trail argument on slide 11 so the moat and the discipline
are the same story.

---

## (e) Deck vs paper vs repo — every mismatch a panel can spring

Severity: **H** = changes a headline number, **M** = visible inconsistency, **L** = cosmetic.

| # | Claim | Where it says X | Where it says Y | Sev | The trap |
|---|---|---|---|---|---|
| 1 | Bloom frequency | Deck S2: "**3.13 /yr bloom days per year**" | `THE_CASE` §4/§11: "**events per year** ≈3.13"; 2.84% of days | **H** | "So how many bloom days a year?" True answer ≈6.6. The slide halves its own frequency while mislabelling the unit |
| 2 | Lead time | Deck S9 / paper Table II: **10 d**, range 2–30 | `CASE_STUDY_CALIFORNIA` §4 table: **median 12 d**; §6: "~7–12"; `POC_REPORT` v2.5: 4–21 d; re-run: **9 d** | **H** | Four values in one repo, and the metric is a 30-day look-back. Ask for the artifact |
| 3 | Major-event count | Deck S9: **10 of 10** | `CASE_STUDY_CALIFORNIA` §4: **8 p90 events, M2 missed, 6 of 8 with a lead**; `PRESENTATION_TALK_TRACK`: "one sudden-onset event in eight was missed" | **H** | The talk track and the case study both admit a miss; the deck and paper claim none |
| 4 | Number of sites | Paper §V-A: "**four stations** on the California coast" | `MODEL_CARD`: "trained on **ONE site's** proxy label"; trainer loads four, trains on Newport | **H** | "Is this n=1 or n=4?" Both statements are in the submitted set |
| 5 | Record length | Paper §V-A: "**thirteen years** (2013–2026)" | `THE_CASE` §8: "**14 years** of public California pier data" | **M** | Small, but it is the first fact on the data slide |
| 6 | Episode count | Paper §V-A: "**68 bloom episodes, 51 of them major**" | Holdout: 12 periods, 10 majors; model card: 8 p90 events | **M** | 51 majors in 13 years = 3.9/yr, but 10 majors in 19 months = 6.4/yr. The rates don't reconcile |
| 7 | "Onset rate 13.6%" | Paper Table II: "holdout **onset rate** 13.6%" | Defence script: "**78 positive days**" | **M** | 78 positives are *label* positives of the 7-day-ahead task, not 78 onset days. There were 12 periods |
| 8 | Satellite's role | Paper §V-C: "satellite and SST enter as **contextual and lead-time features**" | Same section, Table V: "satellite merged **0.899 → 0.880**, dead"; deck S10 | **H** | Direct contradiction inside one section: satellites are features, and adding them hurt |
| 9 | Satellites in the product | Deck S8: "the satellites **just set the stage**" | Deck S10: satellite merge dead; satellite-only "no skill" | **M** | "Then why is there a satellite layer?" Answer honestly: display and lead time, not model input |
| 10 | Requirements arithmetic | Deck S8: "**86** requirements — 31 functional, 14 use cases, 8 external interfaces" | Paper Table I accounts for **31** only | **M** | 31 + 8 ≠ 86. A listener adds it up during the sentence. Know the other 47 (non-functional/quality) or drop the total |
| 11 | Requirements timing | Deck S8: "specified **before the first model line**" | No dated SRS artifact; model predates SRS in the repo history as far as can be checked | **M** | "Show the date." If the SRS postdates the first model, this sentence is a fabrication risk — cut it |
| 12 | The leakage figure | Deck S10: "stacked ensemble — leakage found — **no gain**" | `CASE_STUDY_CALIFORNIA` §6: "AUC **0.979** → leakage caught" | **M** | The deck hides the number that makes the negative interesting, and invites "is 0.899 clean?" |
| 13 | Reproducibility | Deck S9: **0.899 / 73.9 / 61.5** | Re-run of `train_champion.py` (sklearn 1.9.1): **0.9039 / 75.81 / 60.26** | **M** | "Run it now." Pin versions or quote what the run produces |
| 14 | Shuqaiq scope | Deck S1: "28% of **one day's** output" | `THE_CASE` Case 4: "28% of **total daily production** lost; pumping cut **30%**" | **L** | "One day" understates a suspension with knock-on cuts; the 30% is the more alarming number and it's absent |
| 15 | Citation year | Deck S5: "Adil **2026**" | Paper bib key `adil2025`, text says 2026, doi 2026 | **L** | A citation pedant will ask which year the paper actually appeared |
| 16 | Requirement count, spoken | Deck/paper: **86** | Defence script header: "**ninety** requirements" | **L** | Only bites if the script is read alongside the deck |

**The pattern.** The high-severity mismatches are all the same failure: the deck quotes the most
favourable of several in-repo numbers, and the paper quotes a different one. There is no case where the
deck invents a number — every figure exists somewhere in the repo. That is good news: the fix is
discipline (one number, one definition, one artifact), not new experiments.

---

## The single highest-value change

**Replace the lead-time claim with the sustained-warning number, and put the miss beside it.**

Slide 9 currently says "10 d median warning", which cannot be true of a seven-day model, and which the
committed trainer produces only by taking the earliest alert in a 30-day look-back. Recomputed as an
unbroken alert run into onset, the same ten majors give **a median of 3 days (range 1–8)** — a weaker
number that is internally consistent, defensible under cross-examination, and still operationally
useful (it is the difference between preparing pretreatment on Monday and reacting on Thursday). Pair
it with the one missed event by name and the slide becomes: *10 of 10 majors caught, median 3 days of
sustained warning, one sudden-onset event missed, act-now tier 2–6 days at 73% precision.*

That single edit removes the deck's most attackable claim, converts its weakest fact into a
credibility asset, and makes slide 5 ("we don't sell a far look") consistent with slide 9 instead of
contradicted by it.
