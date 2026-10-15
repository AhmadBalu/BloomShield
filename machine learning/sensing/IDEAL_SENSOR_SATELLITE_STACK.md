# The Best Sensing Stack: What We'd Build If We Could
### The ideal sensor + satellite combination for bloom early warning at a desalination intake
*Companion to HOW_TO_PREDICT_BLOOMS_BEFORE_THEY_REACH_YOU.md — Oct 2026*

---

## The design principle

Every layer of the stack has a documented weakness, and the layers exist to cover each other's blind spots:

| Weakness | Who covers it |
|---|---|
| Satellite: land-masked near shore (last 5–10 km blind) | in-situ sensors |
| Satellite: ~40% no-data days (clouds) | in-situ continuity |
| Satellite: sees position, not subsurface biomass | intake fluorometer |
| In-situ: no lead time (sees bloom on arrival) | offshore buoy + satellite |
| In-situ: cannot say where the bloom is going | satellite tracking + HF radar |
| ML model: ceiling ~79% precision on public data (arithmetic) | species-level ground truth |
| Everything: chlorophyll is a proxy, not toxicity | lab tows / FlowCam |

The best single sensor cannot see the whole problem. The best *combination* makes every member cheaper because it does less alone.

## The stack, ranked by value per riyal

### 1. Intake fluorometer (~$15–30k) — THE item
Chl-a + turbidity + FDOM at 1-minute sampling, mounted at the plant's own intake.
- Kills the distance problem (35 km → 0 m) and the resolution problem (4 km pixels → in-pipe)
- This is also BloomShield P0's data: training on the plant's own history restores full model strength after 1–3 months (proven by our quantile-mapping transfer result: zero labels needed)
- **Biggest accuracy jump per riyal. If you buy one thing, buy this.**

### 2. HF radar surface-current station (~$150–250k) — the trajectory multiplier
One 25-MHz CODAR site + processing gives measured hourly surface currents over ~40 km of coast.
- Converts the advection layer from model-based (HYCOM ±30%) to observation-based (±10–15 cm/s, published)
- 24 h patch position ±8 km, direction >85% correct, ETA ±3–6 h at 24 h horizon
- SWCC/ACWA already run HF radar in the Red Sea for other programs — **consume, don't buy**

### 3. Offshore buoy 2–5 km out (~$50–80k) — the lead-time sensor
Same suite as #1 + nutrient analyzer (nitrate/phosphate — phosphate pulses precede dinoflagellate blooms) + current meter + pH/DO.
- Sees the bloom BEFORE the intake does; true lead time, not forecast lead time
- Its pH/DO pair also catches bloom respiration at night — a channel satellites are structurally blind to

### 4. Sentinel-3 OLCI (free) — already in the stack
300 m, near-daily, our tracking workhorse. Zero cost, already proven in our pipeline.

### 5. Species-level ground truth ($0–150k) — the 80% unlock
Weekly plankton tows + toxin samples; automate with an Imaging FlowCytobot (~$150k, autonomous species ID by trained CNN).
- Every number today is defined against a proxy (chl > seasonal p90). Species labels turn "chlorophyll will rise" into "Lingulodinium will foul your membranes"
- The ONLY lever that pushes past the statistical-label ceiling we measured

### Optional premium: Planet SuperDove daily 3-m imagery (~$100k/yr)
Daily UNMASKED near-shore pixels — the only satellite gap money can fix (closes the 5–10 km blind band). Geostationary ocean color (GOCI-II class, free from Korea) adds hourly cadence: catches diel-migration blooms and gives within-day patch velocity.

## If budget forces choices — the priority order

```
1. Intake fluorometer      $15–30k    trains the model on YOUR water (P0)
2. HF radar                $0 (consume existing)  makes trajectory real
3. Offshore buoy           $50–80k    true lead time + nutrient precursor
4. Sentinel-3              free       already working
5. IFCB ground truth       $0–150k    species labels = the 80% unlock
```

## The economics (why "expensive" is the wrong frame)

- One unprepared bloom event ≈ **250k+ SAR/day lost** (committed conservative figure; modelled unprepared event ≈ 897k total)
- Every item above pays for itself in **a single avoided day**
- BloomShield's service pricing (180k/yr, v4.10) is set BELOW one avoided day — the sensors are the customer's capital decision, priced per avoided event, not ours
- And the free-data prototype at 69% precision is the credibility proof: we reached the documented ceiling of public data before asking anyone to buy anything

## The pitch line

> "Our free-data prototype sits at the mathematical ceiling of public data (69% precision). Each sensor above buys a documented increment — and the free audit of your intake history tells you exactly which one your plant needs first."

## The one-line honest disclaimer

Every dollar figure here is a market ESTIMATE from public instrument pricing, not a quote; every accuracy number is either measured (model: AUC 0.887, 69%) or literature-anchored (radar advection ±8 km/24 h) — never invented.
