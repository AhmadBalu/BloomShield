# BloomShield — Response Options: the industry-standard five
## What operators actually do during a bloom, ranked by the industry's own reference

**Date:** Oct 11, 2026 · **Doc-set revision:** v4.5 (Oct 12, 2026) · **Method:** mined the industry reference text directly (not summaries);
every claim below carries a page-level citation and a grade. Nothing here is invented.

---

## 1. The authoritative source

**Dixon, Boerlage, Voutchkov, Henderson, Wilf, Zhu, Tabatabai, Amato, Resosudarmo, Pearce,
Kennedy, Schippers & Winters — Chapter 9, "Algal biomass pretreatment in seawater reverse
osmosis," in _Harmful Algal Blooms (HABs) and desalination: a guide to impacts, monitoring and
management_, IOC Manuals and Guides No. 78, UNESCO-IOC / International Desalination Association
(2017), 268 pp.** Launched at the IDA World Congress, São Paulo. Grade **B** — a **consensus
manual**, not peer-reviewed primary literature. It is the industry's own reference manual, written
by the pretreatment practitioners, so it is *high-authority* B; but B is what it is, and grading it
A would be flattering our own source (corrected in v4.2 after hostile review).

Supporting: **Neumann et al., "Advantages of ultrafiltration as pretreatment for SWRO during
seasonal organic load variations and algae bloom," IDRA World Congress 2024, Abu Dhabi
(REF: IDRAWC24-Neumann)** — DuPont Water Solutions; two one-year SWRO pilot campaigns (Sohar,
Oman and Jamnagar, India). Grade **B/A** — vendor-authored but with named sites and raw data.

---

## 2. The five, in the guide's own emphasis

### ① Avoid — subsurface / beach-well intake  ·  grade B
> "In addition to providing feedwater to a plant, subsurface intakes can act as an engineered
> pretreatment step, performing similar to, or surpassing conventional or membrane pretreatment
> to eliminate algae, a high percentage of bacteria, and a significant percentage of natural
> organic matter (dissolved and colloidal), in particular sticky biopolymers from the source
> seawater which can include AOM." — **Ch. 6, §6.6, p. 199**

> "…it is likely that most of the subsurface intake systems would allow a SWRO plant to operate
> continuously during a bloom without interruption." — **§6.6, p. 199**

Quantified by Missimer et al. 2013, _Desalination_ 322:37–51 (KAUST WDRC) — already ledger E29:
SDI lowered **75–90%**, **nearly all algae** removed, >90% bacteria removed, biofouling
biopolymers/polysaccharides **virtually eliminated**, SWRO opex **−5 to −30%**.

**Honest limit:** not every site has the hydrogeology. Surface-intake depth selection is the weak
version of this option — the guide notes deep intakes dodge some species, but **motile and
diel-migrating species move through the water column** (§6.6), so a fixed deep intake is not a
guarantee.

### ② Separate, gently — coagulation + DAF  ·  grade B
> "DAF is a good choice for cell removal in areas likely to experience heavy algal blooms, as it
> lifts and removes cells from the seawater in a relatively gentle manner." — **Ch. 9, §9.11, p. 307**

> "…the process is 'gentle' or low shear, **preventing cell lysis and release of fouling organics
> and algal toxins**… with optimization, DAF can be very effective as an SWRO pre-treatment,
> **removing up to 99% of cells** when preceding coagulation-flocculation is optimized."
> — **§9.5.6, p. 278**

**Honest limit — this is the number that matters:** "practical experience shows that when used for
seawater pretreatment, DAF systems usually yield **significantly lower algal removal rates — 40 to
50%**" and "actual removal can be as low as 40%." Freshwater DAF is 90–99%; **seawater is not**.
Full-scale seawater DAF experience is explicitly "very limited" (§9.5.4, §9.5.6). Seawater also
needs ~30% more pressure or ~20% more recycle rate ("salting out").

### ③ Separate, conventionally — coagulation + granular media filtration  ·  grade B
> "Conventional pretreatment using coagulation, flocculation, and filtration through granular
> media is **the most commonly used source water pretreatment process for SWRO desalination plants
> today**." — **Ch. 9, §9.6.1, p. 278**

Numbers: algal removal **20–90%+** depending on species and size; TOC reduction **20–30%**
single-stage dual media, **40–60%** with a deep two-stage system; first (coarse) stage removes
**60–80%** of total solids, second stage **>99%**. UF beats dual media on algae: **99%+ vs 74%**
(Gustalli et al. 2013, cited §9.6.6).

**This is the single most widely installed SWRO pretreatment on earth — and our demo menu does
not currently offer it.**

### ④ Polish — coagulation + UF/MF  ·  grade B
> "Under optimum process conditions, UF operation can be stabilized by coagulation at doses as low
> as **0.5–1.5 mg Fe/L**… HAB cells are removed very well, **greater than 99%**, although a small
> amount of damage to the cells through shear stress and pressure may cause a release of AOM."
> — **§9.8.5, p. 296**

> "To remove algal biopolymers from UF permeate by over 80%, doses as high as **5–10 mg Fe/L** are
> required [with] increased cost and complexities." — **§9.8.5, p. 296**

Corroborated at full pilot scale by IDRA WC 2024: at severe bloom (chl-a baseline <100 µg/L,
outliers <250), **UF became non-sustainable even at reduced flux and recovery**; switching on
in-line coagulation at **0.5 mg/L Fe³⁺** stabilised permeability above **300 L/(m²·h·bar)** in the
dosed line while the undosed line collapsed. Jamnagar (pre-coagulation → DAF → coarse sand → UF)
achieved **COD removal 70–90%**, filtrate **turbidity <0.1 NTU, SDI <3**.

**Honest limit:** shear/pressure damages cells and can *generate* AOM; large cells (e.g.
_Noctiluca_) plug UF fibres (§9.8.5). IDRA 2024 defines the ceiling — above chl-a ~20 µg/L baseline
a UF-only train does not hold.

### ⑤ Contain, and re-tune the train  ·  grade B
> "At severe algal concentrations, operators may consider **shutting down the RO** to avoid severe
> (and somewhat irreversible) fouling of membrane elements." — **§9.10.6, p. 306**

> "Optimization of pretreatment may be the best strategy… While flux and recovery could be lowered
> to avoid some fouling during an algal bloom, **a better result may be obtained by optimizing the
> pretreatment** to yield better removal of AOM." — **§9.10.6, p. 306**

> "Non-oxidizing biocide dosing to the RO could also be considered during a bloom period (e.g.,
> **DBNPA**)." — **§9.10.6, p. 306**

Plus post-event **CIP**: alkaline (pH 12) for biofilm, citric acid (~2%) for iron, alternating when
mixed (§9.10.7).

---

## 3. The finding that validates the whole thesis

The guide states the core BloomShield rule as industry consensus, unprompted:

> "**Avoiding chlorination-dechlorination during a bloom will help to prevent downstream fouling.
> While chlorination will destroy HAB cells, broken cells will release AOM, causing downstream
> fouling. The AOM is more important in terms of negative impacts than the intact cells**, which
> are more easily removed during pretreatment." — **Ch. 9, §9.11, p. 307**

That is the no-lysis rule, in the industry's own words, in the industry's own manual. It also
means the demo's "Conventional — kill the bloom" counterfactual is not a straw man: it is the
documented standard error.

Also in Ch. 7 §7.4 (p. 214): copper sulfate is "cell lysis but little toxin degradation", and
"**high costs will likely prohibit the frequent use of these methods**." Most bloom-control
techniques "remain experimental or are practical only on a small scale."

---

## 3b. The rule is corroborated in three places — and it has a public-health reason, not just a fouling one

Hostile review raised the sharpest operational objection to the whole project: we argued no-lysis
as **fouling control only**, while at a toxin-forming bloom the oxidant we advise against is *also*
a barrier-control lever. The objection was fair against our documents — and it is answered by our
source. Three independent locations in the guide make the same point:

> "chlorination at an intake may be suspended during an algal bloom as chlorination breaks down NOM
> into easily degradable compounds … In addition, chlorine may result in the lysis of algal cells
> and release of AOM such as sticky transparent exopolymer particles (TEP) that can promote
> biofouling **or release of intracellular toxins. Retaining toxins inside the algal cells will
> improve their removal in SWRO pretreatment processes.**" — **Ch. 6, §6.2, p. 200**

> "…chlorination at the intake could be suspended during a bloom event to limit the increase of AOC
> generated through oxidation of organic matter, lysis of algal cells and release of AOM to reduce
> downstream fouling **and retain toxins intracellularly**." — **Ch. 6, §6.6, p. 199**

> "pre-treatment processes provide an added barrier for toxin removal in addition to the core
> reverse osmosis (RO) treatment. **This allows intracellular toxin removal upstream of the RO
> step** and thus less dependence on this process as a sole toxin removal mechanism."
> — **Ch. 8, §8.3, p. 228**

So lysis-avoidance is not a fouling trick that happens to be hygienic. It keeps toxins **inside the
cells** so pretreatment removes them as particles, reducing reliance on RO as the sole toxin
barrier. That is the missing argument — and it was in the source all along.

**The limit, stated with equal force.** Oxidants *do* degrade some toxins: ozonation lysed several
marine HAB taxa and significantly reduced — but did not eliminate — brevetoxin (at oxidant levels
far above commercial practice), and distribution-system chlorination adds a barrier for some toxins
such as saxitoxin (Ch. 7 §7.3.3, p. 210; Ch. 8 §8.3, p. 228). Therefore:

> **No-lysis is the better default, not a toxin-control strategy.** Lysis-avoidance does not
> remove, replace or downgrade the plant's toxin-control obligation — forbidden claim **#11**,
> guardrail **G-n**.

---

## 4. What the guide says is **not** a solution (do not put these in the menu)

| Not offered as treatment | Why | Cite |
|---|---|---|
| Velocity caps | "cannot detect the change in flow direction or swim away fast enough to avoid entrainment" | §6.6, p. 199 |
| Microstrainers | "can foul with algal material and may have shorter cycle times during a bloom" | §9.11, p. 307 |
| Cartridge filters | protection only; "will most likely foul during or following a bloom" | §9.9.1, §9.11 |
| Oxidants (Cl₂, ClO₂, KMnO₄, H₂O₂, ferrate) | "broken cells will release AOM"; DBPs; bromate | §9.2, §9.11 |
| Copper sulfate | "cell lysis but little toxin degradation" | Ch. 7 §7.4 |

---

## 5. Consequence for the demo menu

The app's five `ResponseKey`s already map cleanly onto the industry five — with **one real gap**:

| Demo key | Industry option | Verdict |
|---|---|---|
| `conventional` | oxidative lysis (chlorination / Cu / ferrate) | ✅ correct as the rejected counterfactual |
| `intercept` | ① subsurface / depth-selective intake | ⚠️ should name **subsurface intake** as the strong form; depth-selection alone is the weak form |
| `capture` | ② coagulation + DAF | ✅ correct |
| — | **③ coagulation + granular media filtration** | ❌ **MISSING — and it is the most widely used SWRO pretreatment in the world** |
| `polish` | ④ coagulation + UF/MF | ✅ correct |
| `pause` | ⑤ containment (throttle/stop + DBNPA + CIP) | ⚠️ should include **suspend chlorination** explicit — and paired with the plant's toxin barrier and toxin monitoring, never a substitute (ledger #11 / G-n) |

**Three concrete corrections to make:**
1. **Add GMF** as its own option (or split "Capture" into DAF and GMF variants). Today's menu
   omits the dominant global process.
2. **Rename/reframe "Intercept"** to lead with **subsurface intake** — the documented ① — and keep
   depth-selection as its weak form with the motile-species caveat.
3. **State the basis for the modelled numbers.** The menu currently shows invented
   `tepToMembrane` values (18 / 32 / 12 / 0). The guide gives real cell-removal anchors
   (DAF 40–50% typical / up to 99% optimised; GMF 20–90%; UF >99%). Either derive the modelled
   numbers from those anchors and say so, or label them clearly as illustrative.

---

**Decision-layer note.** These five are the menu the controller *selects among*; the ACT/WAIT layer
that does the selecting uses `p* = 1/(1+R)` (`R = (C_hit − C_mit)/C_fa`). Because `R` is a *ratio*,
an equal error in both costs cancels, so the modelled 'act at ~10%' default holds **only while
R ≥ 9** (at R = 2.5 the same rule says **WAIT** on a 10% signal, p* = 28.6%). It is **MODELLED**
(grade D, SIMULATED), and the layer is **advisory** (human-in-the-loop) and does not control the
fouling load.

---

## 6. Sources added to the ledger

| # | Claim | Source | Grade |
|---|---|---|---|
| E30 | Industry consensus on pretreatment during HABs: avoid chlorination–dechlorination (AOM matters more than intact cells); DAF is preferred for heavy-cell blooms; GMF and UF handle lighter blooms with DAF upstream prudent for heavy ones; coagulation assists all and removes AOM best | IOC/UNESCO–IDA Guide No. 78, Ch. 9 §9.11, p. 307 | **B** |
| E31 | Seawater DAF practical algal removal is **40–50%**, potentially as low as 40% — well below freshwater 90–99%; up to 99% only with optimised coagulation; full-scale seawater experience "very limited" | Guide, Ch. 9 §9.5.4/§9.5.6, pp. 277–278 (Voutchkov 2013) | **B** |
| E32 | Coagulation + granular media is the most commonly used SWRO pretreatment; algal removal 20–90%+, TOC 20–30% single-stage / 40–60% two-stage; UF 99%+ vs dual media 74% for algae | Guide, Ch. 9 §9.6, §9.6.6 | **B** |
| E33 | UF bloom-mode is stabilised by coagulation at 0.5–1.5 mg Fe/L; >99% cell removal; >80% biopolymer removal needs 5–10 mg Fe/L; shear can release AOM; _Noctiluca_ plugs fibres | Guide, Ch. 9 §9.8.5, p. 296 | **B** |
| E34 | Full-scale pilot: severe bloom (chl-a baseline <100, outliers <250 µg/L) makes UF non-sustainable; in-line coagulation at 0.5 mg/L Fe³⁺ restored permeability >300 L/(m²·h·bar); DAF+coarse media+UF gave COD removal 70–90%, filtrate turbidity <0.1 NTU, SDI <3 | Neumann et al., IDRA WC 2024, Abu Dhabi (DuPont; Sohar + Jamnagar 1-yr pilots) | **B** |
| E35 | At severe blooms the consented operator actions are: reduce capacity, shut down the RO, suspend chlorination, add a non-oxidizing biocide (DBNPA), and CIP afterwards (pH 12 for biofilm, ~2% citric acid for iron). *Suspending chlorination is paired with the plant's toxin barrier and toxin monitoring — never a substitute (ledger #11 / G-n).* | Guide, Ch. 9 §9.10.6–9.10.7, pp. 306–307 | **B** |
| E36 | Velocity caps do not stop algal entrainment; microstrainers and cartridge filters foul during blooms | Guide, Ch. 6 §6.6 p. 199; Ch. 9 §9.7, §9.9, §9.11 | **B** |
| E37 | Chl-a impact categories for a warm-coast SWRO site: **I <1**, **II <10**, **III (bloom) <20** (outliers <100), **IV (severe) <100** (outliers <250) µg/L | Neumann et al., IDRA WC 2024, Fig. 3 | **B** |
| E39 | **No-lysis has a public-health justification, not only a fouling one.** Chlorine lyses cells and releases AOM *and* intracellular toxins; "Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes." Suspending intake chlorination during a bloom retains toxins intracellularly and enables intracellular toxin removal upstream of the RO | Guide, Ch. 6 §6.2 p. 200, §6.6 p. 199; Ch. 8 §8.3 p. 228 | **B** |
| E40 | **The limit on E39:** oxidants degrade some toxins — ozonation significantly reduced (did not eliminate) brevetoxin; distribution chlorination adds a barrier for e.g. saxitoxin. Lysis-avoidance does not remove the need for a toxin barrier | Guide, Ch. 7 §7.3.3 p. 210; Ch. 8 §8.3 p. 228 | **B** |

**Regrade note (v4.2):** every row above sourced to the IOC/UNESCO–IDA Guide was graded **A** in
the first pass. That was flattering the source — the ledger's own definition of A is
"peer-reviewed/primary". The guide is a consensus manual, so the correct grade is **B** (E30–E36),
and E34 (vendor paper) is **B**. They remain high-authority B. Only E29 (Missimer 2013,
*Desalination*) is genuinely peer-reviewed and stays **A**.