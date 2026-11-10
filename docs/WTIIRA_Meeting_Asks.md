# WTIIRA meeting — what to ask for

**Project:** BloomShield — harmful-algal-bloom (HAB) onset forecast for SWRO seawater intakes
**Meeting purpose:** secure the inputs the prototype cannot be built without
**Prepared:** 30 October 2026

---

## 0. The two-minute opener (say this first)

> BloomShield forecasts whether a harmful algal bloom will reach a desalination intake in the next
> few days, and tells the operator whether to act or wait. The method is already measured: **AUC 0.899**
> on 14 years of publicly available California pier data, with a calibrated cost-loss threshold.
>
> We are **not** asking for equipment and we are **not** asking you to believe a Saudi number yet.
> We are asking for the **inputs** that make a Saudi number measurable — above all a continuous
> chlorophyll record at an intake, and the plant's own operating records. Everything else we can
> source free from Copernicus and NCM.
>
> If we get the record, the pilot is a data exercise, not a construction project.

**Then hand over this list and ask them to mark what is possible.**

---

## 1. TIER 1 — the label (none of the rest matters without this)

The model learns from a **continuous, in-situ chlorophyll-a series at an intake**. Without it there
is no ground truth and no Saudi result. This is the single ask.

| # | Ask | Specification | Why it is the priority |
|---|---|---|---|
| 1.1 | **Intake chlorophyll-a, in situ** | Hourly or daily; ≥ 24 months; raw values, **no gap-filling applied before delivery** | This IS the label. Public satellite chlorophyll is cloud-gapped and noisy — our own test scored **0.545 vs a 0.614 persistence baseline**, i.e. no skill |
| 1.2 | Fluorometer metadata | Instrument make/model, calibration dates, cleaning schedule, units (µg/L vs RFU), any correction applied | A chlorophyll number without units and calibration is not usable |
| 1.3 | Turbidity + SDI at intake | Same period, same frequency | Turbidity is the pretreatment load proxy; the plant already trusts SDI |
| 1.4 | Temperature at intake | Same period | The strongest single physical covariate |
| 1.5 | **Which plant, and who owns the record** | Named site, data owner, whether WTIIRA can broker access | Determines whether we need an NDA with a plant or with WTIIRA |

> If the plant has **no** chlorophyll sensor, say so immediately — that changes the plan to
> "deploy a sensor and start the record", and we would then ask for a site instead (§5).

---

## 2. TIER 2 — plant operations and cost (this is what makes it a *decision* layer)

The forecast alone is a weather report. The product is the act/wait call, and that needs the plant's
own numbers.

| # | Ask | Specification | Why |
|---|---|---|---|
| 2.1 | **CIP (clean-in-place) records** | Date, duration, chemicals used, quantity, reason | Reconstructs what the plant did and when — the counterfactual |
| 2.2 | Pretreatment dosing logs | Coagulant/polymer type, dose rate (mg/L), daily | Shows whether they pre-emptively over-dose during bloom risk |
| 2.3 | **Downtime / reduced-output records** | Date, hours offline, % capacity lost, stated cause | Turns "blooms cost money" into a measured number |
| 2.4 | **Cost inputs** | Water tariff (SAR/m³), chemical spend, membrane set replacement cost, energy cost | The cost-loss threshold is **p\* ≈ 9%** in our current model; it is fiction until these are their numbers |
| 2.5 | Membrane autopsy / fouling reports | Any, with dates | Confirms whether the failure mode is pretreatment clogging or membrane damage |
| 2.6 | Historic bloom events | Dates, impact, what they did, what they wished they had known | These become validation events |

> Commercial sensitivity is expected. Propose: **aggregated or indexed values** if absolute
> figures are refused, and an NDA scoped to research use.

---

## 3. TIER 3 — forcing data (mostly already free; ask only to fill gaps)

We can source most of this ourselves. Ask only where WTIIRA has better access.

| # | Ask | Status / note |
|---|---|---|
| 3.1 | **NCM marine + atmosphere** — SST, salinity, currents, significant wave height, wave period, tidal amplitude, wind 10 m, global radiation, **dust and AOD** | We have applied for a free NCM API test account. Ask WTIIRA to **expedite or endorse** the application |
| 3.2 | **NCEC coastal buoy records** — especially whether any buoy carries **chlorophyll or turbidity** | This is the highest-value unknown. If a NCEC buoy measures chlorophyll, it may substitute for §1 |
| 3.3 | HF-radar surface currents (SAKMEO / KAUST Thuwal) | Hardware already exists at Rabigh and Thuwal; ask for a data agreement, not hardware |
| 3.4 | Bathymetry at the intake | Public but coarse; ask if the plant surveyed it |

---

## 4. TIER 4 — validation and pilot

| # | Ask | Why |
|---|---|---|
| 4.1 | **A named pilot plant** willing to share retrospectively under NDA | Without a site there is no pilot |
| 4.2 | Permission for a **retrospective audit** — 12–24 months of records, no live integration, no write access | The lowest-risk form of participation; no operational change required |
| 4.3 | Introduction to the **operations engineer** who runs pretreatment | One hour of their time validates the whole decision taxonomy |
| 4.4 | A **blind validation period** — we forecast, they record what happened | The only honest test of skill |

---

## 5. TIER 5 — facilities, people, procurement

| # | Ask | Note |
|---|---|---|
| 5.1 | **Lab access** for confirmation sampling — nutrients (nitrate, phosphate, silicate), TEP/biopolymers, microscopy for species ID | SWCC or KAUST labs; we need a route, not equipment |
| 5.2 | **Species identification** service or reference dataset | Determines *which* response is right; our forecast does not cover species |
| 5.3 | **Chlorophyll sensor procurement path** — vendor pricing, any subsidy, or a loan unit | Street price **USD 3,000–8,000** (a listed online chlorophyll analyser is USD 3,946; an In-Situ Aqua TROLL 600 is USD 4,695). Note: **the Turner Cyclops line was discontinued in April 2025** — do not specify it |
| 5.4 | Compute / cloud credits | Modest: our current model and dashboard run on an 8 GB VPS |
| 5.5 | **Regulatory context** — does SWA (formerly SWCC) intend an intake-monitoring requirement? | Our docs state no HAB-specific intake mandate exists today; if one is coming, it changes the pitch |

---

## 6. Questions to ask them (information, not data)

1. Which desalination plants does WTIIRA have a **data-sharing relationship** with today?
2. Is there an **existing NDA or research agreement template** we can use, rather than negotiating one?
3. Has any Saudi plant **already logged a bloom event** with dates and impact? Who holds that record?
4. Does any **NCEC or SWA buoy** on the Red Sea or Gulf coast measure chlorophyll, turbidity, or dissolved oxygen?
5. Who in the Kingdom is **currently doing HAB work** — KAUST, SWCC R&D, universities? Are we duplicating anyone?
6. Is there a **preferred pilot plant** for innovation projects — Rabigh, Shuqaiq, Shoaiba?
7. What would WTIIRA need **from us** to justify the introduction — a one-pager, a demo, a supervisor letter?

---

## 7. What to offer in return (say this, it unlocks the data)

- **NDA scoped to research use**, with plant identity anonymised in any publication if required
- **No write access to plant control, ever** — the system is advisory; the plant SOP governs
- **A free retrospective audit**: we reconstruct their last bloom seasons from their own records and
  hand them their real cost-per-event, whether or not they continue with us
- **Acknowledgment** of WTIIRA and the plant in the report and in the MiyahThon submission
- **The dataset we build stays theirs**

---

## 8. Red lines — what not to say

- ❌ Do not claim **"already in the plant"** — we have not verified any plant's instrumentation
- ❌ Do not promise a **Saudi accuracy number** — we have not measured one; the only honest line is
  "we will report whatever it is, against a persistence baseline"
- ❌ Do not present the forecast as **automatic control** — a human operator always decides
- ❌ Do not name a **discontinued sensor** (Turner Cyclops, retired April 2025)
- ❌ Do not claim a **regulatory requirement** exists — none does today

---

## 9. One-page ask (if they want it short)

> **We need one thing: a continuous in-situ chlorophyll record at a desalination intake, 24 months or
> more.**
> Everything else we can source free. With that record plus the plant's CIP and dosing logs, we can
> produce a measured Saudi forecast and its cost-per-avoided-event. Without it, we can only show a
> method validated in California.
>
> Secondary asks: NCEC buoy records (does any measure chlorophyll?), NCM API endorsement, a pilot site
> under NDA, and lab access for species confirmation.

---

## 10. Follow-up: what to send them within 24 hours

1. This list, marked with what they agreed to
2. A one-page project summary with the measured California numbers
3. The proposed NDA scope in plain language
4. A named contact and a single clear next step with a date
