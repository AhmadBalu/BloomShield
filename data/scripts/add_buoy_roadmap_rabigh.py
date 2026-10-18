#!/usr/bin/env python3
"""Add the Phase-2 hardware roadmap line (buoys / in-situ sensors) to the Rabigh deck.

Founder asked: "is there a place to say that in the future we could sell buoys with sensors etc like
for better accuracy?"

WHERE, AND WHY HERE. Two partial mentions already exist: slide 8 (index 8) المواد والمكونات says
"لا يوجد تصنيع · الحساس اختياري للعميل: 38 إلى 71 ألف ريال" - the sensor already priced as an
optional, customer-funded item - and slide 6 (index 6) says "شبكة استشعار اختيارية للمواقع بلا تغطية"
with Hardware/IoT left unticked. What is missing is the FUTURE REVENUE framing, and the slide whose
whole subject is scaling (المحور الرابع · التوسع) is where that belongs. Its second row already
carries the market ("محطات SWRO في السعودية والخليج") and the revenue ladder ("تدقيق مجاني ← اشتراك
شهري ← نسبة نجاح"), so the ladder is the natural home for a second revenue stream.

Framing constraint: the deck's positioning is software-only and no-capex, and slide 6 states
لا Hardware for the prototype. So the line is explicitly Phase 2 and optional - an add-on the customer
buys, not a change to the prototype. This is also what the project's own pipeline conclusion says
("if you want better numbers, add a daily sensor, not a bigger model").

Base is the founder's LATEST upload (it carries his own edits: Arabic member names and their
contacts), not the repo copy. The original upload is left untouched.
"""
from __future__ import annotations

import copy
from pathlib import Path

from pptx import Presentation

BASE = Path("/root/.hermes/cache/documents/doc_dcb8bd1a3aa8_BloomShield_Rabigh_Final_AR (5) (3).pptx")
OUT = Path("/root/BloomShield_Rabigh_Final_AR.pptx")

LINE = "المرحلة ٢: عوامات ومستشعرات في الموقع — دقة أعلى وإيراد إضافي."

prs = Presentation(str(BASE))
slide = prs.slides[9]                       # المحور الرابع · التوسع


def add_paragraph_like(shape, text, match):
    """Append a paragraph to `shape`, cloned from the paragraph containing `match` so every
    formatting property (font, size, colour, RTL flag, alignment) is inherited exactly."""
    tf = shape.text_frame
    for p in tf.paragraphs:
        if match in p.text:
            new_p = copy.deepcopy(p._p)
            tf._txBody.append(new_p)
            from pptx.text.text import _Paragraph
            para = _Paragraph(new_p, tf)
            if para.runs:
                para.runs[0].text = text
                for r in para.runs[1:]:
                    r._r.getparent().remove(r._r)
            else:
                para.text = text
            return True
    return False


target = None
for sh in slide.shapes:
    if sh.has_text_frame and "اشتراك شهري" in sh.text_frame.text:
        target = sh
        break
if target is None:
    raise SystemExit("ERROR: revenue-ladder panel not found on slide 9 - refusing to guess")

print("before:", repr(target.text_frame.text))
ok = add_paragraph_like(target, LINE, "اشتراك شهري")
print("appended:", ok)
print("after :", repr(target.text_frame.text))

prs.save(str(OUT))
print("wrote", OUT)
