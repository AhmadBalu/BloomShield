#!/usr/bin/env python3
"""Fill slides 6 and 7 of the MiyahThon bootcamp workbook.

Slide 6 — خارطة الطريق (5 phases: name / goal / need / expected output)
Slide 7 — احتياجات المشروع (7-row needs table)

Rebuilds from the pristine template every run:
    docs/templates/19 - BloomShield.pptx  ->  docs/Miyahthon/19 - BloomShield.pptx

No other slide is touched. Text is written into the existing first run so the
template's font, size, alignment and RTL bidi are preserved. Values are kept
either fully Arabic or fully Latin per cell (never mixed): a Latin token inside an
RTL string reorders, and a leading digit jumps to the end of the line.
"""
import pathlib
import sys

from pptx import Presentation

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/templates/19 - BloomShield.pptx"
OUT = ROOT / "docs/Miyahthon/19 - BloomShield.pptx"

# --- slide 6: the five phases ------------------------------------------------
# Boxes are 2.0in x 0.26in at 12pt with shrink-to-fit, so each value stays short
# (~25 chars) to remain legible. Columns run right-to-left: phase 1 rightmost.
PHASES = [
    # (ids: phase name, الهدف, الاحتياج, المخرج المتوقع), (values...)
    # Public data only: no plant intake record is assumed anywhere.
    ((63, 66, 68, 70), ("تثبيت النطاق والبيانات", "قفل النطاق على البيانات العامة",
                        "حساب الأرصاد وسجلات العوامات", "طلب بيانات رسمي")),
    ((53, 56, 58, 60), ("سلسلة كلوروفيل متصلة", "هدف تعلّم من بيانات عامة",
                        "منتجات كوبرنيكوس البحرية", "سلسلة يومية متصلة")),
    ((43, 46, 48, 50), ("طبقة القرار والتكلفة", "تحويل الاحتمال إلى قرار",
                        "تكلفة الإنذار والخسارة", "عتبة القرار ومحاكاة")),
    ((33, 36, 38, 40), ("نموذج تجريبي يعمل", "تدريب النموذج وتقييمه بصدق",
                        "فيزياء المحيط والرياح", "دقة مع خط أساس")),
    ((23, 26, 28, 30), ("التسليم والعرض النهائي", "تقديم نتيجة مقاسة",
                        "مراجعة المرشد والعرض", "عرض وتقرير أثر")),
]

# --- slide 7: the needs table ------------------------------------------------
# columns, RTL reading order: الفئة | الاحتياج | الكمية أو المواصفات | المصدر | موعد الاحتياج | الحالة
ROWS = [
    ((17, 15, 14, 13, 12, 11),
     ("بيانات", "عوامات رصد جودة المياه", "وصول لسجلات العوامات الساحلية", "NCEC", "20 نوفمبر", "قيد الطلب")),
    ((25, 23, 22, 21, 20, 19),
     ("بيانات", "بيانات الأمواج والرياح", "تغطية ساعية لتوقع المسار", "NCM", "12 نوفمبر", "مُقدَّم")),
    ((33, 31, 30, 29, 28, 27),
     ("بيانات", "كلوروفيل من كوبرنيكوس", "سلسلة يومية متصلة", "Copernicus", "15 نوفمبر", "قيد المعالجة")),
    ((41, 39, 38, 37, 36, 35),
     ("بيانات", "فيزياء المحيط والأملاح", "عقد كامل من السجلات", "Copernicus", "متاح", "متاح")),
    ((49, 47, 46, 45, 44, 43),
     ("أجهزة", "مستشعر كلوروفيل عند المأخذ", "اختياري، من 4 إلى 7 آلاف دولار", "مورد تجاري", "بعد المعسكر", "مؤجل")),
    ((57, 55, 54, 53, 52, 51),
     ("برمجيات", "خادم تشغيل النموذج واللوحة", "ثمانية جيجا، بايثون", "فريق المشروع", "10 نوفمبر", "متاح")),
    ((65, 63, 62, 61, 60, 59),
     ("خبرات", "مهندس تشغيل تحلية", "مراجعة 4 ساعات أسبوعياً", "محطة رابغ", "20 نوفمبر", "قيد التنسيق")),
]

PLACEHOLDERS = {"--", "---"}


def set_text(shape, value):
    """Write into the first run so font/size/colour/bidi survive; blank the rest."""
    tf = shape.text_frame
    para = tf.paragraphs[0]
    if not para.runs:
        para.add_run()
    para.runs[0].text = value
    for extra in para.runs[1:]:
        extra.text = ""
    for p in tf.paragraphs[1:]:
        for r in p.runs:
            r.text = ""


def fill(slide, groups):
    by_id = {sh.shape_id: sh for sh in slide.shapes}
    n = 0
    for ids, values in groups:
        for sid, val in zip(ids, values):
            sh = by_id.get(sid)
            if sh is None:
                sys.exit(f"shape id {sid} not found")
            set_text(sh, val)
            n += 1
    return n


def verify(path):
    prs = Presentation(str(path))
    problems = []
    for slide_no, groups in ((6, PHASES), (7, ROWS)):
        slide = prs.slides[slide_no - 1]
        by_id = {sh.shape_id: sh for sh in slide.shapes}
        for ids, values in groups:
            for sid, val in zip(ids, values):
                got = by_id[sid].text_frame.text.strip()
                if got != val:
                    problems.append(f"slide {slide_no} id {sid}: expected {val!r} got {got!r}")
        for sh in slide.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip() in PLACEHOLDERS:
                problems.append(f"slide {slide_no} leftover id={sh.shape_id}")
    return problems


def main():
    if not SRC.exists():
        sys.exit(f"template missing: {SRC}")
    prs = Presentation(str(SRC))
    total = fill(prs.slides[5], PHASES) + fill(prs.slides[6], ROWS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print(f"wrote {OUT} ({total} fields)")

    problems = verify(OUT)
    print(f"verify: {len(problems)} problem(s)")
    for p in problems:
        print("  ", p)
    if problems:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
