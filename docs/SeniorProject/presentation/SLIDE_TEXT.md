# BloomShield deck — slide text for review


## SLIDE 1

- 00
- BloomShield
- Effat University · 2026
- A bloom doesn't break the plant.
- It takes it
- offline
- .
- 28%
- of one day's output
- Shuqaiq RO · Aug 2021
- Weeks–months
- of shutdown
- Arabian Gulf · 2008–09

## SLIDE 2

- 01
- It's not a tail risk
- Gulf record · 1998–2026
- 3.13
- /yr
- bloom days per year in the Gulf record. Not one catastrophic year — a recurring season.
- Every bloom day falls in this window
- Nov — Apr  ·  zero days May — Oct

## SLIDE 3

- 02
- Why it costs uptime
- Meng 2020 · Li 2016
- Pretreatment removes the algae. It doesn't remove what the algae leaves behind.
- 01
- Cells arrive
- A bloom pushes algal biomass into the intake. Conventional pretreatment catches about 90% of the chlorophyll.
- 02
- TEP passes
- Transparent exopolymer particles slip through the same train — roughly 30% removal where chlorophyll removal is 90%.
- 03
- Output falls
- Membranes foul, cleaning frequency rises, units come off line. The loss is production, not equipment.
- Oxidant dosing makes it worse: lysing cells releases more algal organic matter than the intact cells carried.

## SLIDE 4

- 03
- The gap
- Forecast ≠ decision
- The forecast exists. The decision doesn't.
- Forecast
- PROBABILITY · MAP · RISK CLASS
- Nobody answers
- WHAT IT COSTS · ACT OR WAIT
- Operator decides
- PRETREATMENT · INTAKE · STORAGE
- National services issue an advisory once or twice a week. No published system carries a calibrated cost–loss threshold for a specific intake.

## SLIDE 5

- 04
- The uncomfortable part
- Adil 2026 · Zahir 2024
- Every forecast decays with horizon.
- F1 at 1, 2, 3 and 14 days on Lake Champlain. Regression studies show the same slope: R² 0.93 → 0.63.
- So we don't sell a far look. We sell the decision at the horizon where the signal still holds.
- Adil et al., IEEE JSTARS 2026 · Zahir et al., Aquaculture 2024

## SLIDE 6

- 05
- The idea
- One rule, calibrated per plant
- The threshold belongs to the plant, not the model.
- Two numbers a plant already knows: what an unnecessary response costs, and what a missed bloom costs. Their ratio is the point where acting becomes cheaper than waiting.
- No cost pair configured? The system shows the probability and says no threshold is available. It does not invent one.
- p
- *
- =
- C
- alarm
- C
- miss
- + C
- alarm
- WITH THIS PLANT'S NUMBERS → p* ≈ 9%
- Act above nine percent. Wait below it.

## SLIDE 7

- 06
- The product
- Live at bloom-shield.com
- One screen. One decision.
- [screenshot]
- Operational panel — probability, predicted peak, latest reading, action statistic, threshold beside the probability.
- [screenshot]
- Arabic RTL — the layout mirrors; identifiers and numerals keep their orientation.

## SLIDE 8

- 07
- How it works
- Advisory only · FR-DEC-02
- Your intake record does the work. The satellites just set the stage.
- [SVG diagram]
- 86 requirements specified before the first model line — 31 functional, 14 use cases, 8 external interfaces. The recommendation is auditable; the operator stays accountable.

## SLIDE 9

- 08
- Proof
- 572 days never used
- Ten of ten major blooms, flagged before onset.
- 0.899
- AUC on a strict temporal holdout
- 10 d
- median warning before a major episode
- 73.9%
- precision at 61.5% recall
- 10/10
- major episodes caught
- No threshold or feature was selected on these days.

## SLIDE 10

- 09
- What didn't work
- On the record
- Four things we tried that failed. We're showing them.
- Attempt
- Result
- Verdict
- Four extra sensors (salinity, pH, O₂, pressure)
- AUC +0.009
- dead
- Stacked ensemble
- leakage found
- no gain
- Satellite ocean colour merged into the model
- 0.899 → 0.880
- dead
- Satellite-only model on Gulf water
- 0.545 vs 0.614
- no skill
- That last row is the important one: on Gulf water our model lost to “tomorrow equals today”. The cause is data, not geography — lag-1 autocorrelation 0.24 from orbit against 0.83 at a shore station.

## SLIDE 11

- 10
- Why this holds
- Not a model moat
- Anyone can train the model. Almost nobody has the record.
- 01
- The record
- Twelve to twenty-four months of intake, dosing and cleaning history. It can't be scraped, bought or synthesised.
- 02
- The calibration
- The cost pair is plant-specific. A competitor with a better model and no cost pair still can't issue a decision.
- 03
- The audit trail
- Every recommendation, every override, every reason. That's what makes a regulator accept it — and what a dashboard can't retrofit.

## SLIDE 12

- 11
- What unlocks next
- Sequenced by dependency
- Each step is gated by the one before it.
- NOW → 3 MONTHS
- Get one plant's record
- Intake chlorophyll, dosing, cleaning events, turbidity. Replaces the pier proxy.
- 3 → 6 MONTHS
- Calibrate the cost pair
- Turn C
- alarm
- and C
- miss
- into real numbers with the operations team.
- 6 → 12 MONTHS
- Pre-register, then validate
- Protocol written and frozen before the data is seen. Then one honest holdout.
- We are not asking for a bigger model. The binding constraint is record length — that is the whole ask.

## SLIDE 13

- Team
- Effat University · Jeddah
- Three people, one decision layer.
- Ahmad Balubaid
- Model & system analysis
- Mohammed Fouad
- Hardware & data
- Faisal Alkhalili
- Dashboard & business case
- Twelve to twenty-four months of intake, dosing, cleaning and turbidity records from one plant — enough to replace the pier proxy and calibrate the cost pair.
- bloom-shield.com/presentation
- ahmad@effat.edu.sa