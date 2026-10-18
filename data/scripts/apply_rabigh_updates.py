#!/usr/bin/env python3
"""Apply the two pending updates to the founder's latest Rabigh deck ((5)(4)).

1. RE-ADD the Phase-2 hardware roadmap line on slide 9. His latest upload is derived from (5)(3), so
   the line added earlier is not in it; it has to be re-applied. Goes back into the revenue ladder
   panel ("تدقيق مجاني ← اشتراك شهري ← نسبة نجاح") - the scaling slide's revenue model, which is the
   right home for a second revenue stream.
2. TICK the technology box on slide 6: "☐ IoT" -> "☑ IoT (المرحلة ٢)", so the components/technology
   list matches the Phase-2 roadmap instead of contradicting it. The prototype claim is untouched -
   slide 6 still reads "Software + AI فقط. لا Hardware" and Hardware stays unticked, because the buoy
   is explicitly a later, optional, customer-funded add-on.

Both edits preserve the deck's own discipline: no contradiction of the software-only / no-capex
positioning, and no number invented (38-71k SAR for the optional sensor is already in the deck).

Base is the founder's latest upload, so his own edits (Arabic member names, contacts, and the
one-pager wording "حساب احتمال بدء الحالة (Onset)") survive. The original upload is left untouched.
Every changed paragraph is cloned from the paragraph it sits beside, so font, size, colour, RTL flag
and alignment are inherited rather than guessed.
"""
from __future__ import annotations

import copy
from pathlib import Path

from pptx import Presentation
from pptx.text.text import _Paragraph

BASE = Path("/root/.hermes/cache/documents/doc_ffcc6f791b19_BloomShield_Rabigh_Final_AR (5) (4).pptx")
OUT = Path("/root/BloomShield_Rabigh_Final_AR.pptx")

ROADMAP = "المرحلة ٢: عوامات ومستشعرات في الموقع — دقة أعلى وإيراد إضافي."

prs = Presentation(str(BASE))
changed = []

# ---------- 1. slide 9: re-apply the Phase-2 line to the revenue ladder ----------
s9 = prs.slides[9]
ladder = next((sh for sh in s9.shapes
               if sh.has_text_frame and "اشتراك شهري" in sh.text_frame.text), None)
if ladder is None:
    raise SystemExit("ERROR: revenue ladder panel not found on slide 9 - refusing to guess")
if "عوامات" not in ladder.text_frame.text:
    src_p = next(p for p in ladder.text_frame.paragraphs if "اشتراك شهري" in p.text)
    new_p = copy.deepcopy(src_p._p)
    ladder.text_frame._txBody.append(new_p)
    para = _Paragraph(new_p, ladder.text_frame)
    para.runs[0].text = ROADMAP
    for r in para.runs[1:]:
        r._r.getparent().remove(r._r)
    changed.append(f"slide 9 ladder += {ROADMAP!r}")
else:
    changed.append("slide 9 ladder already had the Phase-2 line")

# ---------- 2. slide 6: tick IoT as Phase 2 ----------
s6 = prs.slides[6]
tech = next((sh for sh in s6.shapes
             if sh.has_text_frame and "IoT" in sh.text_frame.text and "☐" in sh.text_frame.text), None)
if tech is None:
    raise SystemExit("ERROR: tech checkbox box not found on slide 6 - refusing to guess")
print("tech before:", repr(tech.text_frame.text))
for p in tech.text_frame.paragraphs:
    for r in p.runs:
        if "☐ IoT" in r.text:
            r.text = r.text.replace("☐ IoT", "☑ IoT (المرحلة ٢)")
            changed.append("slide 6 tech list: ☐ IoT -> ☑ IoT (المرحلة ٢)")
print("tech after :", repr(tech.text_frame.text))

prs.save(str(OUT))
for c in changed:
    print(" *", c)
print("wrote", OUT)
