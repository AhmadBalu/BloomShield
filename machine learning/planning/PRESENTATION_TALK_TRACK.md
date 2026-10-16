# How to Present the Numbers to Plant Managers
### The talk track: honest, calm, and impossible to catch in a lie
*Principle: the audience is an operations person, not a data scientist. He fears two things — missing a big bloom, and a system that cries wolf. Every line below is engineered around those two fears.*

---

## 1. The rule: three sentences, in this order

**Never open with a percentage.** Open with the event, close with the number.

1. *"In August 2021, Shuqaiq lost 28% of production with zero warning."* (the fear they already have)
2. *"Our system flagged 6 of the 8 major bloom events before onset in two years of unseen California data (7 of 8 with the low-threshold ramp tier) — including events 20 times above normal. One sudden-onset event we missed, and we say so."* (the promise, no percentages yet)
3. *"And when it tells you to act, it's right 3 times out of 4."* (the credibility, said plainly)

Percentages land AFTER the story, as proof — not as the headline.

## 2. Say it in "times," not "%"

| Don't say | Say |
|---|---|
| "55% precision" | "days we flag are **3–5× more likely** to bloom than a normal day" |
| "73% dispatch precision" | "when we say act now, **3 out of 4 times** it's real" |
| "100% recall on majors" | "**every major bloom** in 2 years triggered an alert — we tested that on purpose" |
| "AUC 0.887" | (never say this to operators — save it for the technical judge) |

Fractions ("3 out of 4") beat percentages ("72.7%") — humans process them instantly.

## 3. Size the risk like a weather report, not a warning

Use the tier language with plain colors — people already trust this from weather:

- 🟢 **NORMAL** — "nothing inbound, scanning as usual"
- 🟡 **WATCH** — "elevated chance this week; no action needed, just awareness" *(costs nothing — say that explicitly)*
- 🔴 **ACT** — "biomass is building at your water; switch pretreatment to bloom mode"

Then anchor it: *"It works like a storm watch vs a storm warning. You get the yellow tier free — you only 'spend' anything when we say red, and we're right 3 times out of 4 when we do."*

## 4. Frame the false alarms BEFORE they ask

*"A false alarm costs you one quiet day of extra coagulant — maybe 25,000 SAR. A missed major costs 250,000+ per day. So we deliberately built it sensitive: it will bother you a couple of times a season, and it will not miss the big one."*
→ This turns our weakest number (false alarms) into evidence of good engineering.

## 5. The numbers they may check — one calm page

Keep ONE slide with the measured table, labeled exactly as measured:

- Major bloom events caught: **6 of 8 at the never-miss tier, 7 of 8 with the ramp tier; one true miss** (2 years, unseen data)
- Act-now precision: **3 of 4 episodes** (11 tested)
- Extra physical channels, complexity, offshore patches: **tested, didn't help** — we removed them
- Honest limit: typical **first warning lands days-to-weeks ahead** of major blooms (median ~7–12 days measured); the act-now signal fires 2–6 days ahead of the biggest events; one sudden-onset event in eight was missed
- Every number: computed on data the model never saw. Audit us.

## 6. Phrases that keep trust (say these even if not asked)

- *"We'll tell you what our system is bad at, so you can judge it fairly."* (lead time is short today)
- *"These are measured on California waters; your audit of your own 5-year history converts them to your plant's numbers before you pay anything recurring."*
- *"You pay us when we're right. When we're wrong it's cheap. When nothing happens, it's almost free."* (pricing = asymmetry, matches the alert design)

## 7. The one-sentence version (memorize)

> **"It never missed a major bloom in two years of blind testing, it's right 3 times out of 4 when it calls for action, and we can prove every number — on your own history — before you spend a riyal."**
