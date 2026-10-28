# BloomShield — Senior Project documents

## Software Requirements Specification (SRS)

| File | What it is |
|---|---|
| `Software Requirements.tex` | The main document. Built on the supplied `Software Requirements.tex` template; see the deviation note in its header. |
| `base/metadata.tex` | Title, team, supervisor, version, date. |
| `base/abstract.tex` | Abstract (five-sentence form) and keywords. |
| `base/history.tex` | Version history (the `vhistory` package). |
| `base/javainputstyle.tex` | `listings` code styles (Java and Python). |
| `base/sources.tex` | The bibliography, 17 entries. |
| `content/01_introduction.tex` | Purpose, scope, definitions, references, overview. |
| `content/02_overall_description.tex` | Product perspective, functions, users, constraints, assumptions. |
| `content/03_specific_requirements.tex` | EIR, functional, performance, design-constraint and system-attribute requirements. |
| `content/04_traceability.tex` | Traceability matrix, risk and hypothesis coverage, decision gates, open issues. |
| `content/05_conclusion.tex` | Verification methods, limitations, conclusion and future work. |
| `appendix/appendix.tex` | Glossary, evidence base, requirement index. |
| `Software Requirements.pdf` | The compiled result (44 pages, A4). |
| `BloomShield_Senior_Project.pptx` | The defence deck, 14 slides, 16:9, built with `data/scripts/build_senior_project_deck.py`. |
| `figures/deck_*.png` | The three deck figures (permutation importance, the null comparison, the Gantt), re-plotted at presentation scale from the same measured numbers. |

### Build

```bash
cd docs/SeniorProject
pdflatex -interaction=nonstopmode "Software Requirements.tex"   # x3 for the TOC and page numbers
```

Three passes are needed: the first writes the `.toc`, the second resolves the page numbers, the
third settles the cross-references. The build is clean — no errors, no undefined references, and a
single 1.8 pt overfull line, which is invisible.

### Template deviations

Five packages the template loads are not present in this TeX Live installation and were removed:
`complexity`, `tarray`, `qtree`, `skmath`, `inconsolata`. `fancyhdr` was **added**, because the
template itself calls `\newpagestyle` and `\chaptertitle`, which fancyhdr provides. The `layout`
package was removed because it and fancyhdr both define `\headrule` and cannot coexist. Each
deviation is documented in the header of `Software Requirements.tex`.

### Figures

`Figure 2.1` is `docs/figures/best_hab_pipeline.png`, pulled in through `\graphicspath` and placed
on its own landscape page (the template loads `pdflscape`) because the diagram is too dense to
read at portrait width.

### Honesty rule for this document

Every numeric target is labelled as **measured** (produced by an experiment already run on public
data, reproducible from a named script) or **assumption** (a planning value inherited from the
Feasibility Study, not a measurement). Financial figures are estimates until replaced by a
supplier quotation or operator data. Section 4.4 lists the requirements that cannot be closed
inside the project window, and why.

### Academic-writing standards applied

Checked against the `research-paper-writing` and `latex-document-authoring` skills:

- **Abstract** in the five-sentence form: what was produced, why it is hard, how, what evidence
  exists, and the decisive number. Followed by a keyword line.
- **Prior work positioned methodologically**, not paper by paper: chemical pretreatment, intake
  design, acoustic treatment and remote sensing, each with its own citation, followed by the gap
  this specification addresses.
- **Limitations stated in the body** (Section 5.2), not left for the reader to find, with an
  explanation of why they do not undermine the central claim.
- **Every table referenced in the running text** — the audit that produced this document found
  twenty-two tables that no sentence pointed at, which no research paper would ship.
- **Every claim traced**: 90 requirements, each with a source, a rationale and one of four
  verification methods (test, analysis, demonstration, measurement). Every number labelled
  *measured* or *assumption*.
- **No first person**, no hedging where a number is known, consistent requirement subjects, and a
  single terminology for every recurring concept.
- **Automated pre-compilation checks**: no duplicate `\label`, no `\ref` without a label, no
  `\cite` without a bibliography entry, and no bibliography entry that is never cited.

## Defence deck

```bash
cd /root/bloomshield Latest
python3 data/scripts/fig_senior_deck_figures.py     # re-plot the two deck figures
python3 data/scripts/build_senior_project_deck.py    # build the 12-slide deck
python3 data/scripts/check_deck_layout.py            # verify no text collides (exit 1 on failure)
```

Design tokens are lifted from the deployed product's own stylesheet
(`frontend/src/app/globals.css`), so the deck and bloom-shield.com are one system. Type is IBM Plex
Sans, the family's own typeface — install it locally or the deck will substitute.

`check_deck_layout.py` exists because the naive "do two shape boxes overlap" test reports mostly
false positives (a text box is declared with a generous height while its text is short). The checker
computes each box's **rendered** extent with the real font metrics and flags only genuine
collisions. It found the bug the eye missed: decision gates 3 and 4 on slide 8 were painted over by
the explanatory paragraph, and three of the five requirement-count tiles on slide 7 ran under the
side panel. Both are fixed; the checker now reports zero collisions and zero out-of-bounds shapes.

### Deck structure (10-minute defence)

1 Problem considered · 2 Market study · 2 Business Model Canvas · 3 Literature review ·
4 The gap, with the SDG and Vision 2030 alignment · 5 Problem definition and the objectives of the
software · 6 Gantt chart, requirements analysis, use cases, traceability matrix.

The BCM slide is the project's own Business Model Canvas condensed to three bullets a block; the full
canvas is in `BloomShield_BMC (1).pdf`. The Gantt is built from the project Gantt document's tasks and
module ownership, with the durations from Feasibility Study section 9.
