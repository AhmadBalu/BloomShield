# Case Study #2: Tampa Bay, Florida — the first case with a REAL bloom label

*The second desalination plant, and the first time our label is the harmful organism itself —
**Karenia brevis cell counts**, not a chlorophyll percentile standing in for one. This is the
case that answers the question a technical judge should ask: "your California label is a proxy —
does the method still work when the label is the actual alga?"*

---

## 1. Why Tampa Bay

California gave us 13 years of free daily data, but its label is *derived*: "chl above this
site's seasonal 90th percentile". That is a defensible proxy, and it is not the organism.
Florida publishes the organism.

- **Tampa Bay Seawater Desalination Plant** — Apollo Beach, FL, co-located with TECO's **Big Bend
  Power Station**; the plant takes up to **50 MGD** of seawater through the power station's
  cooling-water canal, on the eastern shore of Tampa Bay. Nameplate **25 MGD** of drinking water —
  deliberately a *smaller* plant than our California site (Carlsbad, ~50 MGD), so the two case
  studies do not share a scale artifact.
- The operator itself names the desalination plant as the facility red tide can affect
  (*"The only facility that could be affected by red tide is the desalination plant, located in
  Apollo Beach"* — Tampa Bay Water).
- Florida's bloom ecology is the **same genus we care about in the Gulf**: *Karenia brevis* is a
  dinoflagellate, as are *Noctiluca scintillans* (the Arabian Sea blooms that clog intakes) and
  the Gulf's *Cochlodinium / Margalefidinium polykrikoides*.
- **The label is a cell count.** A day either had ≥100,000 *K. brevis* cells per litre or it did not.

## 2. The data (free, keyless, reproducible)

| Source | What | Period | Role |
|---|---|---|---|
| **FWC / FWRI HAB sampling** — `gis.myfwc.com`, open ArcGIS REST (**no key**) | *K. brevis* **cell counts per litre**, per station, per day, with lat/lon | 2015-01-05 → 2026-09-30 | **the label** |
| Copernicus CMEMS `oc_glo_bgc-plankton_my_l3-multi-4km_P1D` | 4 km daily chl **+ phytoplankton functional types (DINO/DIATO/HAPTO/…)** | 2015 → 2026 | satellite context |
| Copernicus CMEMS `mod_glo_bgc_my_0.25deg_P1D` | gap-free modelled chl + nutrients | 2015 → 2026-08 | cloud-free context |
| Copernicus CMEMS `mod_glo_phy_my_0.083deg_P1D` | SST, salinity, currents, MLD | 2015 → 2026 | physics |

Pulled by `data/scripts/fetch_tampa_hab_events.py` + `data/scripts/fetch_tampa_cmems.sh`;
label series built by `data/scripts/build_tampa_label.py`; model by
`data/scripts/tampa_case_study_model.py`.

**What we pulled: 12,725 *K. brevis* samples** (all samples at the stations are *K. brevis* —
these services are species-specific), of which **11,573 lie within 40 km** of the Apollo Beach
intake. Date range 2015-01-05 → 2026-09-30, **every year covered**.

⚠️ **A trap worth recording:** the ArcGIS layer reports ~9,559 rows in the bay box but the query
API caps at 2,000 per request and its offset paging silently under-returns — the first pull
"found" a **2018–2023 gap** that does not exist. Pulling **year by year with
`SAMPLE_DATE >= DATE 'YYYY-01-01'`** recovered it (2018 alone: 936 samples). Never trust a single
offset-paged pull of a long environmental series.

## 3. The label, measured

| | |
|---|---|
| Sampled days within 40 km | **1,777** (11.7 years) |
| **Bloom days** (≥ 100,000 cells/L, Florida's "high" category) | **176** (9.9% of sampled days) |
| Peak count | **36,002,150 cells/L** (2022) |
| Bloom-free years | 2019, 2020 (peak 8,667 and 667 cells/L) |
| Bloom days by month | Jan 34 · **Dec 29** · Nov 24 · Oct 21 · Jul 16 · Jun 13 · Mar 11 · Feb 11 · Sep 11 · Aug 4 · Apr 1 · May 1 |

**The season is the opposite of California's.** Tampa Bay blooms concentrate in **October–March**
(autumn/winter *K. brevis*, the classic Florida pattern) with a secondary summer bump; the
California site peaks in spring/summer. Two sites, two different seasonal mechanisms, one method.

**Honest limitation #1 — sampling is discrete, not daily.** These are grab samples (median gap
between samples is days, sometimes weeks), so the label is a *sampled-day* label, not a continuous
daily state. Every metric below is computed on sampled days only.

**Honest limitation #2 — the network is not the intake.** Stations within **5 km** of the plant
exist (TECO discharge canal 0.4 km, Apollo Beach Preserve 0.7–1.5 km) but carry only ~62 samples
in total. The usable density is in the **bay network** (FWRI Bayboro Harbor, Mullet Key, Skyway
Pier, Fletcher Point, High Point, Big Island) at 10–40 km. So this tests "the method works where
the label exists", not "we watch the intake".

## 4. The result — including the null

Protocol is the California protocol so the two are comparable: **strict time holdout** (train ≤
2022-12-31, test 2023-01-01 → 2026-09-30 = **616 sampled days, 29 bloom days, 4.7% base rate**);
every threshold chosen on train only; satellite features lagged ≥1 day; **persistence baseline
computed on the same holdout rows**, because that is the number that matters.

| Model | AUC (95% CI) | PR-AUC | Precision / Recall @ train-matched point |
|---|---|---|---|
| **Persistence** (yesterday's count) — the null | 0.824 [0.734, 0.904] | 0.288 | — |
| **In-situ history only** (5 features) | **0.941** [0.904, 0.973] | 0.450 | 45.2% / 48.3% |
| **+ satellite chl, DINO, DIATO, SST** | **0.959** [0.932, 0.977] | 0.466 | 48.6% / 58.6% |

Paired bootstrap on the holdout:

- **ΔAUC (in-situ − persistence) = +0.117, 95% CI [+0.041, +0.201] → excludes zero.** The model
  beats the null on a real, species-level label at a **second plant in a second sea**.
- **ΔAUC (satellite add-on) = +0.017, 95% CI [−0.003, +0.044] → includes zero.** The satellite
  contributes **no reliable skill**, exactly as it did in California (where merging it cost
  0.899→0.880). Its role stays context, tracking and display.

## 5. What this case proves — and does not

**Proves:** the method is not an artifact of one proxy label or one coast. On **Florida's own
cell counts** at a **different desalination plant**, with a comparable protocol, the in-situ
signal beats persistence with a confidence interval that excludes zero. The *seasonal mechanism*
is different from California's and the method does not care.

**Does not prove:**
- **Precision comparable to California.** Here it is ~45–49% at a matched point versus **73.9%**
  in California. Two measured reasons: the bloom is **rarer** in this holdout (4.7% vs 13.6% of
  days) and the label is a **harder, physical** threshold (a real cell count) rather than a
  percentile of the same series used as features.
- **Daily resolution.** The label exists only on sampled days. This cannot support a
  "tomorrow it blooms" claim; it supports a risk-tier claim on the days you have data.
- **Anything about the intake itself.** The density is 10–40 km out in the bay.
- **Saudi performance** — unchanged: Saudi coastal stations publish nothing, which is why the
  intake record is the load-bearing requirement (`CASE_STUDY_SAUDI_GULF.md`).

## 6. Why this case matters for the pitch

It converts our strongest internal criticism into our strongest evidence line. We no longer have
to argue that a chlorophyll percentile is a fair stand-in for a bloom — we now hold **two plants,
two seas, two label definitions**, and in the harder one the method still beats the null with a
CI excluding zero while the satellite contribution is honestly reported as null.

> *On Florida's own Karenia brevis cell counts — a real bloom label, not a proxy — at a second
> desalination plant, the in-situ model beat persistence with a confidence interval excluding
> zero (AUC 0.941 vs 0.824, ΔAUC [+0.041, +0.201]); the satellite added nothing reliable
> ([−0.003, +0.044]); and precision at a matched operating point fell to ~48%, which we report
> rather than hide.*
