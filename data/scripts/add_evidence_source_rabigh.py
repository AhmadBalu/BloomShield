#!/usr/bin/env python3
"""State the SOURCE for the evidence section on the Rabigh problem slide (slide 4 = index 3).

Two things prompted this:
  1. The template's own instruction on this box reads "الأدلة على وجود المشكلة   اختاروا ثم اذكروا
     المصدر" - choose the evidence type AND state the source. The boxes were ticked but no source was
     given, which is half the requirement.
  2. The founder has now done interviews, so "مقابلات" becomes ticked too.

SOURCES ARE THE LEDGERED ONES, NOTHING INVENTED:
  E28 - Shuqaiq (Red Sea, Aug 2021), RO production suspended, ~28% of daily production lost, pumping
        to Asir/Jazan cut 30%. Source: Desal. Water Treat. 252 (2022) review. Ledger grade A.
  E29 - Subsurface intakes act as intake and pretreatment (SDI down 75-90%, nearly all algae
        removed). Source: Missimer et al. 2013, Desalination 322:37-51 (KAUST WDRC),
        doi:10.1016/j.desal.2013.04.021. Ledger grade A.
  Interviews: the founder confirms meetings took place but has not named the counterparties, so the
        entity is left as a visible fill-me marker rather than invented.

BIDI NOTE: the citation string sits on its OWN paragraph that is entirely Latin, so it renders
left-to-right cleanly instead of being reordered by the surrounding Arabic. The Arabic line above it
carries only Arabic-Indic dates.

Base is the current deliverable (his latest upload plus the two updates already applied), so nothing
of his is lost. The section is appending, not replacing.
"""
from __future__ import annotations

import copy
from pathlib import Path

from pptx import Presentation
from pptx.text.text import _Paragraph
from pptx.util import Pt

DECK = Path("/root/BloomShield_Rabigh_Final_AR.pptx")
SOURCE_AR = "المصادر: مراجعة محكّمة لحادثة شقيق ٢٠٢١، ودراسة كاوست للمداخل، ومقابلات ميدانية (____ اكتبوا الجهة)."
SOURCE_LATIN = "Desal. Water Treat. 252 (2022)  ·  Desalination 322:37-51  ·  doi:10.1016/j.desal.2013.04.021"

prs = Presentation(str(DECK))
slide = prs.slides[3]

box = next((sh for sh in slide.shapes
            if sh.has_text_frame and "مقابلات" in sh.text_frame.text), None)
if box is None:
    raise SystemExit("ERROR: evidence checkbox box not found on slide 4 - refusing to guess")

tf = box.text_frame
print("before:", repr(tf.text))

# 1. interviews now happened -> tick it
for p in tf.paragraphs:
    for r in p.runs:
        if "☐ مقابلات" in r.text:
            r.text = r.text.replace("☐ مقابلات", "☑ مقابلات")

# 2. append the source, cloned from the checkbox paragraph so formatting is inherited
src_p = tf.paragraphs[0]
for text, size in ((SOURCE_AR, 8.0), (SOURCE_LATIN, 7.5)):
    new_p = copy.deepcopy(src_p._p)
    tf._txBody.append(new_p)
    para = _Paragraph(new_p, tf)
    if para.runs:
        para.runs[0].text = text
        for r in para.runs[1:]:
            r._r.getparent().remove(r._r)
    else:
        para.text = text
    for r in para.runs:
        r.font.size = Pt(size)

print("after :", repr(tf.text))
prs.save(str(DECK))
print("saved", DECK)
