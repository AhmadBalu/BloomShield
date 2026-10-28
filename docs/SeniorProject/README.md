# BloomShield — Senior Project (SRS + midterm deck)

Everything for the senior-project deliverables, and how to rebuild each one.

## 01 Term paper — the Software Requirements Specification

`Software Requirements.pdf` — 44 pages, A4. Written against the supplied template and held to a
research-paper standard: abstract and keywords, related-work positioning, 90 uniquely identified
requirements each with rationale, source and verification method, a traceability matrix, conformance
and limitations, an evidence appendix and a bibliography.

Sources live in `Software Requirements.tex` + `base/`, `content/`, `appendix/`.
Build (LaTeX is required, `pdflatex`, three passes):

```bash
cd "/root/bloomshield Latest/docs/SeniorProject"
pdflatex -interaction=nonstopmode "Software Requirements.tex" && pdflatex -interaction=nonstopmode "Software Requirements.tex" && pdflatex -interaction=nonstopmode "Software Requirements.tex"
```

## 02 Midterm deck

`BloomShield_Senior_Project.pptx` — 23 slides, 16:9 (16 main + 7 reference), plus a PDF export of the same file.

The examiner's list is the deck's spine, and every slide carries its item number in the eyebrow:
**1** problem considered · **2** market study · **2** Business Model Canvas · **3** literature review
(the studies' outcomes *and the gap each one leaves*) · **4** the gap with the SDG and Saudi Vision
2030 alignment · **5** problem definition · **5** objectives of the software · **6** project
components · **6** plan (Gantt) · **6** requirements analysis · **6** use cases · **6** traceability
matrix · evidence · limits · team.

### Design system

Taken from the deployed product's own stylesheet, `webapp/src/app/globals.css` — which is a **light,
warm, editorial theme**, not the dark one this deck was first built with:

| token | value | use |
|---|---|---|
| `--bg` | `#faf9f5` | slide background |
| `--panel` | `#ffffff` | cards |
| `--panel-soft` | `#f5f3ee` | quiet callouts |
| `--line` | `#e7e4da` | hairlines |
| `--text` | `#1f1e1d` | headings |
| `--muted` | `#6f6d66` | body, notes |
| `--accent` | `#c96442` | the one accent (terracotta) |
| `--blue` `--green` `--amber` `--red` | `#3f6d9e` `#4a7a5c` `#b07d2b` `#a8443a` | categories |

Type matches the product too: the product sets headings in
`"Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif`, so headings here are **P052**
(URW's Palatino, installed at `/usr/share/fonts/opentype/urw-base35/`), body is **IBM Plex Sans** and
numbers are **IBM Plex Mono**.

### Rebuild

Run with the project venv — the system python has no python-pptx or matplotlib, and the Hermes
sandbox's `PYTHONPATH` leaks a broken PIL into subprocesses, so always clear it:

```bash
cd "/root/bloomshield Latest"
env -u PYTHONPATH /root/venv/bin/python data/scripts/fig_deck_figures.py     # the three charts
env -u PYTHONPATH /root/venv/bin/python data/scripts/build_senior_deck.py    # the 16-slide deck
env -u PYTHONPATH /root/venv/bin/python data/scripts/check_deck_layout.py    # exits 1 on a collision
```

`figures/` holds everything the deck places: the three re-plotted charts (`deck_*.png`), three live
product screenshots (`ui_overview`, `ui_plant`, `ui_map`), and two source artifacts (`biz_canvas_source`,
`gantt_source`).

### Why the layout checker exists

The naive "do two shape boxes overlap" test reports mostly false positives — a text box is declared
with a generous height while its text is short. `check_deck_layout.py` computes each box's **rendered**
extent with the real font metrics and flags only genuine collisions, and asserts every shape is inside
the slide. It caught what the eye missed: decision gates painted over by a paragraph, count tiles
running under a side panel, a headline colliding with a table label, and the objectives slide placing
its requirement codes on top of the body text. It reports **zero collisions and zero out-of-bounds**
for the current deck. Note it cannot see rectangle-over-text overlaps — the canvas thumbnail covering
the Channels strip was found by reading the render.

## 03–06 Source documents

- `BloomShield_Business_Model_Canvas.pdf` — the project's own canvas, v1.0.
- `BloomShield_Feasibility_Study.pdf` — the academic system definition, 16 pages.
- `BloomShield_Gantt_Chart.pdf` — the project schedule.
- `Senior_Project_Report_Template.tex` — the template for the next stage.

## Known gaps, stated rather than hidden

- The market size is not measured; the approach is fixed and the deck says so.
- Every monetary figure is a planning assumption, not a quotation.
- The forecast is measured on public coastal data at one site, not a Gulf intake.
- The treatment tier is unproduced; as a marine-intake product the system is at TRL 3–4.
- **The Feasibility Study and the Business Model Canvas still contain one excluded third-party
  reference** that the SRS and the deck do not carry. Fix them at source before external use.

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
