# The global bloom map — what can and cannot be built

*Asked: "can we train a model to map all algal blooms in the world?" The honest answer splits
into two things that are usually conflated, and one of them is not buildable.*

---

## 1. Mapping (detection) is not predicting — and only one of them is ours

- **Detection / mapping** = "is there a bloom-looking patch here right now". That is already a
  global product: Copernicus, NOAA and OC-CCI publish daily global chlorophyll and
  phytoplankton functional types. Re-deriving it with ML is not a contribution, and it is not a
  product we can sell: the incumbents give it away.
- **Prediction** = "will this intake be hit, and should we act". That is what BloomShield does,
  it needs a **site's own record**, and it is the thing that was measured to have skill
  (California AUC 0.899; Tampa Bay AUC 0.941 vs 0.824 persistence).

**And the global satellite-only route is already falsified in our own work:** the same method
transplanted to a Gulf satellite box returned **no skill** (masked holdout AUC 0.545 vs a 0.614
persistence baseline), because coastal satellite chlorophyll is noise-dominated (lag-1
autocorrelation 0.24 versus 0.83 at a pier). `CASE_STUDY_SAUDI_GULF.md`.

## 2. Why a supervised GLOBAL model cannot be trained

A supervised model needs labels. The only global label source is the **HAEDAT** event database
(IOC-UNESCO / ICES / PICES): **14,123 events, 14,057 geolocated, 1770→2026**, with country,
species, effects and lat/lon. Pulled and measured:

| | |
|---|---|
| Top 3 reporters (French Polynesia, Philippines, France) | **45% of all events** |
| **Every Gulf state combined** (Saudi 4 · Kuwait 1 · Oman 23 · UAE 0 · Qatar 0 · Bahrain 0 · Yemen 0) | **28 events = 0.20%** |
| Top causative species | *Pyrodinium bahamense* (806), *Dinophysis acuminata* (621), *Microcystis* (370) |

Training on this learns **where monitoring programmes are**, not where blooms are. The Gulf —
the densest desalination market on earth and our entire customer base — is effectively blank.
Any model "trained on the world" would therefore be weakest exactly where we sell.

## 3. What IS worth building, and is built

`docs/figures/bloom_evidence_map.html` (+ `.png`) — a global evidence map with three honest
layers:

1. **documented events** — all 14,057 geolocated HAEDAT points;
2. **our validated sites** — California (SCCOOS, 2013→) and Tampa Bay (FWC cell counts, 2015→),
   the only two places where a label exists and skill has been measured;
3. **the market** — the Gulf / Red Sea box and the target plants (Jubail/Ras Al Khair, Shuqaiq,
   Fujairah, Az-Zour, Barka/Sohar).

The map's message is the business case: **the dots are where someone is watching; the plants are
where nobody is.** That is the gap the intake record closes, and it is why our product is a
decision layer on a plant's own data rather than a global bloom detector.

## 4. Compute reality

A global 4 km daily ocean-colour series over 10+ years is terabytes; our deployment is a
single small VPS. A *coarse* global layer (25 km, monthly, CMEMS) is feasible and is what a
"world map" product would honestly be — a **context and prioritisation layer**, never the
predictive claim.

## 5. The one-line position

> We can map **where blooms are documented** (HAEDAT, 14,057 events) and we can show **where
> the monitoring gaps are** — but a global *predictive* model is not trainable from public data,
> because the global label set is a map of monitoring effort (top 3 reporters = 45% of records;
> all Gulf states = 0.20%). Prediction needs one plant's own intake record, which is why that
> record is our ask and not a nice-to-have.
