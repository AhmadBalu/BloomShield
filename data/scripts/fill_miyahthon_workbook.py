#!/usr/bin/env python3
"""Fill slide 7 (احتياجات المشروع) of the MiyahThon bootcamp workbook.

Rebuilds from the pristine template every run:
    docs/templates/19 - BloomShield.pptx  ->  docs/Miyahthon/19 - BloomShield.pptx

Only slide 7 is touched. Cell text is written into the existing first run so the
template's font, size, alignment and RTL bidi are preserved. Values are kept
either fully Arabic or fully Latin per cell (never mixed) to avoid bidi reordering.
"""
import pathlib
import sys

from pptx import Presentation

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/templates/19 - BloomShield.pptx"
OUT = ROOT / "docs/Miyahthon/19 - BloomShield.pptx"

# --- slide 7 content ---------------------------------------------------------
# columns, RTL reading order: الفئة | الاحتياج | الكمية أو المواصفات | المصدر | موعد الاحتياج | الحالة
# shape ids per row, in that same order (verified from the template dump)
ROWS = [
    # (shape ids: category, need, spec, source, due, status)
    ((17, 15, 14, 13, 12, 11),
     ("بيانات", "عوامات رصد جودة المياه", "وصول لسجلات العوامات الساحلية", "NCEC", "20 نوفمبر", "قيد الطلب")),
    ((25, 23, 22, 21, 20, 19),
     ("بيانات", "بيانات الأمواج والرياح", "تغطية ساعية لتوقع المسار", "NCM", "12 نوفمبر", "مُقدَّم")),
    ((33, 31, 30, 29, 28, 27),
     ("بيانات", "سجل مأخذ المحطة", "من 12 إلى 24 شهراً", "محطة رابغ", "15 نوفمبر", "قيد الطلب")),
    ((41, 39, 38, 37, 36, 35),
     ("بيانات", "أقمار كوبرنيكوس البحرية", "تغطية يومية مجانية", "Copernicus", "من البداية", "متاح")),
    ((49, 47, 46, 45, 44, 43),
     ("أجهزة", "مستشعر كلوروفيل عند المأخذ", "اختياري، من 4 إلى 7 آلاف دولار", "مورد تجاري", "بعد المعسكر", "مؤجل")),
    ((57, 55, 54, 53, 52, 51),
     ("برمجيات", "خادم تشغيل النموذج واللوحة", "ثمانية جيجا، بايثون", "فريق المشروع", "10 نوفمبر", "متاح")),
    ((65, 63, 62, 61, 60, 59),
     ("خبرات", "مهندس تشغيل تحلية", "مراجعة 4 ساعات أسبوعياً", "محطة رابغ", "20 نوفمبر", "قيد التنسيق")),
]


def set_text(shape, value):
    """Write into the first run so font/size/colour/bidi survive; blank the rest."""
    tf = shape.text_frame
    para = tf.paragraphs[0]
    if not para.runs:
        para.add_run()
    para.runs[0].text = value
    for extra in para.runs[1:]:
        extra.text = ""
    # drop any additional paragraphs that were just placeholders
    for p in tf.paragraphs[1:]:
        for r in p.runs:
            r.text = ""


def main():
    if not SRC.exists():
        sys.exit(f"template missing: {SRC}")
    prs = Presentation(str(SRC))
    slide = prs.slides[6]  # slide 7, 1-based
    by_id = {sh.shape_id: sh for sh in slide.shapes}

    filled = 0
    for ids, values in ROWS:
        for sid, val in zip(ids, values):
            sh = by_id.get(sid)
            if sh is None:
                sys.exit(f"shape id {sid} not found on slide 7")
            set_text(sh, val)
            filled += 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print(f"wrote {OUT} ({filled} cells)")

    # --- verify against the SAVED file, not the in-memory objects -------------
    chk = Presentation(str(OUT))
    s7 = chk.slides[6]
    chk_by_id = {sh.shape_id: sh for sh in s7.shapes}
    problems = []
    for ids, values in ROWS:
        for sid, val in zip(ids, values):
            got = chk_by_id[sid].text_frame.text.strip()
            if got != val:
                problems.append(f"id {sid}: expected {val!r} got {got!r}")
    leftovers = [
        (sh.shape_id, sh.text_frame.text.strip())
        for sh in s7.shapes
        if sh.has_text_frame and sh.text_frame.text.strip() in {"--", "---"}
    ]
    print(f"verify: mismatches={len(problems)} leftover placeholders={len(leftovers)}")
    for p in problems:
        print("  MISMATCH", p)
    for sid, txt in leftovers:
        print(f"  LEFTOVER id={sid} {txt!r}")
    if problems or leftovers:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
