# BloomShield — Senior Project documents

## Software Requirements Specification (SRS)

| File | What it is |
|---|---|
| `Software Requirements.tex` | The main document. Built on the supplied `Software Requirements.tex` template; see the deviation note in its header. |
| `base/metadata.tex` | Title, team, supervisor, version, date. |
| `base/history.tex` | Version history (the `vhistory` package). |
| `base/javainputstyle.tex` | `listings` code styles (Java and Python). |
| `base/sources.tex` | The bibliography, 17 entries. |
| `content/01_introduction.tex` | Purpose, scope, definitions, references, overview. |
| `content/02_overall_description.tex` | Product perspective, functions, users, constraints, assumptions. |
| `content/03_specific_requirements.tex` | EIR, functional, performance, design-constraint and system-attribute requirements. |
| `content/04_traceability.tex` | Traceability matrix, risk and hypothesis coverage, decision gates, open issues. |
| `appendix/appendix.tex` | Glossary, evidence base, requirement index. |
| `Software Requirements.pdf` | The compiled result (39 pages, A4). |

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
