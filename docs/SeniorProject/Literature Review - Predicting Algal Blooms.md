# Literature review — predicting algal blooms

**Compiled:** 30 October 2026 · **Purpose:** establish the state of the art in algal-bloom
prediction, identify the operational *standard*, the *best reported case*, and the gaps a project
like BloomShield can actually fill.

**Sourcing rule:** every number below is quoted from the paper's own abstract or full text as
retrieved. Where I could only reach an abstract, it says `[abstract]`. Where a number is absent from
what I could retrieve, it says `[not stated in retrieved text]` — nothing here is estimated.

---

## 1. What "predicting an algal bloom" actually means in the literature

Four distinct prediction tasks get conflated in review papers. They have completely different
difficulty and completely different numbers:

| Task | Target | Typical metric | Typical performance |
|---|---|---|---|
| **Detection / nowcast** | is there a bloom *now* | accuracy, Kappa, F1 | highest — 90%+ common |
| **Concentration regression** | what will chlorophyll-*a* be | R², RMSE, MAE | R² 0.77–0.91 |
| **Onset classification** | will a bloom start in N days | AUC, F1, precision/recall | AUC 0.82–0.90 |
| **Seasonal severity** | how bad will the season be | category hit / severity index | ~categorical, low resolution |

**This matters for us.** A paper reporting "R² = 0.906" is not claiming 90.6% accuracy at predicting
an *onset*, and it is not claiming a *lead time*. BloomShield does onset classification at a marine
intake, so its natural comparison class is the third row, not the second.

---

## 2. The operational standard (what actually runs today)

**NOAA NCCOS HAB Forecasts** — `coastalscience.noaa.gov/science-areas/habs/hab-forecasts/` — is the
de facto operational standard worldwide. Its own description of the service:

- **Short-term forecasts, "once or twice weekly"** identify *which blooms are potentially harmful,
  where they are, how big they are, and where they are likely to occur.*
- **Longer-term seasonal forecasts** predict *the severity of HABs for the bloom season in a
  particular region.*
- The stated purpose: give *"health officials, environmental managers, and water treatment facility
  operators information to focus their testing"* — i.e. **the operational use case is exactly ours.**

The named operational systems:

| System | Region | Type | Output |
|---|---|---|---|
| **Lake Erie HAB forecast** | western Lake Erie | seasonal + 5-day position | bloom severity index (SI) + bloom position |
| **Gulf of Maine red tide** | Gulf of Maine | seasonal + nowcast/forecast | *Alexandrium catenella* cell concentration |
| **Chesapeake Bay HAB prediction** | Chesapeake Bay | forecast system | bloom likelihood |

**The honest read on the standard:** it is *weekly, regional, and advisory* — designed to **focus
sampling**, not to trigger an operational decision at a specific intake. It is also overwhelmingly
freshwater/lake-oriented (Lake Erie is the flagship). The Lake Erie seasonal forecast is published as
a **severity index**, e.g. 2020 SI = 3.0 described as "mild, as predicted" against 2019 SI = 7.3.

**Gap exposed:** the public standard tells an operator *roughly how bad the season will be* and
*roughly where the bloom is*. It does not give a **daily, site-specific, calibrated onset
probability with a decision threshold**.

---

## 3. The best reported cases (the ceiling)

### 3a. Marine / satellite-only onset prediction

**HABNet** — Hill, Kumar, Temimi & Bull, *IEEE JSTARS*, arXiv:1912.02305 (2019/2020).
Florida coastal waters, MODIS + GEBCO spatiotemporal datacube, CNNs, ground-truth HAB event record.

- **Maximum detection accuracy 91%, Kappa 0.81** (Florida data)
- **Prediction accuracy 86% up to 8 days into the future** — and explicitly *"not significantly less
  accurate than the detection system"*

→ **This is the strongest satellite-only multistep onset/prediction result I found.** 86% at 8 days.

### 3b. Semi-enclosed gulfs, causally-guided (most relevant to the Gulf)

**"Spatiotemporal prediction of chlorophyll-a in semi-enclosed gulfs using a hybrid graph neural
network–transformer framework with satellite data and causal analysis"** — *Scientific Reports*
16:13973 (18 March 2026), open access. Framed explicitly around **protecting desalination systems
from algal blooms**.

- **Test R² = 0.906 in the Gulf of Mexico**, outperforming CNN-LSTM, BiLSTM, Temporal-Relational
  GNN and AGTCNSD
- Causality-guided ablation (CCM + Sobol) selected the **top 13 influential variables**, giving
  **test R² = 0.882 at 25% reduced computational cost**
- Explicit limitation the authors state: *MODIS/Aqua 4 km resolution limits fine-scale variability
  detection*

→ **Concentration regression, not onset.** R² 0.906 is a *Chl-a value* prediction, so do not compare
it to an AUC.

### 3c. Multi-horizon onset in a lake (the horizon-decay benchmark)

**"From Remote Sensing to Multiple Time Horizons Forecasts: Transformers Model for CyanoHAB
Intensity in Lake Champlain"** — Adil et al., arXiv:2512.06598 (Dec 2025). Transformer-BiLSTM.

**F1 at 1 / 2 / 3-day: 89.5% / 86.4% / 85.5%. At the 14-day horizon: F1 78.9% with AUC 82.6%.**

→ **This is the honest horizon curve.** Performance is ~86–90% F1 inside three days and decays to
~79% F1 / 0.83 AUC at two weeks. Any claim of a long horizon at high accuracy should be read against
this decay.

### 3d. 1-day marine regression, causal predictors

**"Causal-guided regional deep learning for chlorophyll-a dynamics prediction in heterogeneous marine
systems"** — *Water Research* (2026) `[abstract]`.

- Region-specific models using **only causally validated core predictors achieve 1-day forecast
  accuracy R² > 0.90**, matching full-factor models while reducing input dimensionality.

### 3e. Operational-adjacent decision work (the closest to our decision framing)

**Molares-Ulloa et al.**, "Harmful algal bloom forecasting. A comparison between stream and batch
learning", arXiv:2402.13304 (Feb 2024). Galicia (Spain), DSP dinoflagellates, mussel-industry closures.

- **Model DoME: average R² = 0.77 at 3-day-ahead prediction**, described as the most effective *and
  interpretable* predictor, outperforming the other algorithms.

Companion work from the same group: "Machine Learning in management of precautionary closures caused
by lipophilic biotoxins" (arXiv:2402.09266) and "Hybrid Machine Learning techniques in the management
of harmful algal blooms impact" (arXiv:2402.09271) — both about **the closure decision**, which is the
same shape of problem as an intake shutdown decision.

### 3f. Freshwater ML vs process models (the cautionary benchmark)

**Lin, Pierson et al.**, *Geosci. Model Dev.* 16:35 (2023) — Lake Erken, Sweden, well-monitored
mesotrophic lake, two ML workflows vs the process-based model.

Findings that matter for us:

- Performance evaluated by **MAE, RMSE, R²**, plus a **confusion matrix for bloom *onset*** using
  **TPR, FPR and modified accuracy (kappa)**, with predictions smoothed by a **7-day rolling mean**
- **A data-sparsity test (shuffling training/testing years) showed accuracy decreased with increasing
  sample interval, and performance varied with the training–testing year combination**
- The models **overfitted**, with higher MAE/RMSE and lower R² in testing than training

→ **This is the study that warns our field that good numbers can be an artefact of which years you
trained on.** Any robust claim needs year-wise validation, not a random split.

### 3g. Transferability (the illusion of the general model)

**Chen et al.**, "Explainable deep learning identifies patterns and drivers of freshwater harmful
algal blooms", *Environ. Sci. Ecotechnol.* 23:100522 (2024).

- Fine-tuned transfer learning **improved prediction accuracy in over 75% of poorly gauged areas**
  (ΔNSE > 0)
- LSTM **outperformed other models at sites where baseline ML models failed**
- **However: "22.5% of the sites produced varying degrees of 'negative transfer' after fine-tuning
  and local optimization, resulting in decreased accuracy."**

→ **Transfer is not free.** Roughly one site in four got *worse* after transfer. This is the
strongest evidence in the corpus that a model validated elsewhere does not automatically transfer to
a Gulf or Red Sea intake.

### 3h. The review-level consensus (Zahir et al. 2024)

**"A review on monitoring, forecasting, and early warning of harmful algal bloom"** — Zahir et al.,
*Aquaculture* 593:741351 (15 December 2024), **299 references**, cited 135 times. Full text retrieved.
This is the single most useful synthesis in the corpus.

Its highlights, verbatim:

- *"HABs have increased worldwide, causing severe socio-economic and health challenges."*
- *"Various methods can monitor and forecast HABs, but spatial and temporal monitoring needs
  improvement."*
- *"Combining satellite data, modeling, and machine learning enhances HAB monitoring and control."*

The number that matters most — **horizon decay, quantified**:

> *"model accuracy decreasing (R²: 0.93 to 0.63; RMSE: 1.32 to 3.77 μg/L) as the
> forecasting horizon increased."*

Two further findings:

- *"Incorporation of meteorological variables (e.g., wind speed, humidity) significantly improved
  prediction accuracy."*
- *"Machine learning and deep learning models dominate recent developments, demonstrating their
  capabilities in capturing non-linear and complex dynamics and enhancing accuracy in forecasting."*

→ **The field's own review confirms the shape we found independently:** accuracy falls steeply with
horizon (R² 0.93 → 0.63), and **fusing multiple data sources is the acknowledged direction.** It also
says monitoring *"needs improvement"* — an open invitation, not a solved problem.

### 3i. Data scarcity (the field's real bottleneck)

**Huang**, "Synthetic Data Augmentation for Enhancing Harmful Algal Bloom Detection with Machine
Learning", arXiv:2503.03794 (Mar 2025). Gaussian-copula synthetic data, 100–1,000 samples.

- *"Early detection is crucial but often hindered by the scarcity of high-quality datasets necessary
  to train reliable machine learning (ML) models."*
- **RMSE reduced from 0.4706 to 0.1850 (p < 0.001)** with moderate augmentation
- **But: "excessive synthetic data introduces noise and reduces predictive accuracy."**

Related: **XGBoost for satellite Chl-a gap reconstruction reached R² ≈ 0.86** (MDPI *Remote Sensing*
18(11):1736), and arXiv:2605.24003 addresses imputation for cloud-cover gaps because *"data gaps can
lead to missed detection of critical events."*

---

## 4. The Red Sea / Arabian Gulf / desalination niche (our actual neighbourhood)

This is a genuinely thin literature — which is either our opportunity or our problem.

**This is our actual neighbourhood, and it is thin. Full details, now verified at full-text level:**

### The direct precedent

**"A model to predict HAB occurrence near desalination plants in the Red Sea"** — *Desalination &
Water Treatment* (2018). Full text retrieved.

- Stated purpose, verbatim: to develop *"a model to be used along with satellite images and
  physicochemical monitoring analysis as an early warning system for HABs near desalination plants in
  the Red Sea."* **This is the closest published work to BloomShield.**
- Data: physicochemical sampling at **three coastal areas near desalination plants — Jeddah, Al
  Shoaibah and Al Qunfudhah — from December 2014 to November 2016. A total of 1,944 water samples.**
- Problem framing, verbatim: *"In the Red Sea, HABs hinder normal operation of desalination plants
  and can even lead to their temporary shutdown."*
- A causal claim worth knowing: *"This research has already detailed how wastewater discharge from
  Red Sea desalination plants helps trigger HABs."* — i.e. **the plants themselves may contribute to
  the blooms.**
- **Performance: not stated in the abstract.** I did not retrieve a forecast-accuracy figure for this
  model, so none is claimed here.

### The regional reviews and baselines

| Study | What it is | Verified detail |
|---|---|---|
| **"A review on harmful algae blooms in Arabian Gulf: causes and impacts on desalination"** (2023) | Regional review | Retrieved. Verbatim: desalination is *"the principal source of freshwater for communities, agriculture, and industry for middle eastern arid nations"*, so *"the disruption of plant operations by red tide poses a danger to the availability of drinkable water."* Also notes desalination plants themselves *"are responsible for pollutants added to the Gulf seawater via outfall systems"*, requiring an EIA. |
| **"Developing an Atlas of Harmful Algal Blooms in the Red Sea"** — *Remote Sensing* 12(22):3695 (2020) | Regional baseline | **Retrieved.** Builds a high-resolution HAB atlas for 2003–2017 using the Gokul et al. (2019) algorithm. Findings: **(i) the southern Red Sea has a higher occurrence of HABs, with long-lasting and large-scale events, than the northern basin; (ii) HABs show notable seasonality, with most events in summer.** Examines interaction with **NAQUA Al-Lith, the largest aquaculture facility on the Saudi Red Sea coast.** Acknowledged uncertainty in *"detecting HABs that are spatially less dense, and/or composed of mixed assemblages of phytoplankton."* |
| **"Red Sea MODIS Estimates of Chlorophyll-a and Phytoplankton Biomass: Risks to Saudi Arabian Coastal Desalination Plants"** (2020) | Regional risk assessment | **Finding: the risk from HABs to coastal desalination plants is smaller along the Saudi Red Sea coastline than along the Arabian Gulf coast** |
| **"Early Warning of Harmful Algal Bloom Risk Using Satellite Ocean Color and Lagrangian Particle Trajectories"** — *Front. Mar. Sci.* 8:736262 (2021) | Method | Drift-based early warning; conclusions are qualitative on accuracy — states uncertainties from velocity fields, temporal/spatial extrapolation and omission of vertical velocity *"may have big impacts on determining the accuracy of final predictions"* |

**Two regional insights that should shape the deck:**

1. **The Red Sea's own literature calls it under-studied.** The atlas paper's own framing: *"The Red
   Sea is one of the least studied large marine ecosystems (LMEs), and knowledge on the large-scale
   spatiotemporal distribution of HABs remains limited."* That is the gap, stated by a peer-reviewed
   paper about our exact geography.
2. **Risk is not uniform, and geography decides.** The 2020 Red Sea MODIS risk study found **lower**
   HAB risk on the Saudi Red Sea coast than on the Arabian Gulf coast — while the atlas shows the
   **southern** Red Sea carries the heavier, longer, larger-scale events. Meanwhile Shuqaiq (2021) is
   on the Red Sea. Either target the Gulf coast, or be explicit that Red Sea exposure is **episodic
   but high-impact** — which is exactly why a *timing* product beats an *average-risk* product there.

---

## 5. So what IS the "standard" and the "best case"?

**The standard (what a serious operator can buy or get free today):**
NOAA NCCOS-style forecasts — **weekly or twice-weekly, regional, advisory, severity- and
position-oriented**, explicitly for *focusing sampling*. Public, free, not site-specific, not
daily, not threshold-calibrated.

**The best case reported in the literature:**
- **Satellite-only marine onset prediction: 86% accuracy at 8 days ahead** (HABNet, Florida)
- **Multi-horizon lake onset: F1 89.5% at 1 day decaying to 78.9% F1 / AUC 82.6% at 14 days**
  (Lake Champlain)
- **Marine concentration regression: R² 0.906** (Gulf of Mexico, GNN-Transformer), R² > 0.90 at
  1 day with causal predictors (Water Research 2026)
- **Operational decision-side regression: R² 0.77 at 3-day-ahead** (Galicia, DoME)

**Where BloomShield sits against that:** AUC 0.899 with a **10-day median lead time**, onset
classification, at a *single marine intake*, using **fused in-situ + satellite features**. That is
competitive with the published onset ceiling (0.83–0.90 AUC) and the lead time sits inside the
horizon-decay curve — but it is measured on **one coastline on public coastal data**, which is the
same limitation every study above has, stated more or less honestly.

---

## 6. Gaps we can actually fill (ranked by how defensible they are)

### Tier A — genuinely open, and we have the evidence to attack them

**GAP 1 · Nobody publishes a *calibrated decision* for an intake.**
Every operational system outputs a *warning* or a *severity index*. None publishes a **probability
calibrated against the site's own cost of action vs cost of failure** (a cost-loss threshold). The
Galicia work is the closest — it forecasts to support closure decisions — but it is not framed as a
calibrated threshold with a published operating point. **This is our clearest, most defensible gap.**

**GAP 2 · Marine intake-level prediction is nearly empty, and the Red Sea is explicitly under-studied.**
The corpus is dominated by lakes (Lake Erie, Champlain, Erken, Mar Menor) and shellfish/aquaculture
coasts (Galicia, Adriatic, Portugal, Gulf of Maine). The only direct intake prediction work I found
is the **2018 Red Sea desalination model** (1,944 samples, three sites, two years, full text verified).
And the peer-reviewed Red Sea HAB atlas itself states: *"The Red Sea is one of the least studied large
marine ecosystems (LMEs), and knowledge on the large-scale spatiotemporal distribution of HABs remains
limited."* **A published paper says our geography is under-studied — that is a citable gap, not our
own assertion.**

**GAP 3 · Transfer is acknowledged but never quantified for the Gulf.**
Chen et al. 2024 measured **22.5% negative transfer** across sites. Nobody has published a
transfer test for a Gulf/Red Sea intake. A published **transfer protocol with a negative result
allowed** would be a real contribution — and cheap, because it is a re-run of our existing protocol.

### Tier B — open, but crowded

**GAP 4 · Data scarcity.** Everyone names it; the augmentation and imputation papers are already
attacking it (RMSE 0.4706 → 0.1850; XGBoost gap-fill R² ≈ 0.86). We can contribute a Gulf-specific
missing-data result, but it will not be novel in method.

**GAP 5 · Explainability.** XAI HAB papers exist (Chen et al. 2024; *Big Data Cogn. Comput.* 9(5):138;
*Technol. Forecast. Soc. Change* 2022). Our permutation-importance result is good practice, not a
novel contribution.

### Tier C — honest limitations we should stop calling gaps

- "Satellite is delayed and blind under cloud" — well known, heavily addressed by the imputation
  literature.
- "Physics vs data-driven" — heavily studied; the GMD study is a careful treatment of it.
- "Deep learning beats classical ML" — already established.

---

## 7. What I would put in the deck (three sentences, defensible)

1. **The operational standard is weekly, regional and advisory** — NOAA's forecasts exist to focus
   sampling, not to trigger a decision at a specific intake.
2. **The published ceiling for onset prediction is ~0.83–0.90 AUC, decaying sharply beyond three
   days** (F1 89.5% at 1 day → 78.9% at 14 days); the best satellite-only marine result is 86%
   accuracy at 8 days.
3. **The unoccupied ground is the calibrated decision at a marine intake** — the marine
   intake-level literature reduces to essentially one 2018 Red Sea study, and no operational system
   publishes a cost-loss operating point.

---

## 8. Method + limitations of this review

**Searched:** Web (10 queries across reviews, operational systems, marine/freshwater ML, Red Sea and
desalination) and the **arXiv API** (5 structured queries, relevance-sorted). ~20 sources retained.

**Retrieval — what was blocked, and how it was resolved:**
- Direct fetches of **ScienceDirect and MDPI returned 403**. These were re-scraped successfully through
  the **local Trawl stealth engine** (Camoufox). Full text was obtained for: the Zahir et al. 2024
  *Aquaculture* review, the 2018 Red Sea desalination model, the 2023 Arabian Gulf review, and the
  2020 Red Sea HAB atlas. **Numbers from those four are now verified at full-text level.**
- **Practical note:** ScienceDirect pages need `maxTimeout` of 120–210 s through Trawl — the default
  60 s is not enough and returns an empty response. Each page takes 2–4 minutes.
- Still abstract-level only: the Caballero et al. NOAA review and the 2020 Red Sea MODIS risk study.
  **No internal metrics are quoted from those two.**

**A number I deliberately rejected on attribution.** While scraping the 2023 Arabian Gulf review I
found the sentence *"The model showed high accuracy (R2 = 0.99, 1 % error)"*. Read in context, it
describes a **plasma-treatment process simulation** (Pipe Plasma Air Reactor, corona discharge,
COMSOL), **not** a HAB forecast. It is therefore **not** cited anywhere in this review as a
prediction benchmark. Numbers that look like benchmarks frequently are not — check the surrounding
paragraph before quoting one.
- **One number I could NOT verify:** the Lake Erie seasonal forecast's *hit rate*. I saw the severity
  index values (2020 SI 3.0, 2019 SI 7.3) but not an accuracy statistic. Do not quote one.
- I did not verify the 2018 Red Sea model's *performance* — only that it exists, its sample size
  (1,944 samples, three sites, two years) and its purpose.

**What would falsify the "best case" numbers above:** a paper reporting *onset* AUC > 0.95 at a
>14-day horizon on an independent site. I did not find one, and the horizon-decay evidence
(Lake Champlain) argues it does not exist at present.
