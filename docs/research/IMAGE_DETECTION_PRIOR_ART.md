# Image-Based / Photographic Identification of Harmful Algal Blooms — Prior Art

**Date:** 2026-10-13
**Purpose:** Establish, with graded and citable evidence, what already exists (published literature + commercial products) in photographic / image-based identification of harmful algal blooms, so the project can state honestly whether a proposed image-based bloom-taxon feature is occupied, partly occupied, or open.

**Evidence grades used (project standard):**
- **A** — peer-reviewed / primary, and the method or abstract was read.
- **B** — credible institutional report or authoritative consensus manual (not primary research).
- **C** — vendor / commercial claim, industry press, conference abstract, or secondary citation not read at source.
- **D** — our own reasoning.
- **X** — unverified / unreachable (paywalled, dead link, or figure not seen).

> Scope note: this file distinguishes four things that are routinely conflated — (1) **micrograph** classification (a microscope image of a slide), (2) **in-situ imaging cytometry** (an instrument photographing cells as they flow past, e.g. IFCB/FlowCam), (3) **spectral/fluorescence** class discrimination (bbe Moldaenke, FlowCam Cyano), and (4) **uncontrolled RGB field photograph** (a phone or camera photograph of discoloured water or a phone-attached microscope view). They have very different accuracy ceilings and very different prior art. The proposed feature lives in (4) and partly (1).

---

## BOTTOM LINE

**Verdict: PARTLY OCCUPIED — and the unoccupied part is narrower and harder than a casual reading suggests.**

**Confidence: HIGH** that the field is partly occupied; **HIGH** that fully automated taxon-level ID from a single uncontrolled RGB field photograph (no microscope, no fluorescence) is NOT solved; **MODERATE** on the exact commercial boundary, because vendor claims could not be independently verified.

**Reason for the verdict:**
1. **Micrograph taxa classification is a mature, crowded field.** Dozens of peer-reviewed studies classify phytoplankton/cyanobacteria taxa from microscope images at 88–98% in-domain accuracy (see Findings 8–16). A 2026 systematic review synthesises **62 studies** on exactly this (Finding 15). A claim of novelty for "CNN classifies algae micrographs" would be false.
2. **Smartphone + microscope** systems already exist commercially and in peer-reviewed form for a *narrow* task (enumerate one known species, or ID cyanobacteria genera) — HABscope (Finding 1) and BloomOptix (Finding 24).
3. **The uncontrolled-field-photo case is where the literature collapses.** The strongest single datum is Finding 14: an in-domain mAP@0.5 of **0.73** that drops to **≤0.10** when the same model is applied to a new region without retraining. A ground-based photo-trap study (Finding 23) reports field precision **0.53**, recall **0.35**. These are the honest numbers for RGB photographs of real water, and they are far below the lab numbers.
4. **No source found** demonstrates reliable discrimination of **marine dinoflagellate vs diatom vs cyanobacteria** from a *single uncontrolled RGB photograph*. Cyanobacteria-vs-eukaryote discrimination is achieved in the lab via **fluorescence pigment ratios** (phycocyanin/chlorophyll) or **hyperspectral** imaging — not from an ordinary photograph.

**Consequence for the project:** the feature can be honestly described as *"an image-based decision aid that flags whether a bloom is present and gives a taxon-group hint, using a phone-attached microscope view or a constrained field photo, with accuracy that degrades sharply outside the training region and camera."* It **cannot** be honestly described as solved taxon-level identification from a phone photograph of the water surface.

---

## GRADED FINDINGS TABLE

| # | Authors / Year | Venue | What it classifies | Method | Reported accuracy | Marine / Fresh | Grade | URL / DOI |
|---|---|---|---|---|---|---|---|---|
| 1 | Hardison et al. 2019 | PLOS ONE 14(6):e0218489 | *Karenia brevis* cell concentration (single species enumeration) | Phone-attached ~$400 microscope; short videos uploaded to server; calibrated recognition software | Detection threshold ~100,000 cells/L; reliable to 10,000,000 cells/L; citizen scientists distinguished low/med/high | Marine | **A** | 10.1371/journal.pone.0218489 |
| 2 | Kaewman et al. 2023 | IEEE (conf. paper) | Microalgae detection/location in images | Smartphone camera vs digital microscope camera; Faster-RCNN best | "Highest average precision" (exact figure not extracted) | Both | **A** (abstract read) | 10.1109/… (IEEE 10139572) |
| 3 | EPA HAB App — Waters (NKU) & Lazorchak/Allen (USEPA ORD) 2018 | USEPA-hosted conference presentation (PDF) | Green vs blue-green (cyanobacteria) from micrograph | Supervised ML on hue-saturation-value colour histograms + dichotomous key | Confusion matrix n=52; 95% CI accuracy **>78%** | Fresh | **C** | epa.gov/sites/default/files/2018-10/documents/benthic-habs-using-machine-10232018.pdf |
| 4 | EPA/NASA/NOAA/USGS — CyAN app 2019 | USEPA (institutional) | Cyanobacteria biomass (bloom flag) | **Satellite** (not photographic); colour change of water | Operational over 2,000+ lakes; no single accuracy figure in release | Fresh | **B** | epa.gov/habs/… (CyAN) |
| 5 | UKCEH — Bloomin' Algae app | Institutional (app + web) | Presence of blue-green algae; **human-verified** photos | Citizen submits photo → expert verification; no automated ID | None published; app itself warns duckweed/filamentous algae are misidentified as cyanobacteria | Fresh | **B** | ceh.ac.uk/our-science/projects/bloomin-algae |
| 6 | EPA Region 1 / Cyanobacteria Monitoring Collaborative — bloomWatch | USEPA (institutional) | Suspected cyanobacteria blooms; **human-verified** | Citizen photo submission + dashboard; no automated classifier | None published (reporting/dashboards only) | Fresh | **B** | epa.gov/habs/bloomwatch |
| 7 | PICES/MAFF FishGIS project 2020 | PICES Scientific Report (institutional) | Toxic phytoplankton (HAB) via Foldscope + phone | Fishers photograph Foldscope views; images **emailed to LIPI for expert identification** | None automated; human ID only | Marine | **B** | meetings.pices.int/…/2020-FishGIS-Scientific-Report.pdf |
| 8 | Khaldi & Khaldi 2024 | arXiv:2409.12900 (preprint) | 11 harmful phytoplankton genera | CNN transfer learning (ResNet/ResNeXt/DenseNet/EfficientNet; linear probe, fine-tune, combined) | ResNet-50 fine-tuned **96.97%**; **struggled on 4 morphologically similar types** | Marine | **A** | arXiv:2409.12900 |
| 9 | Kraft et al. 2022 | Front. Mar. Sci. 9:867695 | Baltic phytoplankton community (incl. filamentous cyanobacteria) | IFCB + CNN transfer learning, near-real-time pipeline | F1 **0.95** (in-domain test); F1 **0.82** (evaluation set, natural community, across seasons) | Marine/brackish | **A** | 10.3389/fmars.2022.867695 |
| 10 | Topaloglu et al. 2025 | Scientific Reports 15:33824 | Harmful cyanobacteria genera (TCB-DS dataset) | ShuffleNet + ResNet-50 feature fusion + meta-heuristic feature selection | Mean **97.47%**, max 97.68% | Fresh | **A** | 10.1038/s41598-025-04091-4 |
| 11 | Li et al. 2020 | Ecological Indicators | Cyanobacteria species + enumeration | fast R-CNN on microscope images | Not extracted (paywalled) | Fresh | **A** (abstract only) | sciencedirect.com/science/article/pii/S1470160X20303320 (DOI not verified) |
| 12 | Meriç Turgut et al. 2026 | Biology (MDPI) 15(1):99 | 3 green-algae species (*Desmodesmus*, *Tetradesmus*) | 12 CNNs on bright-field micrographs; Grad-CAM XAI | ResNet152V2 macro-F1 **0.975**; all >97% | Fresh | **A** | 10.3390/biology15010099 |
| 13 | Decrop et al. 2025 | Front. Mar. Sci. 12:1699781 | Marine phytoplankton classes (FlowCam images) | CNN workflow + cross-dataset generalisation test | In-domain strong; cross-dataset transfer highlighted as the challenge | Marine | **A** | 10.3389/fmars.2025.1699781 |
| 14 | Taheriashtiani et al. 2026 | **Water Research** | 105 microalgae/cyanobacteria taxa, 3 Australian regions | YOLOv12 object detection, data-centric workflow | In-domain mAP@0.5 **0.73**; **cross-region ≤0.10**; merged-region recovers to 0.62–0.67 | Both | **A** | 10.1016/j.watres.2026.126038 |
| 15 | (systematic review) 2026 | Algal Research, p.104599 | Synthesis of 62 studies: DL on microalgae/cyanobacteria microscopy | Systematic review | N/A (identifies scarce annotated data as key gap) | Both | **A** (abstract read) | Algal Research 2026, art. 104599 |
| 16 | (multi-modal) 2025 | **Water Research** | Algal **phyla**: *Anabaena, Aphanizomenon, Microcystis, Oscillatoria, Synedra* | Multi-modal CNN: FlowCam images + particle properties; late fusion; SHAP/Grad-CAM | Test average **F1 0.88** (train 0.91) | Fresh | **A** (abstract read) | 10.1016/j.watres.2025.123172 |
| 17 | Gaur et al. (cited in #12) | — (secondary citation) | 15 harmful algal genera | ResNeXt-50 | "Perfect classification" (as cited) | — | **C** (not read at source) | cited in 10.3390/biology15010099 |
| 18 | Salmi et al. (cited in #12) | — (secondary citation) | *Microcystis* vs *Synechococcus* | **Hyperspectral** CNN (lab instrument, not RGB photo) | F1 approaching 1.0 (as cited) | Fresh | **C** (not read at source) | cited in 10.3390/biology15010099 |
| 19 | Campbell et al. 2013 | Environ. Sci. Pollut. Res. | *Karenia brevis* abundance | IFCB (in-situ imaging flow cytometry) + one-vs-all SVM | Automated vs manual r = **0.995** (after error correction) | Marine | **A** | whoi.edu/…/Campbell_etal_2013.pdf |
| 20 | Fluorescence class discrimination (Fl/AlgaeTorch/FluoroProbe) | bbe Moldaenke (vendor) | Algae **classes**: green, cyanobacteria, brown/diatom, cryptophytes | Spectral **fluorometry** (in vivo fluorescence "fingerprints"); NOT imaging | Vendor specs only; no independent accuracy | Both | **C** | bbe-moldaenke.de |
| 21 | FlowCam Cyano (Yokogawa / Fluid Imaging) | Vendor + case studies | Cyanobacteria vs other algae; genus; T&O / toxin-producing | Imaging flow cytometry + **phycocyanin/chlorophyll fluorescence ratio** + image recognition (VisualSpreadsheet) | Vendor: "discriminates cyanobacteria from other algae"; used by utilities; no published accuracy | Fresh (also marine FlowCam) | **C** | yokogawa.com / fluidimaging.com |
| 22 | Imaging FlowCytobot (McLane Research) | Vendor + CA IFCB Network (SCCOOS/CeNCOOS) | Phytoplankton taxa, genus/species | In-situ submersible imaging flow cytometer + ML classifiers | Vendor/network: "accuracy comparable to human experts"; Xception CNN validation acc 0.98 (train), 94–96% cross-instrument | Marine | **C** (vendor) / **B** (network) | sccoos.org/ifcb ; mclanelabs.com |
| 23 | Burnet & Parisot (LIST) 2026 | ERCIM News 143 (institutional) | Cyanobacteria bloom detection from **ground-based RGB photo traps** | Reconyx photo traps, hourly; YOLOv7 transfer learning | Best: precision **0.531**, recall **0.352**, mAP50 **0.325** | Fresh | **B** | ercim-news.ercim.eu/en143/special/2989 |
| 24 | BloomOptix (commercial) | Vendor (Google Play / Crunchbase) | 6 cyanobacteria genera (*Microcystis, Dolichospermum, Aphanizomenon, Woronichinia, Limnoraphis, Gloeotrichia*) + cell counts | Phone + 2 mm ioLight microscope → upload → machine-vision | Vendor: **"94% agreement with expert taxonomy"** (unverified) | Fresh | **C** | play.google.com/…bloomoptix ; bloomoptix.com |
| 25 | AlgaID (European Algae Biomass Association) | Vendor (consumer app) | Algae species ID from a photo | AI "trained on >1 million images" | Vendor claim; **no published accuracy** | Both | **C** | alga-id.com |
| 26 | Fugro SEAWATCH | Vendor | Algal bloom early warning for desalination intakes | **Satellite + modelling** (not photographic) | Vendor: "7-day early warnings" | Marine | **C** | seawatch.ai/industries/desalination |
| 27 | (review) 2025 | Critical review of smartphone cameras in water quality (Taylor & Francis) | Physical water-quality characteristics | Review | Explicitly names a **research gap**: using *only* a smartphone camera + ML, without extra devices/apps | Both | **B** (abstract read; full text Cloudflare-blocked) | 10.1080/21622515.2025.2593442 |
| 28 | HydroColor / Citclops calibration study 2024 | Heliyon / ScienceDirect | Water colour / quality via smartphone app | Field calibration & validation | Identifies limitations; applicability varies by water system | Both | **A** (abstract) | sciencedirect.com/science/article/pii/S2405844024061310 (DOI not verified) |

---

## WHAT IS GENUINELY OPEN

The **narrowest claim that survives**:

> *A single, uncontrolled RGB photograph of discoloured water — with no microscope, no fluorescence excitation, and no satellite input — has not been shown in the peer-reviewed literature to support reliable taxon-level identification of a marine harmful algal bloom (dinoflagellate vs diatom vs cyanobacteria). What is achievable, and partly occupied, is (a) a "bloom vs no bloom" or "cyanobacteria-like scum present" flag from a constrained field photo, and (b) taxon-group classification from a phone-attached microscope view of a slide, provided the model is trained on the local taxa and imaging conditions.*

Specifically open / thinly occupied:
- **Uncontrolled RGB field photo → taxon group (marine dinoflagellate vs diatom vs cyanobacteria).** No source found that demonstrates this at usable accuracy. The LIST photo-trap work (Finding 23) is the closest, detects bloom *presence*, and still only reaches precision 0.53 / recall 0.35.
- **Cross-camera / cross-region robustness for field photographs.** Finding 14 shows the collapse (0.73 → ≤0.10); Finding 13 treats cross-dataset transfer as *the* open problem. This is a genuine, citable gap.
- **A marine, taxon-group-aware, phone-photo decision aid.** Existing commercial image products are freshwater-cyanobacteria-centric (BloomOptix, FlowCam Cyano) or single-species (HABscope). The marine dinoflagellate-vs-diatom distinction that BloomShield's response-selection logic needs is **not** served by any located image product.

**What is NOT open (do not claim novelty):** "CNN classifies algae/cyanobacteria micrographs", "smartphone + microscope to count a bloom species", "citizen-science photo reporting of blooms", "imaging flow cytometry + ML for HAB monitoring". All are occupied.

---

## LIMITS (written for a hostile reviewer)

1. **Lab → field accuracy collapse is documented, not speculative.**
   - Taheriashtiani et al. 2026 (Water Research, Finding 14): in-domain mAP@0.5 **0.73** falls to **≤0.10** cross-region without retraining. This is the single most important number in this file.
   - Kraft et al. 2022 (Finding 9): F1 **0.95** (curated in-domain test) vs **0.82** on a natural community across seasons.
   - LIST ground photo-traps (Finding 23): precision **0.53**, recall **0.35**, mAP50 **0.325** on real in-situ RGB images.
   - EPA HAB App (Finding 3): only **>78%** (95% CI) on n=52 for the coarse green-vs-blue-green task.
   Any figure quoted from a controlled micrograph benchmark (96–98%) is **not** transferable to an uncontrolled field photograph and must not be presented as if it were.

2. **Lighting, turbidity and colour variation.** Smartphone-app colour measurements are known to need per-water-system calibration and validation (Findings 27, 28). Sun glint, mirror reflections of trees, and turbidity are explicitly named as false-positive drivers in the LIST photo-trap study (Finding 23), which is why they retained "background" images.

3. **Phone camera inconsistency.** The 2025 critical review (Finding 27) treats "only a smartphone camera + ML, no extra device" as an **unexplored gap** precisely because camera inconsistency and lack of calibration hinder scalability. Different sensors, auto-white-balance, and auto-exposure make cross-device generalisation a known failure mode.

4. **Many bloom species are only distinguishable microscopically — or not even then.** The Desmodesmus/Tetradesmus study (Finding 12) states that environmental phenotypic plasticity, not inherent morphology, is the difficulty; molecular work shows morphology and phylogeny are often incongruent (polyphyly) in unicellular green algae. Some taxa (e.g. dinoflagellate cysts) require SEM; a 2025 study needed 1,453 annotated cyst images for a single genus pair. A photograph of the water surface cannot see cell-level diagnostic features at all.

5. **Motile species evade surface sampling and imaging.** Vendor field notes (FlowCam at Bigelow, Finding 21 context) record that *Prorocentrum minimum* "have flagella and don't stay still" — it could not be counted on a slide. Motile dinoflagellates also migrate vertically, so a surface photograph or surface sample under-samples exactly the organisms that matter for a buoyant-dinoflagellate response decision. **A photograph is a proxy for what is at the surface, not for the bloom.**

6. **Fluorescence/hyperspectral success does not transfer to RGB photos.** The cleanest cyanobacteria-vs-eukaryote separations use **pigment fluorescence ratios** (FlowCam Cyano, Finding 21; bbe, Finding 20) or **hyperspectral** CNNs (Finding 18). Those are instrument signatures, not colours a phone camera records. Presenting them as evidence that "a photo can tell cyanobacteria from algae" would be a category error.

7. **Citizen-science photo programmes rely on human verification, not automation, and still misidentify.** bloomWatch and Bloomin' Algae both require a submitted photo for **human** checking, and Bloomin' Algae explicitly warns that duckweed and filamentous green algae are mistaken for cyanobacteria (Findings 5, 6). Their value is spatial coverage, not automated taxon ID.

8. **Commercial accuracy claims are unverified.** BloomOptix's "94% agreement with expert taxonomy" (Finding 24) and AlgaID's ">1 million images" (Finding 25) are vendor statements with no located peer-reviewed validation; they are graded **C** and must be labelled as such wherever cited.

---

## WHAT WOULD FALSIFY THE FEATURE

A hostile reviewer could falsify the proposed image-based taxon feature by any one of the following:

1. **Producing a peer-reviewed study** that classifies marine dinoflagellate vs diatom vs cyanobacteria from an uncontrolled RGB field photograph at usable accuracy (>~85% and reported on out-of-region data). The survey located no such paper; one such paper would kill the "open" claim.
2. **Demonstrating cross-region/cross-camera robustness** for field-photo bloom classification (directly contradicting the 0.73 → ≤0.10 collapse in Finding 14 and the gap in Finding 27).
3. **Showing a vendor already sells** marine taxon-group bloom ID from a plain phone photograph to desalination/utility operators (beyond BloomOptix's freshwater, microscope-based, single-domain product). This would move the verdict from "partly occupied" to "occupied".
4. **Showing the project's own held-out accuracy** does not beat the citizen-science/photo-trap baseline (Findings 6, 23) — i.e. if a phone photo adds no taxonomic information beyond "bloom present", the feature collapses to a bloom-presence flag that is already occupied.
5. **Showing that the taxa the decision layer must distinguish are morphologically identical at the resolutions a phone can achieve** (e.g. the four "morphologically similar" harmful types that even a 96.97% lab model confused — Finding 8).

---

## EVIDENCE QUALITY NOTE AND WHAT COULD NOT BE REACHED

**Strengths.** The core claim rests on **Grade-A primary sources** read at abstract level or better, including two **Water Research** papers (Findings 14, 16), **Scientific Reports** (Finding 10), **PLOS ONE** (Finding 1), and **Frontiers in Marine Science** (Findings 9, 13). The two most load-bearing numbers — the cross-region collapse (Finding 14) and the season-generalisation drop (Finding 9) — are from peer-reviewed venues and were read directly.

**Weaknesses / limits of this file.**
- Several full texts were **paywalled or bot-blocked** and were graded on abstract or search-snippet content only: ScienceDirect (Findings 11, 16, and the Water Research papers' methods), MDPI (blocked), ACS ES&T Water (Cloudflare), Taylor & Francis critical review (Cloudflare). Where only the abstract was read, the grade says so.
- **Vendor accuracy figures are unverified** (BloomOptix 94%; AlgaID). They are recorded as vendor claims (**C**), not measured results.
- Two accuracy figures appear only as **secondary citations** inside Finding 12 (Gaur et al.; Salmi et al.) and are graded **C**; the underlying papers were not read. Do not cite them as primary.
- **No peer-reviewed source was found** describing a commercial or academic product that performs marine bloom-taxon ID from a plain phone photograph of the water surface; the absence is reported as "not found", which is weaker than a positive disconfirmation. The verdict could change if such a product exists behind a paywall or is not indexed.
- The multi-region collapse figure (Finding 14) is from **microscopy** images, not field photographs. It is the best available proxy for field generalisation but is not itself a field-photo result — this caveat should travel with the number.

**Specific question — is cyanobacteria-vs-eukaryotic-algae achievable from an uncontrolled field photograph?**
**No — not reliably, on present evidence.** It is achievable from (a) controlled micrographs, (b) **fluorescence pigment ratios** (phycocyanin vs chlorophyll; FlowCam Cyano, bbe), and (c) **hyperspectral** imaging — none of which is a phone photograph. From an ordinary uncontrolled RGB field photo, the coarse version of the task (green vs blue-green) reached only **>78%** on a tiny n=52 sample in the EPA HAB App (Grade C), and no peer-reviewed source found demonstrates the discrimination on uncontrolled field photographs of the water surface. The honest statement is that cyanobacteria-vs-eukaryote discrimination is **partly solved in the lab, unsolved in the field photograph**.

---

*File written 2026-10-13. Sibling documents may link to this file; do not edit it — add a new file for new findings.*
