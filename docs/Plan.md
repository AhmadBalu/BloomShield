# BloomShield — Master Plan
### Miyahthon 3 — Water Production & Resource Sustainability Track

---

## 0. Program Structure

| # | Phase | Dates | Required Output |
|---|---|---|---|
| 1 | Digital Boot Camp | **13–17 Sept 2026 (5 days)** | Daily deliverables below — cumulative, building to a One-Pager |
| 2 | In-Person Camp + Prototype Sprint | Riyadh 6–8 Oct, Rabigh 13–15 Oct, then 5-week sprint | Lab-tested prototype |
| 3 | Final Hackathon | 14–16 Dec 2026, Jeddah | Full investment pitch to judges/investors |
| 4 | Incubator + Accelerator | Post-hackathon | 6-month incubation + 3-month acceleration → commercial launch |

**Core concept:** BloomShield is a solar-powered smart buoy deployed near a SWRO desalination intake, combining:
- **Tier 1 — Early Warning:** satellite (Sentinel-3/CMEMS chlorophyll-a) data fused with on-buoy in-situ sensors (dissolved oxygen, pH, temperature, turbidity) for continuous, ground-truthed bloom-risk prediction.
- **Tier 2 — Non-Lytic Ultrasound Treatment:** an onboard transducer disrupts algal cell buoyancy, causing cells to sink and aggregate away from the intake **intact** — no toxin release, no chemicals.

Roadmap tiers (not built for this hackathon): adaptive-depth intake engineering, microbubble DAF + chitosan polishing, biomass valorization.

---

## 1. Digital Boot Camp — Day-by-Day (13–17 Sept 2026)

This is a fixed 5-day schedule with a specific required deliverable each day. Each day's output is cumulative and feeds the next — do not skip ahead or fall behind, since Day 5's One-Pager requires everything before it.

| Day & Date | Theme | Required Deliverable (المخرج) | BloomShield-Specific Tasks |
|---|---|---|---|
| **Day 1 — Sat 13 Sept** | Water Sector & Challenge | **Boot Camp Output Templates + Team & Challenge Card** *(تسليم قوالب مخرجات المعسكر الرقمي + بطاقة الفريق والتحدي)* | Finalize team roster and role assignments (water/desal engineer, remote sensing & data, commercial lead). Fill the Team Card. Fill the Challenge Card: HAB-driven SWRO intake disruption, framed around the live Sept 2026 Israel desalination crisis and the 2008–09 Fujairah 2 precedent. Confirm platform registration. |
| **Day 2 — Sun 14 Sept** | Problem Formulation | **Approved Problem Statement + Empathy Map** *(بيان مشكلة معتمد + خريطة التعاطف)* | Draft the problem statement: HABs cause unplanned SWRO shutdowns; operators currently react rather than predict. Build the Empathy Map for the primary user — a **desalination plant operations manager**: what they see (satellite bulletins with lag, no real-time buoy data), hear (regulatory/production pressure), think & feel (anxiety over unplanned downtime), say & do (manual chlorophyll sampling, reactive shutdowns). |
| **Day 3 — Mon 15 Sept** | Idea to Tech Concept | **Solution Concept Paper + Alternatives & Competitors Analysis + Hypothesis List** *(ورقة مفهوم الحل + تحليل البدائل والمنافسين + قائمة الفرضيات)* | Write the Solution Concept Paper (see `Idea.md` / `Full_Idea.md`). Competitor analysis must include: **LG Sonic MPC-Buoy** (TRL 9, solar-powered, non-lytic ultrasound, real-time monitoring — but targeted at lakes/reservoirs/drinking-water treatment plants, not SWRO marine intakes), conventional DAF/chemical pretreatment vendors (Veolia, IDE), and satellite-only monitoring services. Hypothesis list: (1) non-lytic ultrasound parameters effective in freshwater/reservoir conditions transfer to higher-flow marine intake conditions — **untested, highest risk**; (2) fusing satellite + in-situ sensor data improves lead time and accuracy over either alone; (3) desal operators will pay for a marine-specific adaptation over adapting a reservoir product themselves. |
| **Day 4 — Tue 16 Sept** | Market Validation & Value | **Market Size & Opportunity Visualization + Ideal Customer Profile (ICP)** *(تصور لحجم السوق والفرصة + ملف العميل المثالي)* | Size the market: GCC/Red Sea SWRO capacity exposed to HAB risk, number of plants, estimated avoided-downtime value per plant per bloom event (use Fujairah 2 and the 2026 Israel event as cost-of-inaction anchors). Build the ICP: a mid-to-large GCC SWRO plant operator (e.g., SWCC-type entity) with prior HAB exposure, existing satellite monitoring but no in-situ buoy or non-chemical treatment layer. |
| **Day 5 — Wed 17 Sept** | Investment Readiness & Qualification | **Integrated One-Pager for Idea & Solution + Cumulative Prior Deliverables** *(ملف One Pager متكامل للفكرة والحل + مخرجات الأيام السابقة)* | Compile Days 1–4 into a single One-Pager: Challenge Card + Problem Statement + Empathy Map summary + Solution Concept + Competitor Differentiation + Market Size + ICP + honest TRL/CRL/IRL scorecard (see `FEASIBILITY.md`) + 90-day plan (Section 2 below) + ask. Submit before the digital camp closes. |

---

## 2. Post-Camp Build Calendar — 18 Sept to the Final Hackathon (14–16 Dec)

### Phase B — Dashboard + sensor/rig sourcing (18–24 Sept)
- **Mon–Tue:** Get Sentinel-3/CMEMS chlorophyll-a data pulling into a script or notebook.
- **Wed–Thu:** Build the simplest possible dashboard shell (map + chlorophyll-a overlay).
- **Fri:** Source: an ultrasound transducer + signal generator, DO/pH/temperature/turbidity probes, a small test tank, and an algae sample or culture.
- **Weekend:** Confirm all parts are in hand or on order — this is the top blocker if not.

### Phase C — First bench trials (25 Sept – 1 Oct)
- **Mon:** Set up the rig; baseline algae sample prepared and counted.
- **Tue–Wed:** Run first trials at 2–3 non-lytic frequency/duration parameters, starting from published ranges (and, if reachable, published LG Sonic parameter ranges as a starting reference point — note they are calibrated for freshwater cyanobacteria, expect retuning needed for marine species and higher flow).
- **Thu:** Measure (1) settling/aggregation and (2) non-lysis confirmation (chlorophyll/protein leakage check).
- **Fri:** Document everything — numbers, photos, video.
- **Weekend:** Prep Riyadh camp materials.

### Phase D — Riyadh In-Person Camp (6–8 Oct)
- Present dashboard + first bench results. Seek a mentor with acoustics/water-treatment R&D background. Get feedback on bench parameters and on the marine-adaptation differentiation angle specifically.

### Phase E — Iterate the bench test (9–12 Oct)
- Adjust parameters based on mentor feedback; run a second, tighter trial round, ideally introducing simulated flow/current conditions to start testing the marine-vs-reservoir difference directly.

### Phase F — Rabigh In-Person Camp (13–15 Oct)
- Present refined data. Validate cost/business assumptions (unit cost, power budget, retrofit complexity) with an industry-track mentor. Ask about pilot access through MEDRC/SWCC.

### Phase G — Scale-up + integration build (16 Oct – 6 Nov)
- **Week 1:** Larger test volume, ideally introducing simulated current/flow to approximate intake conditions.
- **Week 2:** Physical buoy form factor — housing, solar panel + battery sizing, mounting for sensors and transducer.
- **Week 3:** Integrate sensing + ultrasound into one detect-then-respond demo loop (dashboard flags risk → duty-cycled ultrasound response).

### Phase H — Data + financial model (7–13 Nov)
- Consolidate bench trial results. Build the cost model (capex per buoy, opex, avoided-downtime savings vs. Fujairah 2 / Sept 2026 Israel event baselines).

### Phase I — Investor deck + rehearsal prep (14–27 Nov)
- Build the full pitch deck. Freeze the build by end of week 2 — no new features after this point.

### Phase J — Rehearsal (28 Nov – 11 Dec)
- Full dry-run pitches. Prepare for hard questions, especially "how is this different from LG Sonic?" and "why hasn't this been done for desalination already?" Prepare a video backup of bench test + dashboard.

### Phase K — Final Hackathon (14–16 Dec, Jeddah)
- Arrive with: working dashboard, bench-test data and video, physical buoy prototype or model if travel-feasible, financial model, honest TRL/CRL/IRL scorecard, and a clear, rehearsed answer to the LG Sonic differentiation question.

---

## 3. Bottom Line

Submit a two-tier MVP — satellite+sensor early warning fused into one buoy, plus non-lytic ultrasound treatment — framed honestly as **adapting a proven technology category (TRL 9 elsewhere) to an unvalidated, harder use case (SWRO marine intake conditions)**, not as inventing new science. That is a more credible and more fundable story than either overclaiming novelty or ignoring existing competition.
