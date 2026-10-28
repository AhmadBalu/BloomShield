#!/usr/bin/env python3
"""Build the printable speaker script PDF from data/scripts/deck_script.py.

One source of truth: the .pptx speaker notes and this printout both come from NOTES, so they cannot
drift. Run with the project venv, or any python (it only needs the standard library plus pdflatex):

    cd "/root/bloomshield Latest"
    env -u PYTHONPATH /root/venv/bin/python data/scripts/build_deck_script_pdf.py

Out: docs/SeniorProject/BloomShield_Defence_Script.pdf
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from deck_script import NOTES  # noqa: E402

OUT_DIR = HERE.parent.parent / "docs" / "SeniorProject"
TEX = OUT_DIR / "BloomShield_Defence_Script.tex"

ESC = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
       "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def esc(t: str) -> str:
    return "".join(ESC.get(c, c) for c in t)


def body_to_tex(body: str) -> str:
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    return "\n\n".join(esc(p) for p in paras)


parts = [r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.2cm]{geometry}
\usepackage{xcolor}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\definecolor{accent}{HTML}{C96442}
\definecolor{ink}{HTML}{1F1E1D}
\definecolor{muted}{HTML}{6F6D66}
\titleformat{\section}{\normalfont\large\bfseries\color{ink}}{}{0pt}{}
\titlespacing{\section}{0pt}{14pt}{4pt}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\pagestyle{plain}
\begin{document}
\begin{center}
{\LARGE\bfseries BloomShield --- defence script}\\[4pt]
{\color{muted} Senior Project midterm \textperiodcentered\ Effat University
\textperiodcentered\ Ahmad Balubaid, Mohammed Fouad, Faisal Alkhalili}\\[2pt]
{\color{muted}\small Slides 1--16 are the spoken presentation (about nine to ten minutes with
pauses). Slides 17--22 are reference slides: do not read them out, jump to them only if asked.}
\end{center}
{\color{accent}\hrule height 1pt}
"""]
for n in sorted(NOTES):
    title, cue, body = NOTES[n]
    parts.append(f"\\section{{Slide {n} \\textcolor{{accent}}{{\\textbar}} {esc(title)}}}")
    parts.append(f"{{\\color{{muted}}\\itshape {esc(cue)}}}\n\n{body_to_tex(body)}")
parts.append(r"\end{document}")

TEX.write_text("\n\n".join(parts), encoding="utf-8")
print("wrote", TEX)

for _ in range(2):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", TEX.name],
                       cwd=str(OUT_DIR), capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2500:])
        sys.exit(1)
print("compiled", OUT_DIR / "BloomShield_Defence_Script.pdf")

# tidy the LaTeX by-products, keeping one compiled PDF
for pat in ("*.aux", "*.log", "*.out", "*.toc"):
    for p in OUT_DIR.glob(pat):
        p.unlink()
