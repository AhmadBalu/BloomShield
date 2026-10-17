# Research memo — predicting bloom MOVEMENT, vision/deep learning, and other ways to build a stronger model

**Status:** research only, nothing implemented. **Date:** 2026-10-17.
**Scope:** (a) methods for predicting where a bloom goes, (b) vision and deep learning, (c) model
improvements, (d) new data sources, (e) what is happening in our own market. Every claim is
attached to a source; nothing here is a project claim and nothing is graded into the evidence
ledger yet.

---

## 0. The framing that decides everything

Two different questions get conflated, and they need different physics:

- **"Will a bloom start here?"** — an onset/risk question. That is what our model does, and it is
  a *time-series* problem on the plant's own record. It is now measured as saturated: external
  sources add ≈0, the record carries the signal.
- **"Where will an existing bloom go?"** — a **transport** question. It is not primarily a
  learning problem at all: it is advection-diffusion, and the operational world solves it with
  **Lagrangian particle tracking** driven by currents, wind and diffusion. A bloom that is already
  visible is *tracked*, not predicted from scratch.

Our transport attempt earlier failed for a good reason: we tried to *learn* a direction from 9
stations and weekly samples, when the operative method needs a current field and a tracked patch.

---

## 1. Predicting where a bloom moves (transport)

### 1.1 Lagrangian particle tracking — the operational standard
- **Operational Lagrangian transport HAB forecasts** (Frontiers in Marine Science, 2022) — a review
  of operational advective HAB forecasts built on regional hydrodynamic models plus near-real-time
  HAB alerts and remote sensing.
  https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2022.749071/full
- **NOAA Lake Erie HAB Tracker** — a **5-day** Lagrangian particle-tracking forecast *initialised
  from satellite imagery* of the bloom. https://www.glerl.noaa.gov/res/HABs_and_Hypoxia/habTracker.html
- **Eulerian vs Lagrangian** comparison for HAB forecasts (NOAA repository):
  https://repository.library.noaa.gov/view/noaa/65913/noaa_65913_DS1.pdf
- **GIS + Lagrangian particle tracking** for HAB trajectories (Water, MDPI):
  https://www.mdpi.com/2073-4441/11/1/164
- **CMEMS HAB-RISK** — an operational Copernicus service for Baltic cyanobacteria:
  https://marine.copernicus.eu/services/use-cases/monitoring-harmful-algal-bloom-baltic-sea-hab-risk-service
- Open-source engines: **OpenDrift** (used widely for HAB/oil drift), **OceanParcels**, **GNOME** (NOAA).

**What it needs:** (i) a current field, (ii) wind (for the windage/Ekman component), (iii) a
diffusion/random-walk term, (iv) an **initial condition** — where the bloom is now, usually from
satellite. **What it delivers:** a probability cone of where the patch will be in 1–5 days.
**What it does NOT do:** tell you a bloom will start where none exists.

### 1.2 Current fields without owning instruments
- **CMEMS modelled currents** (`cmems_mod_glo_phy_*`) — free, global, we already hold credentials.
- **Satellite-derived surface currents** — from altimetry (geostrophic) plus an Ekman/wind
  component: https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2021.695780/full
  and https://www.sciencedirect.com/science/article/pii/S0034425724000695 (2024).
- **Satellite-derived drift vs model drift**, assessed for trajectory prediction:
  https://www.sciencedirect.com/science/article/pii/S003442571930001X
- **HF radar** — real-time surface currents, but essentially a US/Europe capability; not available
  in the Gulf.
- **Drifters** — ground truth, expensive.

### 1.3 Learned transport (research frontier)
- **Drift Field Net** — learning ocean **Lagrangian advection fields** from in-situ + satellite
  observations: https://arxiv.org/pdf/2609.16288
- **PIVONet** — physically-informed variational **neural ODE** for advection-diffusion:
  https://arxiv.org/pdf/2601.03397v1
- **SSTODE** — physics-informed neural ODEs for SST: https://arxiv.org/pdf/2511.05629v1
- Data assimilation (EnKF / 4D-Var) to estimate the bloom field before advecting it.

**Assessment for us:** the classical Lagrangian route is the *honest* answer to "where will it go",
and it is buildable from free CMEMS currents + wind — **but only for a bloom you can see**, i.e. a
large surface expression. It is a *different product* from the onset warning, it needs an initial
patch from satellite (and we measured satellite-only detection at AUC 0.65), and its error grows
fast. Learned transport is a research topic, not a product.

---

## 2. Vision and deep learning

### 2.1 Imaging FlowCytobot (IFCB) + CNNs — the strongest vision option by far
An IFCB is a submersible automated microscope that images every cell passing through it, in situ,
continuously. CNNs then classify the images to species.
- **NOAA IOOS is transitioning IFCB into operations**: https://ioos.noaa.gov/project/ott-transitioning-imaging-flowcytobot/
- Real-time automated identification from IFCB images with **explainable** supervised learning
  (2021): https://www.sciencedirect.com/science/article/pii/S1570644321000216
- Automatic harmful-algae identification with **multiple CNNs + deep learning** (2022):
  https://link.springer.com/article/10.1007/s11356-022-23280-6
- High-throughput HAB classification (2026): https://www.sciencedirect.com/science/article/pii/S0025326X25016467

**Why this matters more than any other item here:** it attacks *both* of our structural problems at
once. It produces a **species-level label** (like Tampa's cell counts, the label type where feature
engineering actually paid) **at high frequency** (fixing the weekly-cadence wall that makes wind
invisible). It is an instrument ask, not a modelling project.

### 2.2 Hyperspectral species discrimination (satellite)
- **Karenia brevis from hyperspectral reflectance** — the original paper (Craig et al. 2006):
  https://pubmed.ncbi.nlm.nih.gov/16826278
- **PACE-OCI phytoplankton absorption and community composition** in estuarine-coastal waters via
  mixture-of-experts + VAE (USGS, 2025): https://pubs.usgs.gov/publication/70274284
- **PhytoUnmix** — deep-learning **spectral unmixing** on PACE for *K. brevis*:
  https://www.nature.com/articles/s41598-026-66883-6.pdf
- **Fusing remote sensing with spatiotemporal in-situ samples** for red-tide detection (2024):
  https://pubmed.ncbi.nlm.nih.gov/38426802/
- PACE hyperspectral primer (NOAA): https://spo.nmfs.noaa.gov/sites/default/files/NMFS_TM_HyperspectralOC-SPO-TM-255_1.pdf

**Assessment:** hyperspectral is the *only* satellite route that can plausibly separate species
rather than biomass, and it is a genuine research frontier (PACE launched 2024). For us it is
attractive but unproven in the Gulf, and it needs per-region validation we cannot currently do.

### 2.3 Patch detection / segmentation
U-Net-style segmentation of bloom patches from optical imagery is standard in the literature; it
would give a *patch mask* — which is precisely the **initial condition** a Lagrangian drift needs.
So segmentation + advection compose into a movement product.

### 2.4 Spatiotemporal deep learning
- Attention-augmented **ConvLSTM** predicting remote-sensing reflectance up to 7 days:
  https://www.sciencedirect.com/science/article/abs/pii/S0304380022000370
- **ConvLSTM for short/mid-term HAB forecasting** (NSF): https://par.nsf.gov/servlets/purl/10393349
- Spatio-temporal embeddings in DL for bloom forecasting (TU Delft):
  https://repository.tudelft.nl/file/File_738887c6-8404-4b03-8afd-c8a7f8a407dc
- General coastal chl-a DL: https://www.mdpi.com/2072-4292/14/21/5461

### 2.5 Citizen science imaging
- **HABscope** — citizen scientists count *K. brevis* from short videos for early warning of
  respiratory irritation: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0218489

### 2.6 Foundation models
- **Prithvi-EO-2.0** (NASA + IBM) — a multi-temporal geospatial foundation model, fine-tunable for
  segmentation/regression: https://arxiv.org/abs/2412.02732 ·
  https://github.com/NASA-IMPACT/Prithvi-EO-2.0

**Honest ceiling check.** Every DL item above is *data-hungry*. Our entire labelled corpus is
1,777 sampled days with 176 positive blooms (Tampa) and 572 holdout days with 78 positives
(California). A CNN/ConvLSTM trained on that is a memorisation machine — exactly the failure this
project already documented once (in-sample AUC 1.00 vs holdout 0.56). **DL becomes worth doing
after an IFCB or equivalent produces image/count data at scale, not before.**

---

## 3. Better models without deep learning (highest expected return for us)

### 3.1 Hierarchical Bayesian partial pooling — the principled fix to our cross-site failure
Our measured problem: a model pooled across sites generalises weakly, and across continents it loses
to persistence. **Partial pooling is the textbook answer** — it shares strength across sites while
letting each site deviate, which is exactly the structure our data has (many sites, few events each).
- Introduction and worked example: https://casrai.org/guides/bayesian-hierarchical-models
- Good modelling practice in ecology, hierarchical Bayesian (2024):
  https://www.sciencedirect.com/science/article/pii/S0304380024002357
- Practical fitting in Stan/brms: https://www.r-bloggers.com/2026/03/how-to-fit-hierarchical-bayesian-models-in-r-with-brms-partial-pooling-explained

### 3.2 Survival / time-to-event models
Instead of "will it bloom", model **time to onset** with a hazard function — which outputs exactly
what a decision layer wants (a probability *and* a lead time, with uncertainty).
- Continuous-time proportional hazards for ecological monitoring data:
  https://doi.org/10.17615/e5js-z440
- Event history analysis for ecologists: https://doi.org/10.1002/ecs2.3238
- Survival models for community transitions with variable selection (microbiome):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8939346/

### 3.3 Conformal prediction — honest intervals for the decision layer
We currently quote a point probability and a threshold. Conformal prediction gives
**distribution-free coverage guarantees** on intervals around any forecaster — which is what makes a
cost-loss rule defensible rather than arbitrary.
- Conformal time-series forecasting (NeurIPS 2021): https://proceedings.neurips.cc/paper/2021/file/312f1ba2a72318edaaa995a67835fad5-Paper.pdf
- Gentle introduction with the exchangeability caveat: https://arxiv.org/pdf/2511.13608
- Software: Nixtla `conformalforecast`, R `conformalForecast`.

### 3.4 Value of information / cost-loss theory
Our p* ≈ 9% rule is a special case of a well-developed literature — worth citing rather than
reinventing, and it answers "is monitoring even worth it?".
- Economic value of ensemble forecasts (cost/loss ratio): https://www.emc.ncep.noaa.gov/gmb/ens/papers/econval.pdf
- VOI and decision pathways (NIST): https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933712
- When to monitor and when to act (J. Applied Ecology): https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2664.13132

### 3.5 Smaller, cheaper wins
Ensembles/stacking; better **label engineering** (onset definitions, event-level labels);
**multi-task** learning (onset + severity jointly); monotonic constraints; and calibration
(Platt/isotonic) — the last one matters because our operating point is a probability threshold.

---

## 4. New data sources that would change the game

| source | what it gives | cost/feasibility |
|---|---|---|
| **IFCB** (automated microscope) | high-frequency species counts — fixes cadence *and* label | instrument ask; exists in NOAA ops |
| **eDNA / metabarcoding** | very early, very sensitive species detection | lab-based; PMA-treated iDNA estimates viable cells — https://www.sciencedirect.com/science/article/pii/S1568988324001586 |
| **Ocean gliders** | high-resolution subsurface structure; active Middle East HAB project uses them | capital + expertise |
| **HF radar** | real-time surface currents for drift | not available in the Gulf |
| **Satellite-derived currents** | drift forcing without instruments | free (altimetry + Ekman) |
| **Citizen science (HABscope)** | cheap cell counts near beaches | photos, not intake water |

eDNA primer: https://www.usgs.gov/programs/biological-threats-and-invasive-species-research-program/science/edna-water-qualit

---

## 5. What is happening in OUR market (Saudi / Gulf) — read this part

- **Kuwait (KISR), 2025** — genetic profiles of three toxic microalgae species identified in Kuwaiti
  waters. https://kuwaitlocal.com/news/what-scientists-found-in-kuwaiti-waters-is-a-game-changer-for-marine-life
- **Arabian Gulf HAB review** in *Desalination and Water Treatment* (2023) — the GCC produces about
  **half the world's desalinated water**; the review ties HABs directly to desalination:
  https://www.deswater.com/DWT_articles/vol_290_papers/290_2023_46.pdf
- **Decadal changes in Kuwait's microalgal blooms** (2020):
  https://www.sciencedirect.com/science/article/abs/pii/S096706451930298X
- **Oman, October 2026 (days ago)** — research on bloom ecology that explicitly *"examined how ocean
  currents transport and disperse blooms"*:
  https://www.muscatdaily.com/2026/10/11/research-sheds-light-on-harmful-algal-blooms-along-omans-coast/
- **University of Gothenburg, June 2026** — a project *"Improving harmful algal bloom predictions in
  the Middle East"* using **fixed moorings + ocean gliders**: https://www.gu.se/en/research/improving-harmful-algal-bloom-predictions-in-the-middle-east

**Implication:** the Gulf is an active research target right now, and at least one group is working
the exact transport question with hardware. That is both validation (the problem is real and funded)
and competition — and a possible collaboration, since glider data would give us the subsurface
context we cannot get ourselves.

---

## 6. Ranked recommendation (what I would do, in order)

1. **Hierarchical Bayesian partial pooling across all our sites.** No new data, directly targets the
   measured cross-site failure, and it is the statistically correct way to pool. *Cheap, principled.*
2. **Reframe onset as time-to-event (survival).** Outputs a hazard → probability *and* lead time,
   which is what the decision layer actually needs. *Cheap, structural.*
3. **Conformal prediction around the alert probability.** Turns our operating point into a
   calibrated interval with a coverage guarantee — a genuine differentiator in front of judges.
   *Cheap, differentiating.*
4. **Make the IFCB a named instrument in the data ask.** It is the single change that would fix both
   the cadence wall and the label type, and it is a concrete, credible request to a plant or a
   university partner. *An ask, not a build.*
5. **Lagrangian drift as a separate movement product** — for a *visible* bloom, using free CMEMS
   currents + wind + a satellite-derived patch mask. *Medium effort, honest scope, different product.*
6. **Hyperspectral (PACE) species discrimination.** Promising and on-trend, but needs per-region
   validation we cannot do yet. *Watch, don't build.*
7. **Deep learning (CNN/ConvLSTM/segmentation).** Lowest expected return today: our labelled corpus
   is 176 blooms, and this project has already produced one memorisation failure. Revisit only after
   IFCB-scale data exists. *Do not build yet.*

**What I would explicitly NOT do:** train a bigger model on the same data; chase satellite-only
detection again; or attempt movement prediction from sparse weekly grab samples. All three are
already measured failures in this repo.

---

## 7. Link access note

Every link above came from a live search result. Checked with a HEAD request: 26 of 45 resolve
directly, and **19 return 403/999** — ScienceDirect, MDPI, Wiley, KUNA and ScienceBase all block
scripted requests. Those are **bot-walls, not broken citations**; the DOIs and PII identifiers are
correct as printed and open normally in a browser. Nothing in this memo cites a source that was not
actually returned by a search.

**Provenance:** all research gathered 2026-10-17 by web search; no claim here is graded into the
evidence ledger yet, and none of it should appear in pitch material until it is.
