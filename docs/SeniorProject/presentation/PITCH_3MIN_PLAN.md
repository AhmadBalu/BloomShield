# BloomShield — 3-Minute Pitch Plan
**Goal:** in three minutes, make the room feel a Shuqaiq-scale loss, believe the model, and see the subscription as trivial next to one avoided day.
**One line they must remember:** *One avoided bad day pays for twenty months of us.*

---

## 1. The arc (and why it's in this order)

| Time | Beat | What the audience feels |
|---|---|---|
| 0:00–0:35 | **The loss** — Shuqaiq, Aug 2021, told as a scene | "That could be our plant." |
| 0:35–1:00 | **The gap** — forecasts exist; the 6 a.m. decision doesn't | "We make that call on instinct too." |
| 1:00–1:35 | **The product** — probability → money → act/wait | "That's simple enough to trust." |
| 1:35–2:05 | **The proof** — one holdout, three numbers, one caveat | "They measured it, and they're not overselling." |
| 2:05–2:45 | **The money** — $10k/month vs one day of water | "That's absurdly cheap." |
| 2:45–3:00 | **The ask** — free retrospective on their records | "Low risk to say yes." |

---

## 2. Slide map (4 slides, no more)

**Slide 1 — the scene.**
Visual: intake water photo (reddish-brown) + three numbers stacked: *RO production suspended · 28% of daily production lost · 30% cut to Asir & Jazan.*
Title: **August 2021. Shuqaiq.**

**Slide 2 — the gap.**
Left: a forecast map with "risk: high". Right: an operator at 06:00 with two buttons — **DOSE NOW (SAR 25k)** / **WAIT (risk: one day of production)**.
Title: **The forecast says "bloom". It doesn't say "act".**

**Slide 3 — the product + proof.**
One pipeline line: *intake record + free ocean data → 7-day onset probability → cost rule → act / wait with a number.*
Under it, three numbers only: **AUC 0.917 · 11/11 episodes flagged · median 5 days early.**
Title: **BloomShield: the decision layer.**

**Slide 4 — the money.**
Big: **$10,000/month = SAR 450,000/year.**
Then the equation: **1 avoided day at a Shuqaiq-scale plant = SAR 765,000 = 20 months of subscription.**
Footer, small: *measured on a California shore station; Saudi calibration comes from the free retrospective.*

---

## 3. The script (word-for-word, ~410 words ≈ 2:55 at a calm pace)

**[0:00 — Slide 1. Slow. Don't smile yet.]**
"August 2021. Shuqaiq, on the Red Sea coast.
The water at the intake turned reddish-brown. Fish were washing up on the beach.
By the end of the day, the entire reverse-osmosis production line was suspended —
not because a membrane failed. Because the pretreatment clogged.
The plant lost 28% of its daily production, and pumping to Asir and Jazan was cut by 30%.
Two regions. Thirty percent less water."

**[0:35 — pause, then Slide 2.]**
"And here is the frustrating part. The forecast existed. Somebody knew a bloom was coming.
What nobody had was the decision: at six in the morning, do we dose now and spend the chemicals — or wait and risk the line?
That decision was made on instinct. It has a price tag, and nobody computes it."

**[1:00 — Slide 3.]**
"That is what we built. BloomShield reads the plant's own intake record and free ocean data, estimates the probability of a bloom onset in the next seven days, and converts that probability into money — the cost of a false alarm against the cost of a missed event.
Then it answers one question: act now, or wait.
It never touches plant control. It is advice with a number attached."

**[1:35 — still Slide 3.]**
"Does it work? On 572 days the model never saw, it scored AUC 0.917, and it flagged all eleven bloom episodes before they began — median five days early. Refit year by year, it beats never-acting in all five folds.
One honest caveat: that is a California shore station, not Saudi water. That is exactly what the free retrospective fixes."

**[2:05 — Slide 4. Slow down on the arithmetic.]**
"Now the money. We charge ten thousand dollars a month — about 450,000 riyals a year.
Take a plant at Shuqaiq's scale: 450,000 cubic metres a day. At the Water Authority's own production cost — 1.7 riyals per cubic metre — that plant makes 765,000 riyals of water every single day.
One avoided bad day pays our subscription for twenty months.
Shuqaiq's actual 28% day? 214,000 riyals — six months of us.
And if we are wrong — if we tell you to dose and nothing comes — you have spent about 25,000 riyals on coagulant you would have bought anyway.
Being wrong costs 25,000. Being late costs a day."

**[2:45 — no slide change. Look at the judges.]**
"One correct decision a season pays for the year.
So we are not asking you to believe our model. We are asking for twelve months of your records.
Our free retrospective prices your own blooms — and if the number is not there, you owe us nothing."

---

## 4. The economics brief (the numbers behind the pitch)

### 4.1 The loss, verified
- **Shuqaiq, Red Sea, August 2021:** entire RO production system suspended; **~28% of total daily production** lost; **30% reduction** in water pumping to Asir and Jazan. Cause: pretreatment clogging / unacceptable RO feedwater (high SDI), not membrane failure. — Alotaibi et al., *Desal. Water Treat.* 252 (2022) 1–17, doi:10.5004/dwt.2022.28280.
- **2008–2009 Arabian Gulf red tide:** plants across the region forced offline, Fujairah among them — the reason this is a season, not a tail event (Richlen et al., *Harmful Algae* 2010).

### 4.2 The unit economics at $10k/month
$10k/month = SAR 37,500/month = **SAR 450,000/year**. At SWA's stated production cost of **SAR 1.7/m³**:

| Plant size | One full production day | Days of water = one year of subscription | 28% day (Shuqaiq-like) |
|---|---|---|---|
| 100,000 m³/d | SAR 170,000 | 2.6 days | SAR 47,600 |
| 250,000 m³/d | SAR 425,000 | 1.06 days | SAR 119,000 |
| **450,000 m³/d (Shuqaiq scale)** | **SAR 765,000** | **0.59 days** | **SAR 214,200** |

Read the last row the way the pitch does: **one avoided full day = 20 months of subscription; one 28% day = 6 months.**
At the mid-size plant, one avoided day still covers 4.5 months.

### 4.3 The asymmetry (why the rule acts at 9%)
- False alarm (wasted coagulant top-up): **≈ SAR 25,000** — modelled default.
- Missed event: one production day, **SAR 170k–765k** depending on plant size — before chemicals, CIPs, and membrane risk.
- Ratio R ≈ 10 → act when p ≥ ~9%. **The cheap action is justified by a probability that would be reckless for an expensive one.**

### 4.4 What is measured vs modelled — say this if asked
- **Measured:** the onset model — 572-day unseen holdout, AUC 0.917, 77.0% precision at 61.0% recall, 11/11 episodes flagged, median lead 5 days; nested refits 0.813 (0.749–0.887), beating never-acting in all five folds. Baselines at the same alert rate: logistic 0.805 AUC / 0.310 PR-AUC; trend 0.786 / 0.295.
- **Modelled:** the cost pair (SAR 25k false alarm; one production day as the hit), the SAR 1.7/m³ applied to a specific plant, and every SAR saving figure. The free retrospective replaces these with the plant's own numbers.
- **Not claimed:** Saudi accuracy. The satellite-only Gulf replication was no-skill (AUC 0.545 vs 0.614 persistence). Say it before a judge does.

---

## 5. Delivery notes (the difference between a pitch and a reading)

1. **Open in the scene, not the product.** No "hello, we are BloomShield". First sentence is "August 2021."
2. **Pause after "Thirty percent less water."** Let it land. Count one, then move.
3. **One number per slide.** If a slide has three numbers, they are the three you say out loud.
4. **Slow down for arithmetic.** The 765,000 → 20 months line is the whole pitch; say it like a fact, not a sales line.
5. **The caveat buys credibility.** Saying "California, not Saudi" before the judges find it is worth more than any accuracy claim.
6. **End on the ask, not on thanks.** "If the number is not there, you owe us nothing" is the last sentence.
7. **Hands:** no clicking during the money beat — stand still, talk to the room.

---

## 6. Q&A ammo (one line each)

- **"Validated on Saudi water?"** — Not yet. That is what the free retrospective is for: 12–24 months of your records, under NDA, before you pay anything.
- **"What if the bloom doesn't arrive after you say act?"** — You spend about SAR 25k on coagulant you would have bought anyway. That asymmetry is why the threshold is low.
- **"The forecast is already free — why pay?"** — The forecast gives a colour. We give the number to threshold against your costs, and the audit trail for why you acted.
- **"Why $10k a month?"** — One avoided day at Shuqaiq scale is SAR 765k. The subscription is 450k a year. The first correct decision pays for it.
- **"What do you need today?"** — An introduction and twelve months of records. Not a purchase.

---

## 7. Timing discipline

- **Running long?** Cut the nested-fold numbers in the proof beat; keep AUC 0.917 and 11/11.
- **Running short?** Add: "The 2008–09 Gulf red tide kept plants offline for weeks — this is a season, not a tail risk." Or the human scale: **450,000 m³/day is the daily water of about 1.8 million people; Shuqaiq's 28% day is half a million people's water.**
- **Hard rule:** the money beat is never cut. If you are at 2:20 and haven't started it, drop the caveat sentence and go.

---

## 8. Sources
1. G. F. Alotaibi, R. S. Alasmari, A. N. Alzowaid, "A review of harmful algal blooms (HABs) and their potential impacts on desalination facilities," *Desal. Water Treat.* 252 (2022) 1–17. doi:10.5004/dwt.2022.28280 — Shuqaiq 2021 facts, 28%/30%.
2. M. L. Richlen et al., "The catastrophic 2008–2009 red tide in the Arabian Gulf region," *Harmful Algae* 9 (2010) 163–172. doi:10.1016/j.hal.2009.08.013.
3. Argaam, "SWA President: Desalinating one cubic meter costs SAR 1.7," argaam.com/en/article/articledetail/id/1865001 — production cost anchor.
4. Shuqaiq 3 IWP — 450,000 m³/day SWRO, Asir & Jazan service: shuqaiq3.com / Acciona project page.
5. A. H. Murphy, "The value of climatological, categorical and probabilistic forecasts in the cost–loss ratio situation," *Mon. Wea. Rev.* 105 (1977) 803–816 — the decision rule.
6. Internal: `docs/business/bloomshield_pricing_savings.md` (SAR 25k false alarm, SAR 250k bad day), paper §V (holdout metrics).
