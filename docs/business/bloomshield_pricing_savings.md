# BloomShield — ماذا ستدفع المحطة وماذا ستوفر؟
**What the plant pays vs what it saves — mid-capacity SWRO plant (100,000 m³/day example)**
All prices **ESTIMATED** · all savings **MODELLED** until one plant's own records calibrate them (that is what the free retrospective P0 does).
**Status:** v5 (Oct 16, 2026) — ladder reconciled to **audit (free) → Monitor subscription → success fee per validated catch → fleet licence**; sensing is now the customer's optional capital decision, not a tier. Savings model unchanged. All $/SAR figures **ESTIMATED**.

---

## 1) What they pay — كم ستدفع

### First time (one-off)
| Item | SAR | Note |
|---|---|---|
| P0 — Bloom-Cost Retrospective (**the FREE entry point**) | **FREE** | one plant, 12–24 months of records, under NDA — the wedge; measures THEIR real C_hit and C_fa |
| P2 — Advisory integration (optional) | 50,000 – 150,000 | read-only data connection (API/historian in) + panel out; **no write path to plant control — ever**; optional, later |
| P3 — sensors package for their existing buoy (optional, no-coverage markets only) | **ESTIMATED** ≈ $10,000–19,000 (≈ 40,000 – 71,000) | COTS sensors; **the customer's optional capital decision — not our product**; Saudi excluded — NCEC network exists |
| P3 — complete monitored buoy (optional) | **ESTIMATED** ≈ $45,000–120,000 (≈ 170,000 – 450,000) | hardware only, thin margin, service contract separate |

### Monthly (recurring)
| Item | SAR / month | Note |
|---|---|---|
| P1 — **Monitor subscription** (the engine) | **10,000 – 20,000** | mid-capacity plant ≈ 15,000/month → **ACV ≈ SAR 180k/yr (~$48k)**; first pilot season at 50% off for the reference plant |
| P2 — Advisory integration licence (optional) | 10,000 | only if they bought the integration |
| P3 service contract (if buoy sold) | ~2,000 – 5,000 | sensor cleaning 2–4×/season + calibration |
| P4 — success fee per validated catch (alternative to P1) | 15–25% of verified avoided cost, year 1 (*ESTIMATED*) | the "no saving, no pay" option |
| Fleet licence (multi-plant) | priced per fleet (*ESTIMATED*) | the rung above P1, for operators running several plants |

**Typical all-in year 1 (no hardware):**
P0 free + P1 at 15k/month = **SAR 180,000/year** (~$48k); first pilot season at 50% off (reference plant) = **SAR 90,000** — nothing added to the treatment path.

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
> Subscription = SAR 180k/year (mid-capacity).
> Avoiding **one** bad production day (250k) + two unnecessary CIPs (80k) = **330k saved in one season**.
> **One correct decision per year pays for the product — with room to spare at the reduced price.**
> The lower the price, the stronger this anchor: the same conservative saving now covers the
> subscription with ~150k to spare. Every event after that is upside.

| Scenario (2–3 events/season, conservative) | SAR/yr saved | SAR/yr cost (P1 mid) | Net |
|---|---|---|---|
| 1 bad day avoided only | 250,000 | 180,000 | **+70k** |
| 1 bad day + 2 CIPs avoided | 330,000 | 180,000 | **+150k** |
| 2 bad days + 2 CIPs | 580,000 | 180,000 | **+400k** |
| Prepared vs unprepared across 3 events (modelled) | ~615,000 × 3 × (claimed fraction) | 180,000 | far positive |

**And the free audit (P0) is how we prove it:** it reads their own historian records (CIP logs, chemical dosing, downtime) and shows what their past blooms actually cost — before they pay anything. The audit converts every number above from MODELLED to *their* measured.

---

## 4) Viability snapshot (for the pitch)
- **The anchor is coagulant spend** — total chemical budget is only ~1–2% of OPEX, and the coagulant top-up we time is a small slice of *that*; the asymmetry (hit ≫ false alarm) is what makes a low threshold rational — *ESTIMATED*
- Gross margin on software: **85–90%** (COGS 10–15%: cloud + Copernicus + maintenance)
- CAC: the **free P0 is the first plant's CAC** (paid in analyst time, not cash); target CAC on referral plants **≤ SAR 100–150k** → payback **8–16 months**
- Ceiling (honest): 10 plants → **SAR 1.8M ≈ $0.5M ARR**; 20 → SAR 3.6M ≈ **$1.0M ARR** — about a $1M ARR ceiling
- Funding ask: **SAR 400k–1M (~$105–265k)** — lighter build: one plant integration + 2 hires
- Cost of acting wrongly (false alarm): only **SAR 25,000** (wasted pre-dose) — that asymmetry is the entire decision rule: act when p > 1/(1+R), R=10 → ~9% *(valid while R ≥ 9 — MODELLED)*

---
*Claim discipline: no day-level forecast-accuracy claims; the event forecast is consumed, not claimed; nothing added to the plant's treatment path; every number here is ESTIMATED/MODELLED until the retrospective calibrates it on real plant records.*
