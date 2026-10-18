#!/usr/bin/env python3
"""Fill the team table on the Rabigh deck (slide 3 = index 2).

WHY THIS IS A SEPARATE SCRIPT
-----------------------------
The pristine template the founder uploaded lived only in the upload cache and was pruned, and it was
never committed (the first commit already contained the FILLED deck). So this updates the filled deck
in place instead of re-running the full fill. The change is confined to one slide - the team table and
the two expertise panels - so an in-place edit is exact.

LESSON FOR NEXT TIME: commit the source template into the repo the moment it arrives. A fill script
whose base file can vanish is not reproducible.

Team, as supplied by the founder:
  Ahmad Balubaid  - Leader / Feasibility
  Ahmad Hakeem    - AI / ML
  Mohammed Foad   - Hardware Engineer
  Faisal Khalili  - Business
That is four people, so the template's surplus fifth row is REMOVED rather than left blank - an empty
row reads as a missing member.
"""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Inches, Pt

DECK = Path("/root/bloomshield Latest/docs/pitch/BloomShield_ملف_رابغ_النهائي.pptx")
FONT = "IBM Plex Sans Arabic"
NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
BODY = RGBColor(0x1D, 0x2A, 0x3C)

prs = Presentation(str(DECK))
slide = prs.slides[2]


def IN(v):
    return Emu(v).inches if v is not None else 0.0


def _fmt(p, size=8.0, bold=False, color=BODY):
    p.alignment = PP_ALIGN.RIGHT
    p._p.get_or_add_pPr().set("rtl", "1")
    for r in p.runs:
        r.font.name = FONT
        rPr = r._r.get_or_add_rPr()
        for tag in ("cs", "ea"):
            for old in rPr.findall(f"{NS}{tag}"):
                rPr.remove(old)
            rPr.append(rPr.makeelement(f"{NS}{tag}", {"typeface": FONT}))
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color


def put_cell(cell, text, size=8.0):
    tf = cell.text_frame
    p = tf.paragraphs[0]
    if p.runs:
        p.runs[0].text = str(text)
        for r in p.runs[1:]:
            r._r.getparent().remove(r._r)
    else:
        p.text = str(text)
    _fmt(p, size=size)


# ---- the team table: col0 التفرغ | col1 الدور | col2 التخصص | col3 التواصل | col4 الاسم
team = [
    ("١٠٠ بالمئة خلال المعسكر", "قيادة المشروع · الجدوى والتحقق", "قيادة وجدوى فنية",
     "____ (يُكتب)", "Ahmad Balubaid"),
    ("١٠٠ بالمئة خلال المعسكر", "نماذج المخاطر والتعلّم الآلي", "ذكاء اصطناعي · تعلّم آلة",
     "____ (يُكتب)", "Ahmad Hakeem"),
    ("١٠٠ بالمئة خلال المعسكر", "الأجهزة والاستشعار", "هندسة أجهزة",
     "____ (يُكتب)", "Mohammed Foad"),
    ("١٠٠ بالمئة خلال المعسكر", "نموذج العمل والتسعير والسوق", "أعمال · نموذج تجاري",
     "____ (يُكتب)", "Faisal Khalili"),
]
tbl_shape = next(sh for sh in slide.shapes if sh.has_table)
tbl = tbl_shape.table
print("rows before:", len(tbl.rows), "| data rows:", len(tbl.rows) - 1)
for i, row in enumerate(team, start=1):
    for c, val in enumerate(row):
        put_cell(tbl.cell(i, c), val)
# four people -> drop the template's surplus fifth data row rather than leaving it empty
while len(tbl.rows) > len(team) + 1:
    tbl._tbl.remove(tbl.rows[len(tbl.rows) - 1]._tr)
print("rows after:", len(tbl.rows))


# ---- the two expertise panels: replace the lowest text box inside each panel
def _boxes_in(panel):
    pl, pt = IN(panel.left), IN(panel.top)
    pr, pb = pl + IN(panel.width), pt + IN(panel.height)
    out = []
    for shp in slide.shapes:
        if shp is panel or not shp.has_text_frame or shp.shape_type != MSO_SHAPE_TYPE.TEXT_BOX:
            continue
        if shp.left is None or shp.top is None:
            continue
        l, t = IN(shp.left), IN(shp.top)
        if l >= pl - 0.06 and l + IN(shp.width) <= pr + 0.06 and pt - 0.06 <= t < pb:
            out.append((t, shp))
    return [b for _, b in sorted(out)]


def panel(panel_shape, lines):
    boxes = _boxes_in(panel_shape)
    if not boxes:
        return
    target = boxes[-1]
    tf = target.text_frame
    tf.word_wrap = True
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if i == 0 and p.runs:
            p.runs[0].text = ln
            for r in p.runs[1:]:
                r._r.getparent().remove(r._r)
        else:
            p.text = ln
    for extra in tf.paragraphs[len(lines):]:
        extra._p.getparent().remove(extra._p)
    for p in tf.paragraphs:
        _fmt(p, size=8.5)


panels = [sh for sh in slide.shapes
          if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and IN(sh.top) > 4.9 and IN(sh.height) > 1.5]
panels.sort(key=lambda s: IN(s.left))
print("expertise panels found:", len(panels))
if len(panels) == 2:
    # right-hand panel (larger left) = خبرات موجودة لدينا ; left-hand = ما نحتاجه
    panel(panels[1], ["· قيادة المشروع والجدوى والتحقق",
                      "· تعلّم آلة ونمذجة السلاسل الزمنية",
                      "· هندسة أجهزة واستشعار",
                      "· نموذج الأعمال والتسعير والسوق"])
    panel(panels[0], ["· خبير تحلية: المدخل وDAF وSDI",
                      "· وصول إلى سجلات محطة تحت NDA",
                      "· دعم قانوني للاتفاقية"])

prs.save(str(DECK))
print("saved", DECK)
