# BloomShield — Senior Project 1 (submission bundle)

Everything produced for the Senior 1 stage of the BloomShield senior project, collected in one place
so it can be handed over or uploaded as a set. The working copies live elsewhere in this repository
(`docs/SeniorProject/`); this folder is the tidy deliverable bundle.

Project: **BloomShield** — early warning and chemical-free intake protection for seawater reverse
osmosis desalination.
Team: Ahmad Balubaid (Module 1, data and bloom-risk model) · Mohammed Fouad (Module 2, buoy hardware
and ultrasonic treatment) · Faisal Alkhalili (Module 3, dashboard, business case and market).
Supervisor: Dr. Noaman. Institution: Effat University, BSc Computer Science.

---

## What is in here

### 01 - Term Paper (SRS)
`BloomShield_Software_Requirements_Specification.pdf` — 44 pages, A4.

The Software Requirements Specification, written against the supplied template and held to a
research-paper standard: abstract and keywords, related-work positioning, 90 uniquely identified
requirements each with rationale, source and verification method, a traceability matrix, conformance
and limitations, and the evidence appendix.

`LaTeX source/` holds the full sources — `Software Requirements.tex`, `base/`, `content/`,
`appendix/` — plus `README.md` with the build commands.

Build: `pdflatex` three passes (LaTeX is required; see the source README for the package notes).

### 02 - Defence Presentation
`BloomShield_Senior_Project_Defence.pptx` and the same file as `.pdf` — 22 slides, 16:9 (16 main + 6 full-screen reference).

Built to the 10-minute examination structure, with the examiner's item number in every eyebrow:
problem considered · market study · Business Model Canvas · literature review (the studies' outcomes
and the gap each leaves) · the gap with the SDG and Saudi Vision 2030 alignment · problem definition ·
objectives of the software · project components · Gantt chart · requirements analysis · use cases ·
traceability matrix, plus the measured evidence, the limits and the team.

The design system is the deployed product's own: the light warm palette from
`webapp/src/app/globals.css` (bg #faf9f5, terracotta accent #c96442, warm rules) and the product's
own serif headings (P052, i.e. the Palatino the product falls back to), with IBM Plex Sans for body.
Three slides carry live screenshots of bloom-shield.com.

`figures/` holds the three deck charts (feature importance, the null comparison, the Gantt), drawn at
presentation scale.

### 03 - Business Model Canvas
`BloomShield_Business_Model_Canvas.pdf` — 1 page. The full canvas; the deck carries a condensed
version.

### 04 - Feasibility Study
`BloomShield_Feasibility_Study.pdf` — 16 pages. The academic system definition: the solar-powered
buoy, the two tiers, the risk register and the readiness assessment.

### 05 - Gantt Chart
`BloomShield_Gantt_Chart.pdf` — 1 page. The project schedule with the three module swimlanes.

### 06 - Report Template
`Senior_Project_Report_Template.tex` — the supplied final-report template, kept for the next stage.

---

## Known gaps, stated rather than hidden

- **The market size is not measured.** The deck and the feasibility study state the sizing approach
  and say plainly that the number is not yet available.
- **Every monetary figure is a planning assumption**, not a supplier quotation.
- **The forecast is measured on public coastal data at one site**, not on a Gulf intake. It sets a
  floor for a target site; it does not forecast that site.
- **The treatment tier is unproduced.** No bench trials have run yet. The system as a marine-intake
  product is at TRL 3–4.
- **The Feasibility Study and the Business Model Canvas still contain one excluded third-party
  reference** that the SRS and the deck do not carry. They should be corrected before external use.

## The spoken script

`BloomShield_Defence_Script.pdf` — the full script, one entry per slide, with a timing target on each.

It is generated from `data/scripts/deck_script.py`, which is ALSO the source of the speaker notes
embedded in the .pptx. One source, so the printout and the notes cannot drift:

```bash
env -u PYTHONPATH /root/venv/bin/python data/scripts/build_senior_deck.py        # notes into the pptx
env -u PYTHONPATH /root/venv/bin/python data/scripts/build_deck_script_pdf.py    # the printout
```

Slides 1-16 are the spoken presentation and total about 1,450 words — roughly ten minutes at 140
words a minute. Slides 17-22 are reference slides and are not read out. The script names the cut
order if you are running long.

## The plan appears twice, on purpose

Twenty text rows in half a slide cannot be read, so the plan slide carries a five-lane programme
chart — the shape: three modules in parallel and where the critical path runs — and the task-level
schedule lives on a full-screen reference slide. `fig_deck_figures.py` builds both.

## The midterm paper

`Midterm/BloomShield_SRS_Midterm.pdf` — 24 pages, the midterm submission of the paper: sections 1,
2, 3.1, 3.2 and 3.3, stopping after the performance requirements as required. Sections 3.4, 3.5, the
traceability matrix and the conclusion are held for the final. Sources live in `Midterm/` — the
section cut is the one line in `Midterm/content/03_specific_requirements.tex` where
`\section{Design Constraints}` used to start, so re-extending it for the final is a copy-paste.

```bash
cd "docs/SeniorProject/Midterm"
for i in 1 2 3; do pdflatex -interaction=nonstopmode "Software Requirements.tex" >/dev/null; done
```

Cross-references into the removed sections were rewritten as prose, so the midterm compiles with
zero errors and zero undefined references.

## How the deck is framed

The deck leads with what the system IS (slide 2, a five-step diagram: Sense, Fuse, Predict, Decide,
Treat) and keeps every slide forward-looking. The plan slide shows the schedule and a three-stage
roadmap - prototype built, pilot at one intake, then fleet - rather than listing what the term does
not include. The risks slide moved out of the main flow to a reference slide at the back, framed as
mitigations, so it is there for questions without dampening the presentation. Slide 14 of the SRS
carries the same risks in full detail; nothing is hidden, it is simply not the opening pitch.
