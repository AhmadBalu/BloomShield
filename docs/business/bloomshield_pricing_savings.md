# BloomShield — ماذا ستدفع المحطة وماذا ستوفر؟
**What the plant pays vs what it saves — mid-capacity SWRO plant (100,000 m³/day example)**
All prices **ESTIMATED** · all savings **MODELLED** until one plant's own records calibrate them (that is what the free retrospective P0 does).

---

## 1) What they pay — كم ستدفع

### First time (one-off)
| Item | SAR | Note |
|---|---|---|
| P0 — Bloom-Cost Retrospective (audit of their past bloom losses) | **FREE first plant** (then 60–120k) | the wedge — measures THEIR real C_hit and C_fa |
| P2 — Response Control integration (optional) | 250,000 – 600,000 | connects the decision layer to their SCADA; optional, later |
| P3 — sensors package for their existing buoy (optional, no-coverage markets only) | ~40,000 – 120,000 | COTS sensors; Saudi excluded — NCEC network exists |
| P3 — complete monitored buoy (optional) | ~100,000 – 300,000 | hardware only, thin margin, service contract separate |

### Monthly (recurring)
| Item | SAR / month | Note |
|---|---|---|
| P1 — Decision layer (the engine) | **15,000 – 35,000** | mid-capacity plant ≈ 25,000/month → **ACV ≈ SAR 300k/yr (~$80k)** |
| P2 — Response Control licence (optional) | 15,000 | only if they bought the integration |
| P5 — Fisher photo reporting | 2,000 – 5,000 (or bundled free with P1) | it is our data-collection machine, not a paywall |
| P3 service contract (if buoy sold) | ~2,000 – 5,000 | sensor cleaning 2–4×/season + calibration |

**Typical all-in year 1 (no hardware):**
P0 free + P1 at 25k/month = **SAR 300,000/year** (~$80k) — nothing added to the treatment path.

---

## 2) What they lose today — كم يخسرون الآن (per 10-day bloom event, modelled example)
Plant: 100,000 m³/d, tariff 2.5 SAR/m³, baseline (unprepared) response:

| Term | SAR | Share |
|---|---|---|
| Production loss (6 days at 25% capacity) | 375,000 | 42% |
| Extra CIP (3 events × 40k + 6 h offline each) | 307,500 | 34% |
| Membrane life lost (3 extra CIPs) | 175,781 | 20% |
| Energy penalty (+3%) | 18,900 | 2% |
| Extra coagulant + oxidant | 20,000 | 2% |
| **Total per unprepared event** | **≈ 897,000 (≈ $239k)** | |

Real-world anchor (grade A): Shuqaiq, Red Sea, Aug 2021 — RO suspended, **~28% of daily production lost**, 30% cut to Asir/Jazan. Cause: pretreatment clogging — not the membranes.

---

## 3) What they save — كم ستوفر (the honest math)

**Conservative claim (the one we stand behind):**
- One full production day lost to a badly-timed decision = **SAR 250,000**
- The decision layer prices every act/wait choice; the modelled avoidable gap between an unprepared event (897k) and a prepared one (282k) is **≈ 615k/event — we do NOT pitch the 69%**; we pitch the conservative delta:

**Conservative modelled saving: ≈ SAR 250,000 – 400,000 per season**
(one badly-timed day avoided + 1–2 unnecessary CIPs avoided, vs a baseline season)

### The payback line (memorise this)
> Subscription = SAR 300k/year.
> Avoiding **one** bad production day (250k) + two unnecessary CIPs (80k) = **330k saved in one season**.
> **One correct decision per year pays for the product.** Every event after that is upside.

| Scenario (2–3 events/season, conservative) | SAR/yr saved | SAR/yr cost (P1 mid) | Net |
|---|---|---|---|
| 1 bad day avoided only | 250,000 | 300,000 | −50k (break-even zone) |
| 1 bad day + 2 CIPs avoided | 330,000 | 300,000 | **+30k** |
| 2 bad days + 2 CIPs | 580,000 | 300,000 | **+280k** |
| Prepared vs unprepared across 3 events (modelled) | ~615,000 × 3 × (claimed fraction) | 300,000 | far positive |

**And the free audit (P0) is how we prove it:** it reads their own historian records (CIP logs, chemical dosing, downtime) and shows what their past blooms actually cost — before they pay anything. The audit converts every number above from MODELLED to *their* measured.

---

## 4) Viability snapshot (for the pitch)
- Gross margin on software: **85–90%** (COGS 10–15%: cloud + Copernicus + maintenance)
- CAC: SAR 150–400k → payback **6–16 months**
- Ceiling (honest): 10 plants → **SAR 3.0M ≈ $0.8M ARR**; 20 → SAR 6.0M ≈ $1.6M
- Funding ask: **SAR 600k–1.5M (~$160–400k)** — one plant integration + 2 hires
- Cost of acting wrongly (false alarm): only **SAR 25,000** (wasted pre-dose) — that asymmetry is the entire decision rule: act when p > 1/(1+R), R=10 → ~9% *(valid while R ≥ 9 — MODELLED)*

---
*Claim discipline: no day-level forecast-accuracy claims; the event forecast is consumed, not claimed; nothing added to the plant's treatment path; every number here is ESTIMATED/MODELLED until the retrospective calibrates it on real plant records.*
