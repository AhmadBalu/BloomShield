# Can we train ONE bloom model from public in-situ data across continents?

*Research note. Question asked: "if we can build something that works using public in-situ data —
some in Europe, some in America, some in South America, some in Africa — then use wind with them,
we can do prediction models." What the data actually allows, measured.*

---

## 1. The answer

**Cross-site learning works inside a programme; cross-continent transfer does not (yet); and a
DAILY global model is not buildable from public data at all.** Three measured numbers:

| Test | Model | Persistence (null) | Verdict |
|---|---|---|---|
| **Leave-one-station-out, Europe** (REPHY, 85 held-out stations, monthly) | **AUC 0.829** (median 0.845) | 0.728 | ✅ model wins on **74 of 85** stations, mean gain **+0.102** |
| **Cross-continent: train Europe → test North America** (chlorophyll, site-relative label) | AUC 0.683 | **0.710** | ❌ **loses to the null** |
| Within-site, **daily** (our case studies) | CA 0.899 · Tampa 0.941 | 0.824 (Tampa) | ✅ strong — but only where a daily sensor exists |

So: pooling stations **within** a monitoring programme generalizes (0.83 v 0.73). Carrying a model
across an ocean does not. And the reason is not the model — it is **cadence and depth**.

## 2. What each source actually gives (pulled, not assumed)

| Source | Region | Cadence (measured) | Content | Access | Status |
|---|---|---|---|---|---|
| **REPHY** (IFREMER) | France, Atlantic + Med | **median gap 14 days**; 167 stations have **10+ years** of monthly coverage; 26 stations ≥400 sampling events | species-level counts, **harmful indicator species** (19,569 events), chlorophyll a (38,480), T, S — 592 stations, 1987–2022 | SEANOE zip, open | ✅ **pulled** (1.16 M rows) |
| **WQP** (US national) | USA | **irregular grab samples** — Florida: 540,611 rows but **22,547 stations** ≈ 24 samples/station | chlorophyll a (CA 160,753 rows / 3,028 stations; TX 80,487 / 3,956) | REST csv, keyless | ✅ reachable — **wide but shallow** |
| **SCCOOS** | California | **daily**, 2013→ | pier chl + temp | ERDDAP | ✅ in repo (case study #1) |
| **FWC / FWRI** | Florida | near-daily in season | *K. brevis* **cell counts** | ArcGIS REST | ✅ in repo (case study #2) |
| **CalHABMAP** | California | weekly | species counts | portal | ✅ in repo |
| **OBIS** | global | one-off occurrences | *Pseudo-nitzschia* 348,651 · *Dinophysis* 179,982 · *Karenia* 68,388 · *Alexandrium* 50,177 | API | ✅ reachable — presence only, **no time series** |
| **HAEDAT** | global | events | 14,057 geolocated events, 1770→2026 | CSV | ✅ pulled |
| **EMODnet / SeaDataNet** | Europe | varies | chl/phytoplankton catalogues | portals | ⚠️ exists, not pulled |
| **IFOP** | Chile | reports/viewer | HAB map; national portal carries 24 IFOP datasets, **no HAB series found** | portal | ⚠️ unconfirmed |
| **OCIMS HAB** | South Africa | operational viewer | HAB app | web | ⚠️ host unreachable from here |
| **Namibia HAB-EWS** | Namibia | project | early-warning project | GitHub | ⚠️ repo not found |
| **open-meteo (ERA5)** | global | hourly→monthly | wind speed/direction | keyless API | ⚠️ **rate-limits hard (HTTP 429)** |

## 3. Why the cross-continent test is data-limited, not just model-limited

The US national portal looks enormous (540k chlorophyll rows in Florida alone) but is **shallow**:
~24 samples per station on average, so only **6 US stations** had the ≥60 months of continuous
coverage a monthly model needs. The cross-continent test therefore ran on **354 station-months**,
which is a weak test — but the direction is clear, and it matches the California result where
cross-site transfer with no local labels fell to 57.8% precision.

**Depth, not breadth, is the constraint.** Europe's REPHY is deep (35 years, continuous); the US
national portal is broad but sparse; the Gulf has neither.

## 4. The cadence wall — and one trap worth recording

- Daily series exist **only** where a dedicated sensor network exists: SCCOOS pier (daily, 13 y),
  NERRS (15-minute, ~30 US reserves), FWC (near-daily in season).
- Everything else is **fortnightly-to-monthly** at best (REPHY: median gap 14 days).
- A 7-day warning cannot be built from a 14-day series. **The daily signal exists only where
  someone installed a daily sensor** — which is exactly the intake-record requirement we sell.

⚠️ **Trap: REPHY dates are DD/MM/YYYY.** Parsed as MM/DD they silently swap day and month for
every day ≤12 and turn every day >12 into NaT. Our first pass dropped **685,791 rows (59%)** and
produced a "median 32-day gap, 0.8 samples/station/year, zero stations with ≥400 events" picture
that was simply wrong. Corrected: median gap **14 days**, **26 stations ≥400 events**, 218
stations with ≥60 station-months. Always parse with `dayfirst=True` (or an explicit format) and
assert that the day-token exceeds 12 somewhere in the column.

## 5. Wind — answered, and it is not the lever

Tested properly, on the same stations and the same folds, with CMEMS wind
(`cmems_obs-wind_glo_phy_my_l4_0.125deg_PT1H`, 10 m hourly, blended L4, reduced to monthly
means/maxes and direction components; two boxes covering the Thau/Sète Mediterranean and
Brittany Atlantic clusters, 2015–2022). Both arms restricted to the **same 14 stations** that
have ≥80% wind coverage, so the comparison differs only in the feature set:

| features | model AUC | persistence | beats null | gain over null |
|---|---|---|---|---|
| without wind | 0.771 (median 0.787) | 0.637 | 13/14 | +0.134 |
| **with wind** | 0.789 (median 0.784) | 0.637 | 13/14 | +0.152 |

**Paired delta: +0.018 AUC, 95% CI [−0.006, +0.041] — includes zero.** Wind helped on **8 of 14**
stations, i.e. a coin flip. So: **wind does not demonstrably add skill**, which is consistent with
this project's two earlier measurements — ERA5 winds *degraded* the California model, and wind was
tested and rejected in the Gulf work. Wind stays out of the feature set; it is context, not signal.

Method notes worth keeping: open-meteo's archive hard rate-limits bursts (HTTP 429 on every
request after ~170 calls, still blocked hours later) and silently degraded our first wind feature
set to 2% coverage — use CMEMS instead. And the two arms must run on the **same** stations: the
first version compared 27 stations without wind against 14 with it, which is not a comparison.

## 6. Where this leaves the idea

1. **Buildable now:** a **monthly cross-station risk screen** (Europe proven: AUC 0.829 v 0.728
   persistence, 74/85 stations). Useful for prioritising which plants to approach. Never an
   operational alert.
2. **Not buildable from public data:** a **daily global prediction model** — the cadence does not
   exist.
3. **Cross-continent pooling:** not demonstrated (0.683 v 0.710), and data-limited rather than
   model-limited.
4. **The product thesis is strengthened, not weakened:** the site's own record is what carries
   skill. That is precisely what we ask a plant for.

## 7. Reproduce

```bash
python3 data/scripts/global_monthly_transfer.py    # leave-one-station-out (Europe)
python3 data/scripts/cross_continent_transfer.py   # Europe -> North America
python3 data/scripts/prefetch_wind.py 20 3         # wind cache (rate-limited; run slowly)
python3 data/scripts/fetch_haedat_events.py        # global event record
```
REPHY source: `data/raw/global_sites/rephy.zip` (SEANOE 00361/47248, open licence).
