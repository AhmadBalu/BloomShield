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
`BloomShield_Senior_Project_Defence.pptx` and the same file as `.pdf` — 14 slides, 16:9.

Built to the 10-minute examination structure: problem considered · market study · Business Model
Canvas · literature review · the gap with the SDG and Vision 2030 alignment · problem definition and
the objectives of the software · Gantt chart · requirements analysis · use cases · traceability
matrix, plus the measured evidence, the limits and the team.

Type is IBM Plex Sans so the deck matches the product's own styling, and the slide colours are taken
from the deployed site's stylesheet.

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
