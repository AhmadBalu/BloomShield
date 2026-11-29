# Review B — slides 5–8, BloomShield deck

Scope: SLIDE_TEXT.md slides 5–8 (decay / idea / product / how it works).
Method: numbers checked against the publications themselves (arXiv, Crossref, publisher records), the SRS PDF text layer, the paper (`TermPaper/main.tex`), and the two screenshot images embedded in `presentation/index.html`.
Check date: 2026-11-29. Site check: `https://bloom-shield.com` returned HTTP 200.

**Headline:** slide 5's F1 curve is solid and correctly labelled. Slide 5's R² pair is attached to the wrong paper. Slide 6's 9% has no cost pair behind it anywhere in the project, and contradicts slide 12. Slide 7's two captions describe things that are not in the two images. Slide 8 has one fabricated count (14 use cases), one wrong count (31 functional) and one unverifiable chronology claim.

---

## SLIDE 5 — "Every forecast decays with horizon"

| Claim on slide | Verdict | Evidence | Replacement |
|---|---|---|---|
| "Every forecast decays with horizon." | CORRECT | Adil et al. abstract states F1 falls monotonically 1→14 d; Meng et al. 2025 states accuracy falls as horizon lengthens (both below) | Keep. |
| F1 = 0.895 at 1 day | CORRECT | Adil et al., arXiv:2512.06598 (submitted 6 Dec 2025), abstract: "F1 scores of 89.5%, 86.4%, and 85.5% at one, two, and three-day forecasts" — https://arxiv.org/abs/2512.06598 | Keep. |
| F1 = 0.864 at 2 days | CORRECT | Same abstract | Keep. |
| F1 = 0.855 at 3 days | CORRECT | Same abstract | Keep. |
| F1 = 0.789 at 14 days | CORRECT | Same abstract: "maintaining an F1 score of 78.9% with an AUC of 82.6% at the 14-day horizon" | Keep; add "AUC 0.826" beside it — it is the strongest single number on the slide. |
| Metric label "F1" | CORRECT | The authors report F1, not accuracy/precision/recall. The classification target is **equal-frequency bins of the cyanobacterial index** (intensity classes), not bloom/no-bloom onset | Keep "F1", but say what is classified: "F1 on binned bloom-intensity classes". |
| Horizon labels 1 / 2 / 3 / 14 d | CORRECT | Same abstract. The paper evaluates exactly those four horizons; 4–13 d are not reported, so the gap is honest, not a cherry-pick | Keep; optionally add "4–13 d not evaluated by the authors". |
| Citation to Adil as "IEEE JSTARS 2026" | CORRECT | Crossref record for DOI 10.1109/JSTARS.2026.3656470: same title, same author list (Adil, Clemins, Schroth, Oikonomou, Rizzo, Isles, Zhang, Hannoun, Turnbull, Beckage, Zia, Wshah), JSTARS 2026 | Keep. Note: journal PDF is paywalled; the numbers above were verified in the arXiv version of the same paper. Spot-check the JSTARS table before the defence if a copy exists. |
| "Regression studies show the same slope: R² 0.93 → 0.63", cited to Zahir et al., Aquaculture 2024 | **WRONG attribution** | The sentence is verbatim the abstract of **Meng et al., J. Hydrology 660:133485 (2025)**, DOI 10.1016/j.jhydrol.2025.133485: "model accuracy decreasing (R²: 0.93 to 0.63; RMSE: 1.32 to 3.77 μg/L) as the forecasting horizon increased", in a study of **1–7 day** Chl-a prediction in a reservoir (record: eurekamag.com/research/095/337/095337567.php, abstract text). The identical wording — including the typo "setteing" — appears on Zahir's ScienceDirect page only as a linked-abstract card, not as Zahir's own text. | "One reservoir study over a 1–7 day horizon reports the same decay: R² 0.93 → 0.63, RMSE 1.32 → 3.77 μg/L — Meng et al., J. Hydrology 2025." |
| "Regression studies" (plural) | **IMPRECISE** | One study (Meng 2025), one reservoir, one model family — not a body of regression studies | "A reservoir regression study…" (singular). |
| Juxtaposing F1 with R² as "the same slope" | **IMPRECISE** | F1 is a threshold-dependent classification score on binned intensity; R² is explained variance in a regression on µg/L. They are not on a common axis | "Both fall with lead time — F1 in classification, R² in regression. Neither is a comparison of model quality." |
| "Zahir et al., Aquaculture 2024" retained anywhere on slide 5 | — | Zahir (DOI 10.1016/j.aquaculture.2024.741351) is real and useful, but it is **closed access**, and I could not confirm the R² sentence in its full text. Your own quote is not in its highlights (the three real highlights are: HABs have increased; monitoring needs improvement; combining satellite + modelling + ML helps) | If you want Zahir, use it for that review-level statement only, not for the numbers. Otherwise drop it from this slide. |

**UNVERIFIED (state plainly):** whether Zahir et al.'s *body* repeats the 0.93→0.63 sentence verbatim. Settle it with the paywalled PDF (ScienceDirect, institutional access) — check whether the sentence sits under a cited study (most likely Meng) rather than as the review's own finding. Either way the citation as printed is unsafe: the number demonstrably belongs to a 1–7 day reservoir study, and it is dated 2025, after Zahir's July 2024 issue.

**Opening line cost:** "Every forecast decays with horizon" is a universal claim supported by two studies. Safer: "Forecast skill decays with lead time" — same force, no universal quantifier to attack.

---

## SLIDE 6 — "The idea: p* = C_alarm/(C_miss + C_alarm)"

| Claim on slide | Verdict | Evidence | Replacement |
|---|---|---|---|
| p* = C_alarm / (C_miss + C_alarm) | CORRECT arithmetic, **IMPRECISE notation** | Algebraically this equals the standard cost–loss threshold **p\* = C/(C+L)** when L is the *net* loss (loss of a miss minus the cost you would have spent acting). That standard form is Thompson (1950)/Richardson (2003); ECMWF states it as "pt = C/L" — https://www.ecmwf.int/sites/default/files/elibrary/2003/11922-predictability-and-economic-value.pdf | Present it in the standard form and note the equivalence once: "p\* = C/(C+L) — the cost–loss threshold." |
| Symbol names `C_alarm`, `C_miss` | **IMPRECISE** | Judges who know decision theory expect **C** (cost of protection) and **L** (loss). "C_miss" is not standard and, worse, reads as a *gross* miss cost, under which the formula would be wrong | Use C and L, with L defined as net loss; keep "alarm/miss" only in the spoken explanation. |
| Definition "what a missed bloom costs" (C_miss) | **IMPRECISE — this is the real trap** | If C_miss is the gross cost of a missed event, the correct threshold is p\* = C/L, i.e. C_alarm/C_miss, not C_alarm/(C_alarm+C_miss). The slide's formula is only right if C_miss is defined as the *extra* cost over and above acting | "L is the net loss of a miss: what the missed bloom costs, minus the response you would have paid for anyway." |
| "WITH THIS PLANT'S NUMBERS → p\* ≈ 9%" | **UNSUPPORTED** | No cost pair appears anywhere: not in `TermPaper/main.tex` (line 343 asserts 9% with no inputs), not in the SRS, not in the Feasibility Study or BMC. There is also no "this plant" — the SRS has no target site and the paper's own limitation says the evaluation uses a pier 35 km from the intake | "At a 1:10 cost pair — a false alarm costing a tenth of a missed bloom day — p\* ≈ 9%. At 1:3 it is 25%; at 1:1, 50%." (9% ⇔ C:L = 1:10.1; show the sensitivity instead of implying a measured plant number.) |
| "Two numbers a plant already knows" | **UNSUPPORTED — contradicted by your own paper** | `TermPaper/main.tex` (Discussion): "The evidence that operators will act on a fouling-cost number is weak; informal conversations with more than five practitioners produced rejection of the framing." | "Two numbers a plant can state — and that we have not yet got out of one. That is the pilot ask, not a solved input." |
| "No cost pair configured? The system shows the probability and says no threshold is available. It does not invent one." | CORRECT | Paper §Decision rule, final sentence; SRS FR-MOD-05/FR-MOD-06 and DC-11 | Keep — it is the most credible line on the slide. |
| 9% vs slide 12 ("calibrate the cost pair" as a 3–6 month future step) | **INTERNAL CONTRADICTION** | SLIDE_TEXT.md slide 12: "Calibrate the cost pair — turn C_alarm and C_miss into real numbers with the operations team" listed as future work. Slide 6 says the plant's numbers already exist | Resolve one way: either 9% is illustrative (label it) or the cost pair exists (name it, date it, cite it). Illustrative is the honest and defensible choice. |

**Answer the presenter must have ready:** "9% is the threshold at a 1:10 cost ratio. It is illustrative, not measured — we show the rule and its sensitivity, and calibrating the pair against one plant's dosing and cleaning logs is the first paid step."

---

## SLIDE 7 — "The product: live at bloom-shield.com"

| Claim on slide | Verdict | Evidence | Replacement |
|---|---|---|---|
| "Live at bloom-shield.com" | CORRECT | `curl -L https://bloom-shield.com` → HTTP 200, 2026-11-29 | Keep. |
| English screenshot: "Operational panel — probability, predicted peak, latest reading, action statistic, threshold beside the probability." | **IMPRECISE — the image does not show this** | Embedded capture (`index.html`, image 0) is cropped at the four card headers: "ONSET PROBABILITY (7-DAY)", "PREDICTED PEAK (10 DAYS)", "LATEST PIER READING", "ACTION STATISTIC (CUSUM)". No values, no threshold, are visible | Re-capture with the cards in frame, or change the caption to what is visible: "Status, data provenance and the four decision cards." |
| Arabic screenshot: "Arabic RTL — the layout mirrors; identifiers and numerals keep their orientation." | **WRONG** | Image 1 is the Arabic **landing page**, not the dashboard: headline, two buttons, nav. It contains **no numerals and no identifiers**, so the caption's specific claim (numerals/identifiers keep orientation) is untestable from it | Either capture the Arabic **dashboard** (probability card + threshold + a date stamp), or caption honestly: "Arabic landing page — full RTL mirror." |
| "One screen. One decision." | **IMPRECISE — the screenshot argues against it** | Same image shows: "prediction point: Newport Beach Pier (35 km from intake)", "latest pier reading 2026-08-11 · feed 109 days behind", "301 station-days · 57% coverage", "model date 2026-11-28" | Keep the line, but have the answer ready: the *model date* is yesterday; the *pier feed* lags 109 days and the panel says so. If you say "live", expect "live how?" |

**Judge-falsifiable in one click:** the panel says the feed is 109 days behind and the prediction point is 35 km from the intake. A judge reading the projected screenshot will ask. Turn it into strength: the disclosure is on-screen, unedited, and it is exactly the gap the pilot closes.

---

## SLIDE 8 — "How it works"

| Claim on slide | Verdict | Evidence | Replacement |
|---|---|---|---|
| "Advisory only · FR-DEC-02" | CORRECT | SRS Table 8.1, p.35: "FR-DEC-02 — Contain no automatic actuation path." Reinforced by DC-02 ("no pathway to change plant chemistry, dosing or production") | Keep. |
| "8 external interfaces" | CORRECT | SRS Table 3.1, p.10: EIR-01 … EIR-08 | Keep. |
| "31 functional" | **WRONG** | SRS Table 8.1, pp.35–36 lists 32 functional rows: DAT 5, FEAT 5, MOD 9, DEC 4, UI 2, CTL 1, OPS 3, SEC 3. Two more (FR-CTL-01, FR-CTL-02) are referenced in the traceability chapter (p.~24) but not specified in Table 3.5 — a defect in the SRS, not in the count | "32 functional". |
| "86 requirements" | **IMPRECISE** | The SRS abstract says "Of the 86 requirements specified here" (p.1), but Table 8.1 itself enumerates 87 rows (8 EIR + 32 FR + 13 PR + 12 DC + 22 SA). The document is internally off by one | Either quote the SRS abstract ("86, as stated in the SRS") or use the count you can defend row by row: "87". Do not let a judge find the mismatch first. |
| "14 use cases" | **UNSUPPORTED — nothing in the SRS supports it** | No use-case artefact exists: no use-case section, no UC identifier, and the only "scenario" in the document is a glossary entry for a trade-policy scenario (p.~31). Nothing in the paper, BMC or feasibility study supplies 14 either | **Delete it.** Replace with a count you have: "22 system-attribute requirements" or the 13 performance requirements. |
| "specified before the first model line" | **UNSUPPORTED** | SRS revision table (p.1) dates v1.0 to 2026-10-19, and the SRS text quotes model results ("permutation importance on a frozen holdout", "the repair did not change the result", "the shipped model") — it was written after the model, not before | "Written to a baseline on 19 October 2026, every requirement traced to a source and a verification method" — or drop the chronology entirely. |
| "The recommendation is auditable; the operator stays accountable." | CORRECT | FR-DEC-04 (append-only decision log), SA-SEC-02 (tamper-evident audit), FR-DEC-01 (recommendation only on threshold crossing, with a deadline) | Keep. |
| "Your intake record does the work. The satellites just set the stage." | **IMPRECISE vs your own results** | The validated model runs on a **pier station** proxy, not intake records; slide 10 reports satellite-only Gulf performance of 0.545 vs 0.614 and lag-1 autocorrelation 0.24 — the satellites currently do more than "set the stage" in the shipped pipeline | "The plant's own record is the input that decides. The satellites carry the model until that record exists." |

---

## Judge questions (with the answers to give)

**1. "You report 78.9% F1 at fourteen days. Your own system gets AUC 0.899. Why is a published system better than yours?"**
Different tasks and different metrics. Adil et al. classify *binned bloom-intensity classes* in one lake with in-lake satellite pigment data; we predict *onset within a window* at a coastal intake and report a threshold-free AUC plus precision/recall at an operating point. An F1 on intensity bins and an AUC on onset are not comparable, and we do not put them on one axis — the slide is about the *shape* (skill falls with lead time), which both show.

**2. "Where do R² 0.93 and 0.63 come from, and over what horizons?"**
A reservoir regression study — Meng et al., *Journal of Hydrology* 660:133485 (2025) — predicting chlorophyll-a 1 to 7 days ahead, where R² falls 0.93 → 0.63 and RMSE rises 1.32 → 3.77 µg/L as lead time grows. It is one study, not a survey; we cited it as a second, independent instance of the same decay, in a different metric. *(If the deck still prints Zahir: correct it — the sentence is Meng's, and Zahir's review is closed access.)*

**3. "What are the two cost numbers behind your 9%?"**
9% is what the rule gives at a 1:10 cost ratio: an unnecessary response costing a tenth of a missed bloom day. We have not measured that pair at a plant — no plant has given us dosing and cleaning costs yet. That is why the deliverable is the rule and its sensitivity, not a number: at 1:3 the threshold is 25%, at 1:1 it is 50%, and the system refuses to emit a threshold when no pair is configured.

**4. "If the cost pair is the whole idea, why is calibrating it a three-to-six-month future task?"**
Because that is the honest order of work. The mechanism — probability in, threshold, decision out, with a refusal path — is built and tested now; the pair is a customer input. We would rather ship a rule that says "no threshold available" than invent a number and call it calibrated. Our own paper reports that over five practitioners rejected the fouling-cost framing outright; that is a finding we kept.

**5. "Show me the fourteen use cases."**
There are none, and the number should not be on the slide — I'll strike it. What the SRS does contain is 87 indexed requirements (8 external interfaces, 32 functional, 13 performance, 12 design constraints, 22 system attributes), each with a source and a verification method, and a traceability matrix mapping them to the four validation hypotheses. *(Concede in one sentence, then give the verifiable count. Do not defend 14.)*

**6. (Expected) "The screenshot says the feed is 109 days behind. Is this live?"**
Yes — model date 28 November 2026, generated 17:11 UTC, and the panel states the pier feed lag and the 35 km offset in the same view. The lag is the pier network's, not ours, and we publish it rather than hide it. Closing that gap is the pilot's first deliverable.

---

## One-line fixes (ordered by risk)

1. Slide 5: change "Zahir et al., Aquaculture 2024" → "Meng et al., J. Hydrology 2025" and "regression studies" → "one reservoir regression study, 1–7 day horizon".
2. Slide 6: relabel 9% as illustrative at a 1:10 cost pair — never "this plant's numbers".
3. Slide 6: state p\* = C/(C+L) with L as *net* loss (or define C_miss as the excess over acting).
4. Slide 8: delete "14 use cases"; change "31 functional" → "32 functional".
5. Slide 8: drop "before the first model line"; the SRS is dated 19 Oct 2026 and quotes model results.
6. Slide 7: re-capture the English panel with the four cards visible, and capture the Arabic *dashboard*, not the landing page.
7. Slide 7: soften "One screen. One decision." or pre-empt the 109-day feed lag in the spoken line.
8. Slide 6: reconcile with slide 12 — a calibrated cost pair cannot be both present and a 3–6 month future step.
9. Slide 5: add "AUC 0.826 at 14 days" — it is peer-reviewed and it helps slide 9, not hurts it.
10. Slide 8: say what "86/87" means once, out loud, before a judge counts the index.
