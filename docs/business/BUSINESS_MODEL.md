# BloomShield v4 — Business Model
## Selling avoided bloom cost to SWRO operators

**Date:** Oct 10, 2026 · **Status:** v4.10 (Oct 13, 2026) · **Author:** Ahmd + Hermes

> **v4.10 note (2026-10-13) — pricing ladder reduced (~40% cut).** Founder decision: the v4.9
> ladder was too aggressive for an unvalidated team. P0 paid tier **SAR 40–80k** (was 60–120k);
> P1 **SAR 10–20k/plant/month tiered by capacity** (was 15–35k), mid-capacity ACV ≈ **SAR 180k/yr
> (~$48k)** (was ≈ 300k/$80k), **first pilot season at 50% off for the reference plant**; P2
> **SAR 50–150k one-off + SAR 10k/month** (was 100–300k + 15k/mo); P4 **15–25%** of verified
> avoided cost (was 20–30%). P3 unchanged (market-priced hardware). Funding ask **SAR 400k–1M
> (~$105–265k)** (was 600k–1.5M). Unit economics in §4 recomputed accordingly.

> **v4.9 note (2026-10-13) — P5 removed.** By founder decision, the photo-based bloom
> identification / fisher-reporting feature (tier **P5**) is **removed from the project** — it is
> no longer part of any product surface, and §2.3 is deleted. The ladder returns to **P0–P4**.
> Ledger **E53/E54 struck** as **RETRACTED/RETIRED v4.9**; forbidden claim **#16** remains in
> force (no working classifier exists).

---

## 1. Value proposition (one line)

> BloomShield is a **forecast-aware adaptive pretreatment controller**: it consumes the bloom
> risk it predicts from the site's own measured record, plus any forecast the plant already receives — and decides **which** pretreatment
> response to run, **when**, and **at what confidence**. It prices the bloom before it costs you,
> and sequences a non-lytic response so a plant keeps producing through the event and finance
> gets a number instead of an incident report.

---

## 2. What we sell (five offerings, one ladder)

| # | Product | What the operator gets | Price (draft) | Type |
|---|---|---|---|---|
| **P0** | **Bloom-Cost Retrospective** | One-off audit: what past bloom events cost *this* plant (CIP, chemicals, uptime, membrane amortisation), with assumptions listed | **SAR 40–80k** ($11–21k) | one-time, paid pilot wedge |
| **P1** | **Fouling-$ Copilot** (forecast-aware decision layer) | **Lead-time + probability alert** (e.g. "bloom at intake in ~8 h, P = 62%"), live FCI, response recommendation governed by the act/wait rule (§2.1), event log, post-event savings report | **SAR 10–20k/plant/month, tiered by capacity** (first pilot season at 50% off for the reference plant) | **recurring — the engine** |
| **P2** | **Advisory integration** | Read-only data connection (API/historian feed in) + the decision panel embedded in the operator's environment (API/dashboard out). No write path to plant control — ever; plant SOP governs every conflict. Audit trail for regulators | **SAR 50–150k** one-time integration + SAR 10k/month | license + SaaS |
| **P3** | **Monitoring hardware — sensors or a complete buoy** | Water-quality sensing (chlorophyll-a, phycocyanin, turbidity, TOC) supplied as a **sensor package the customer fits to their own buoy**, or as a **complete monitored buoy**. Feeds the prediction model with local data **where no monitoring network exists** | **ESTIMATED** — sensor package and full-buoy tiers; priced per site. See §2.2 | hardware + installation + service |
| **P4** | **Share-of-savings option** | Same as P1 with fees tied to verified avoided cost | 15–25% of verified avoided cost, year 1 | alternative to P1 |

**Why P0 first:** operators do not buy metrics they cannot check. A retrospective on *their own*
records is the cheapest way to make the number credible — and it is the same work as the M2
demo, so the marketing asset and the product asset are one artifact.

**Why P1 is the engine:** pure software, 85–90% gross margin, recurring, and it
compounds in value as the plant's history accumulates inside the model.

**Why P3 exists, and who it is for.** A plant cannot run a prediction layer on data it does not
have. **Saudi Arabia already has coverage** — a 35-buoy network across ~3,500 km (E25) inside a
satellite→drone→buoy→lab stack (E26) — so Saudi buyers generally need **P1 alone**. The P3 market is
**everywhere that coverage does not exist**: plants and countries with no monitoring network, and
plants whose intake is far from any national buoy. For those buyers the sensor *is* the enabling
step — without it there is no local signal, and without a local signal the prediction has nothing to
sharpening. We sell the sensing two ways because buyers differ: **bring your own buoy** (sensor package,
cheapest, uses the customer's existing mooring) or **we supply the buoy** (turnkey, for sites with no
asset at all).

### 2.1 The deliverable is the decision layer (software IP + optional sensing hardware)

BloomShield predicts the site's bloom **risk** from its own measured record and also consumes the plant's existing 24–72 h event forecast
(E27) — and **not a treatment device**. It is the **decision** on top of both: which response,
when, at what confidence. That decision is priced by the act/wait rule:

> **Act when** p > p* = C_fa / (C_fa + (C_hit − C_mit)), i.e. **p* = 1/(1+R)** with
> **R = (C_hit − C_mit)/C_fa**. Default: C_hit − C_mit = **250,000 SAR**, C_fa = **25,000 SAR**
> → R = 10 → **p* ≈ 9%**. *SIMULATED* (see `../problem/PROBLEM_STATEMENT.md` §4.2).

**Threshold validity (why the headline is conditional).** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so
an equal error in both costs cancels; the 'act at ~10%' figure holds **only while R ≥ 9** (at R = 2.5
the same rule says **WAIT** on a 10% signal, p* = 28.6%). The default is **MODELLED** (SIMULATED),
not measured — no plant data exists to calibrate it (§8). The layer is **advisory**
(human-in-the-loop) and does not control the fouling load.

The sale is therefore **timing**: the controller tells the plant that a ~10% bloom risk already
justifies a cheap coagulant top-up (low C_fa → low p*), while a throttle should wait for a far
higher confidence (high C_fa → high p*). A raw forecast cannot make that call. The fee is set
against the **FCI it decides the timing of** — the avoided production and chemical cost — not
against hypothetical hardware.

---

## 3. Buyer, champion, channel

| Role | Who | What they care about |
|---|---|---|
| Economic buyer | The **operator/developer** running the plant under a 25-year build-own-operate contract — **ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy & Water, Metito**; the operations/performance team owns the pretreatment-start decision. **Not SWA** (regulator + capital-project client) and **not SWPC** (offtaker/spec-writer — a gate, not a buyer). | Water security, OPEX per m³, penalty/uptime clauses |
| User-champion | Plant manager / operations & automation head | Not being surprised; chemicals budget; CIP pain; regulator questions |
| Blocker | Whoever owns data governance | No raw plant data leaves the site — must be designed for, not argued away |
| Channel | Pretreatment EPCs, membrane suppliers, chemical vendors, SWCC's Institute for Innovation in Water Technologies and Advanced Research | Attaching a decision layer to kit they already sell |

**Entry motion:** mentor/SWCC introduction or **SWIC's Desalination Technology Incubation and Acceleration Program** → retrospective conversation (not a demo) →
free/subsidised P0 on one event → paid P1 pilot on one plant → reference plant → regional rollout.

**National-priority framing:** Vision 2030 water security + the Sept 2026 regional shock makes
this a resilience story for Saudi regulators, not just an efficiency story for a plant.

---

## 4. Unit economics (draft — reproducible in `FINANCIALS.xlsx`)

| Line | Value | Note |
|---|---|---|
| ACV per plant (P1, mid-capacity) | SAR 180k (~$48k) | SAR 15k/month mid-capacity (tiered 10–20k); first pilot season at 50% off for the reference plant |
| Incremental COGS | ~10–15% | cloud + Copernicus access + model maintenance |
| **Gross margin** | **~85–90% on software (P0–P2)** | hardware (P3) carries materially lower margin and is quoted per site |
| CAC — first plant | **The free P0 is the first plant's CAC** | paid in analyst time, not cash — this is why P0 stays free: it is both the wedge and the acquisition cost |
| CAC — referral plants (target) | **≤ SAR 100–150k** | the reference plant carries the proof burden; subsequent plants sell on its verified avoided cost |
| Payback | **8–16 months** | improving as the reference plant shortens the cycle |
| Renewal logic | Switching cost rises with history depth (their hydrography + fouling history lives in our model) | target >90% gross retention |

**Anchor line (stronger at the lower price):** one correct decision per season — a saved
production day (250k) + avoided CIPs — is **SAR 250–400k conservative**; that still covers the
annual subscription (mid ≈ 180k/yr) with margin. At the reduced price the anchor got **stronger**,
not weaker.

**Ceiling, stated honestly:** 10 plants ≈ **SAR 1.8M ARR (≈ $0.5M)**; 20 plants ≈ **SAR 3.6M
(≈ $1.0M ARR)** — the ceiling is **about $1M ARR**.
That is a real, fundable, niche B2B software business — not a venture-scale unicorn. Saying this
out loud is a feature: judges and plant managers both punish inflation.

---

## 5. Competitive positioning

| Alternative | What they do | Our gap |
|---|---|---|
| CMEMS / IEO / ASIMUTH forecast bulletins | Free or subsidised bloom forecasts | No lead-time + probability alert, no cost translation, no response loop, no plant history |
| **Gulf operators' own AI intake models** (SWCC, ACWA Power, TAQA) | Predict HABs/high turbidity **24–72 h ahead** (E27) | They predict *that* a bloom comes; they do not convert it to a lead time + probability, select the *method by species*, or price act-vs-wait. **We consume their forecast and sit downstream of it, not against it.** |
| The plant's own pretreatment train | Dial up coagulant/oxidant by instinct | No economics, no sequencing, no species logic, no act/wait threshold; the instinct route (oxidant) adds lysis |
| Consultants / lab studies | Ad-hoc bloom studies and jar tests | Not a recurring product; no control loop |
| Plant historian / SCADA analytics | Trends and alarms | No bloom-exposure model, no cost model, no method selection |

**Defensible edge:** the **species→method selection table** (which method, for which taxon, at
what price) plus the plant's accumulated bloom-response history inside our model. Both get
stronger every bloom season and neither is available off the shelf. Note the honest flip side:
our buyers already have forecasting and monitoring, so we must sell *on top of* mature systems,
not into a vacuum — a harder sale, and a more defensible one.

---

## 6. Revenue plan by milestone (no invented revenue)

| Milestone | Date | Honest revenue | Ask |
|---|---|---|---|
| MiyahThon final | Dec 14–16, 2026 | **SAR 0** — concept + working demo + one LOI | Prize (non-dilutive) + mentor intros |
| Senior project | Semester 2027 | **SAR 0–80k** if the retrospective converts to a paid P0 | University/partner support |
| Pre-seed | 2027 | **SAR 0 recurring; 1 paid pilot** | SAR 400k–1M (~$105–265k) — lighter build: one plant integration + 2 hires |
| Seed-ready | post-pilot | 2–4 plants on P1 | Only if the pilot shows verified avoided cost |

---

## 7. Business risks

| Risk | Severity | Mitigation |
|---|---|---|
| Long B2B cycle; water procurement is slow | High | Mentor intros; P0 wedge is cheap and fast; share-of-savings (P4) removes budget friction |
| Operator does not believe a new metric | High | P0 on their own records before any subscription talk; publish model error openly |
| Data governance blocks access | High | Design for on-premise/aggregated ingestion; NDA-first; never request raw operational dumps |
| Niche ceiling | Medium | Accept and state it; grow by adding hazards (turbidity events, oil, brine intrusion), not by pretending to be bigger |
| Hardware dependency for P2 | Medium | P2 is optional; P0/P1 stand alone on data alone |
| A supplier bundles a free copy | Low/Medium | Move fast on the reference plant; own the plant-history data moat |

---

## 8. What we will not claim
- No revenue figure we have not been paid.
- No "market size" number without a source and a grade (`../research/EVIDENCE_LEDGER.md`).
- No claim that a plant *will* replace membranes because of a bloom — the Sept 2026 event went
  the other way (see v3→v4 change item 1 in `../README.md`).
- **No day-level event-forecast-accuracy claim** — the seasonal risk model is measured and reproducible, and we consume the
  plant's existing forecast (E25–E27). We sell the decision on top of it.
- **No claim that the p* ≈ 9% default is calibrated** — C_hit, C_mit and C_fa stay SIMULATED
  until one real plant's bloom + CIP + chemical + production records arrive (M1/G1).
- **No claim of a working bloom classifier.** No image model exists — the photo-based bloom
  identification feature was **removed from the project in v4.9** (founder decision; ledger E53
  struck as RETRACTED/RETIRED). We never quote an accuracy figure we have not measured, and we
  never present a photo taxon call as a laboratory confirmation (forbidden claim #16,
  `../research/EVIDENCE_LEDGER.md`).
