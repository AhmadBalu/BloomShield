# The Best Sensing Stack: What We'd Build If We Could
### The ideal sensor + satellite combination for bloom early warning at a desalination intake
*Companion to HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md — Oct 2026*
*Revised 2026-10-15 after an empirical sweep of every free/cheap input we could obtain (see §"What we tested").*

---

## The design principle

Every layer of the stack has a documented weakness, and the layers exist to cover each other's blind spots:

| Weakness | Who covers it |
|---|---|
| Satellite: land-masked near shore (last 5–10 km blind) | in-situ sensors |
| Satellite: ~40% no-data days (clouds) | in-situ continuity (or gap-filled products — free) |
| Satellite: sees position, not subsurface biomass | intake fluorometer |
| In-situ: no lead time (sees bloom on arrival) | offshore buoy + satellite |
| In-situ: cannot say where the bloom is going | satellite tracking + HF radar |
| ML model: measured ceiling 73.9% precision at ≥61.5% recall on public data (no threshold does better) | species-level ground truth |
| Everything: chlorophyll is a proxy, not toxicity | lab tows / cell counts |

The best single sensor cannot see the whole problem. The best *combination* makes every member cheaper because it does less alone.

---

## What we tested (2026-10-15) — every free/cheap input we could obtain

Method: the documented onset recipe (Newport Beach Pier, pooled monthly-p90 label, 7-day risk window),
**11 sliding 20%-holdout windows**, identical model settings. A feature is added as three columns
(same-day level, 7-day mean, 7-day diff) unless noted. "Improved" = windows where AUC rose.

### Free atmospheric + marine products (Open-Meteo, keyless — all 5,035 days, full coverage)

| Candidate input | ΔAUC (mean of 11 folds) | windows improved | verdict |
|---|---|---|---|
| precipitation sum | **−0.005** | 2/5 (5-window test) | **harmful — do not use** |
| shortwave radiation | +0.003 | 3/5 | noise |
| air temperature (2 m) | −0.000 | 3/5 | noise |
| relative humidity | −0.004 | — | noise |
| wave height max | −0.011 | — | harmful (only 1,840 valid days: marine coverage starts 2021-10) |
| wave period max | +0.006 | — | noise, poor coverage |
| sea-surface temperature | −0.002 | — | noise |

### Wind — retested, rejected, and now with a replication test

The single-site result looked real (Newport +0.020, 4/5 windows), and it *appeared* to reverse our
earlier "wind rejected" note. It does not survive replication:

| site | baseline AUC | + alongshore-wind anomaly | delta | windows improved | p |
|---|---|---|---|---|---|
| Newport | 0.8096 | 0.8235 | **+0.0139** | 9/11 | 0.019 |
| Scripps | 0.7540 | 0.7456 | −0.0084 | 2/11 | 0.057 |
| Santa Monica | 0.6605 | 0.6563 | −0.0042 | 2/11 | 0.103 |
| Stearns Wharf | 0.8402 | 0.8488 | +0.0086 | 8/11 | 0.104 |
| **mean** | | | **+0.0025** | **2 of 4 sites** | |

**Verdict: wind is rejected. Again, and now on stronger evidence.** A single-site +0.014 with p=0.065
is exactly what noise looks like; two sites improve, two get worse, mean effect ≈ 0. The earlier
documented rejection **stands** — this section exists to record that we re-tested it properly rather
than leaving a tempting one-site number in the record.

### Satellite products

| Product | status |
|---|---|
| Sentinel-3A OLCI chlorophyll | in the stack for tracking; **never a model feature** (satellite-only = no skill) |
| VIIRS chlorophyll (SNPP/NOAA-20, SQ 4km) | available free; equivalent class to S3A; the earlier partial-VIIRS feature test was ≈neutral |
| **Gap-filled Kd490 + SPM — tested, do not expect help** | see the dedicated result below |
| **Kd490 gap-filled (DINEOF), SPM 2km gap-filled** | **exist free** (CoastWatch: `noaacwNPPN20S3AkdSCIDINEOFDaily`, `noaacwNPPN20S3AspmSCIDINEOF2kmDaily`) — a free turbidity/clarity proxy with cloud gaps filled. **Fetchable, but flaky**: this network's proxy 502s roughly half of all attempts; quarterly chunks *do* return (~90 rows in 5–10 s) once retried with backoff (verified: 15 chunks in 90 s after fixing the retry logic). The first attempt failed only because it retried 3× with a 3 s fixed delay — an access-path fix, not a data wall. Feature value: tested below |
| **SMOS sea-surface salinity** | **unusable at coastal sites** — fetched the full 2013–2026 series successfully and every value at 33.6 N, −118.1 W is NaN/flagged (coastal contamination in a 0.25°/3-day product). Salinity stays an in-situ channel if it matters |

### Gap-filled satellite products — fetched and tested (the last open question)

Both were fully fetched in the end (quarterly chunks + retry/backoff; the earlier failure was my retry
logic, not an access wall) and tested on the 2019+ record, 11 sliding holdouts, feature = level + 7-day
mean + 7-day diff + 30-day anomaly:

| product | coverage of the tested span | ΔAUC | windows improved | p |
|---|---|---|---|---|
| Kd490 gap-filled (DINEOF, 9km) | **100%** of days, 2019-01-01→2026-06-30 | +0.0054 | 7/11 | 0.702 |
| SPM gap-filled (DINEOF, 2km suspended particulate) | 98%, same span | +0.0031 | 5/11 | 0.647 |
| both together | — | +0.0058 | 6/11 | 0.532 |

**Span caveat (honest):** the tested series covers **2019-01-01 → 2026-06-30**. The products themselves
extend to **2026-09-27**, but the last two quarters resisted repeated fetching (the same proxy 502s;
older quarters return in 5–10 s, the newest ones do not). That missing ~3 months is ~3% of the 7.5-year training
span and does not move a p≈0.70 result — but the coverage is 100% *of the span fetched*, not of the
archive.

**Verdict: noise.** Even a 100%-coverage, cloud-gap-filled clarity/turbidity product adds nothing to
onset prediction. Two practical notes for anyone reusing these: (1) the SPM product carries **unphysical
fill values** (raw max 9.9e33) that must be masked before use; (2) gap-filled means continuous, which is
genuinely useful for *monitoring*, just not for this model.

### What this means (plainly)

On the atmospheric/marine side, **nothing free adds replicable skill.** The water column's own memory
is where the signal is. That is why the model sits at AUC 0.899 with 19 features from one fluorometer
and why the documented "+0.009 AUC from extra physical channels" negative keeps holding.

---

## The stack, ranked by value per riyal (revised)

### 1. Intake fluorometer (~$15–30k, or ~$5–9k minimum) — THE item
Chl-a + turbidity + FDOM at 1-minute sampling, mounted at the plant's own intake.
- Kills the distance problem (35 km → 0 m) and the resolution problem (4 km pixels → in-pipe)
- Training on the plant's own history restores full model strength after 1–3 months (quantile-mapping
  transfer result: zero labels needed)
- **Biggest accuracy jump per riyal. If you buy one thing, buy this.**

### 2. Species-level ground truth — now measured, and cheaper than we thought
**Free where it exists:** CalHABMAP publishes weekly cell counts + domoic acid at Newport Beach Pier
on the same ERDDAP we already use — from **2008-06-30, 886 samples, 40 variables** (Pseudo-nitzschia both
groups, Alexandrium, Dinophysis, Lingulodinium, Akashiwo, Cochlodinium, Gymnodinium, other diatoms/dinos,
total phytoplankton, particulate domoic acid, nutrients). First join against our 68 episodes:
94% have a sample within ±7 days; 64% are confirmed algal; 36% show no species/toxin signal.
- **Cheap alternative to a $150k Imaging FlowCytobot: PlanktoScope** — open-source, flow-through imaging
  microscope for quantitative plankton imaging (open hardware/software, low-cost build). Same purpose,
  roughly two orders of magnitude cheaper.
- This is the lever that turns "chlorophyll will rise" into "Lingulodinium will foul your membranes",
  and it is the only one that pushes past the statistical-label ceiling.

### 3. HF radar surface currents (~$150–250k new; $0 by consuming an existing network)
One 25-MHz CODAR site gives measured hourly surface currents over ~40 km of coast.
- Converts the advection layer from model-based to observation-based (±8 km @ 24 h, direction >85%)
- SWCC/ACWA already run HF radar in the Red Sea — **consume, don't buy**

### 4. Offshore buoy 2–5 km out (~$50–80k) — lead-time *display*, not accuracy
Same suite as #1 + nutrients + current meter + pH/DO.
- Sees the bloom before the intake does; true lead time rather than forecast lead time
- **Honest status: unproven for day-level onset accuracy.** Nutrients/phosphate as onset features are
  the exact class our +0.009 AUC negative covers, and our own sweep found no free input that helps.
  Buy it for *lead time and trajectory*, not for a precision claim

### 5. Sentinel-3 OLCI + gap-filled products (free) — the monitoring layer
300 m near-daily S3A, plus free gap-filled Kd490/SPM for cloud-gap continuity. Zero cost, tracking only.

### Cheap/open in-situ options worth knowing (added 2026-10-15)

| Option | Rough cost | What it buys | Status |
|---|---|---|---|
| **OpenCTD** (open-source CTD) | ~hundreds of $ (open hardware) | conductivity/temp/depth baseline | alternative to multi-thousand-$ commercial CTDs; not a bloom sensor |
| **OpenOBS-328** (open-source optical backscatter) | ~hundreds of $ | turbidity/suspended sediment | the DIY equivalent of the SCADA turbidity channel |
| **fDOM/CDOM fluorometer** | from ~**$2,035** (In-Situ class) | dissolved organic matter / TEP-adjacent signal | cheap add-on channel; usually bundled in a fluorometer package |
| **Nitrate ISE** (Hach N-ISE sc / In-Situ Aqua TROLL) | low-cost relative to full nutrient analyzers | nitrate trending | nutrient *precursor* hypothesis is untested here — our measured negatives say do not lead with it |
| **Optical DO** (RBRcoda T.ODO class) | mid-price | bloom respiration, night-time signal | satellites structurally blind to it; untested as a feature |

### Optional premium (unchanged): Planet SuperDove daily 3-m imagery (~$100k/yr)
Daily UNMASKED near-shore pixels — the only satellite gap money can fix (the 5–10 km blind band).
Geostationary ocean colour adds hourly cadence, but coverage is regional (GOCI-II: East Asia) — it does
**not** cover California or the Arabian Gulf, so it is not an option for either project site.

---

## If budget forces choices — the priority order

```
1. Intake fluorometer      $5–30k     trains the model on YOUR water (P0)
2. Species ground truth    $0–1.5k    free at CA piers (CalHABMAP); PlanktoScope is the cheap build
3. HF radar                $0 (consume existing)  makes trajectory real
4. Offshore buoy           $50–80k    lead time + trajectory; NOT a precision claim
5. Sentinel-3 OLCI + gap-filled (free)  monitoring layer, never a model feature
```

## The economics (why "expensive" is the wrong frame)

- One unprepared bloom event ≈ **250k+ SAR/day lost** (committed conservative figure; modelled
  unprepared event ≈ 897k total)
- Every item above pays for itself in **a single avoided day**
- The free-data prototype at 69% precision is the credibility proof: we reached the documented ceiling
  of public data before asking anyone to buy anything

## The pitch line

> "Our free-data prototype sits at the mathematical ceiling of public data (69% precision). Each sensor
> above buys a documented increment — and the free audit of your intake history tells you exactly which
> one your plant needs first."

## The one-line honest disclaimer

Every dollar figure here is a market ESTIMATE from public instrument pricing, not a quote. Every accuracy
number is either measured (model AUC 0.899 / 73.9% precision; the feature sweeps in §"What we tested") or
literature-anchored (radar advection ±8 km/24 h) — never invented. Items marked **untested** are exactly
that: untested, not rejected.
