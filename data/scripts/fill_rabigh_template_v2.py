#!/usr/bin/env python3
"""Fill the Rabigh camp template (الملف النهائي للمعسكر) with BloomShield content.  v2 — overlap fixed.

WHAT WAS WRONG IN v1 (found by RENDERING AND LOOKING, not by reading XML)
------------------------------------------------------------------------
1. **Text on top of text.** Each field panel carries BOTH a bold heading and a second grey hint line
   ("الفئة أو الجهة المتأثرة"), the hint sitting ~0.36 in below the panel top. v1 dropped the answer
   at a fixed 0.34 in offset - straight onto the hint. Fixed by changing strategy: the answer now
   REPLACES the grey hint line and that hint box is grown to fill the panel's remaining height, so
   nothing is ever added outside a panel and nothing can collide.
2. **Invisible text on the two navy banners.** v1 forced colour 001742 everywhere; those banners need
   light text, so the sentence rendered dark-on-dark. Formatting (colour, size) is now INHERITED from
   the run being replaced unless explicitly overridden.
3. Answers were wordier than the panels can hold; they are short by design now.

Method otherwise unchanged: nothing deleted or restyled; template layout, colours and headings
survive; checkbox lists re-written in place; placeholders replaced in place; font is the deck's own
IBM Plex Sans Arabic with the RTL paragraph flag and the complex-script font slot set.
"""
from __future__ import annotations

import math
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Inches, Pt

SRC = Path("/root/.hermes/cache/documents/doc_93df55c4db41_الملف النهائي لمعسكر رابغ (1).pptx")
OUT = Path("/root/bloomshield Latest/docs/pitch/BloomShield_ملف_رابغ_النهائي.pptx")
FONT = "IBM Plex Sans Arabic"
NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
BODY = RGBColor(0x1D, 0x2A, 0x3C)
TICK, BOX = "☑", "☐"

prs = Presentation(str(SRC))
S = prs.slides


def IN(v):
    return Emu(v).inches if v is not None else 0.0


def IN2(v):
    return Inches(v)


def _fmt(p, size=None, bold=None, color=None):
    """Right-align + RTL. Colour/size/bold only touched when explicitly given."""
    p.alignment = PP_ALIGN.RIGHT
    p._p.get_or_add_pPr().set("rtl", "1")
    for r in p.runs:
        r.font.name = FONT
        rPr = r._r.get_or_add_rPr()
        for tag in ("cs", "ea"):
            for old in rPr.findall(f"{NS}{tag}"):
                rPr.remove(old)
            rPr.append(rPr.makeelement(f"{NS}{tag}", {"typeface": FONT}))
        if size is not None:
            r.font.size = Pt(size)
        if bold is not None:
            r.font.bold = bold
        if color is not None:
            r.font.color.rgb = color


def put(shape, text, size=None, bold=None, color=None):
    """Replace a shape's text, KEEPING its first run's colour/size unless overridden."""
    tf = shape.text_frame
    p0 = tf.paragraphs[0]
    if p0.runs:
        p0.runs[0].text = text
        for r in p0.runs[1:]:
            r._r.getparent().remove(r._r)
    else:
        p0.text = text
    for extra in tf.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    tf.word_wrap = True
    _fmt(p0, size, bold, color)


def _boxes_in(panel, slide):
    """Every text box sitting inside this panel, top-down."""
    out = []
    pl, pt = IN(panel.left), IN(panel.top)
    pr, pb = pl + IN(panel.width), pt + IN(panel.height)
    for shp in slide.shapes:
        if shp is panel or not shp.has_text_frame or shp.shape_type != MSO_SHAPE_TYPE.TEXT_BOX:
            continue
        if shp.left is None or shp.top is None:
            continue
        l, t = IN(shp.left), IN(shp.top)
        if l >= pl - 0.06 and l + IN(shp.width) <= pr + 0.06 and pt - 0.06 <= t < pb:
            out.append((t, shp))
    return [b for _, b in sorted(out)]


def _fit(lines, width_in, avail_in, start=9.0):
    """Largest size from `start` downwards at which the wrapped lines fit the space."""
    for sz in (start, start - 0.5, start - 1, start - 1.5, start - 2, 7.0, 6.5):
        cpl = max(8, int(width_in / (0.0058 * sz)))          # IBM Plex Sans Arabic, empirical
        n = sum(max(1, math.ceil(len(ln) / cpl)) for ln in lines)
        if n * (0.0165 * sz + 0.025) <= avail_in:
            return sz
    return 6.5


def answer(panel, lines, start=9.0):
    """Write the answer INSIDE the panel: replace the grey hint line and grow it to fill the panel."""
    slide = panel.part.slide
    pb = IN(panel.top) + IN(panel.height)
    inner_w = IN(panel.width) - 0.20
    boxes = _boxes_in(panel, slide)
    if boxes:
        target = boxes[-1]                       # lowest box = the grey hint line
        t0 = IN(target.top)
        avail = max(pb - t0 - 0.06, 0.20)
        target.left = IN2(IN(panel.left) + 0.10)
        target.width = IN2(inner_w)
        target.height = IN2(avail)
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
        sz = _fit(lines, inner_w, avail, start)
        for p in tf.paragraphs:
            _fmt(p, size=sz, bold=False, color=BODY)
        return
    top = IN(panel.top) + 0.10
    avail = max(pb - top - 0.06, 0.20)
    sz = _fit(lines, inner_w, avail, start)
    tb = slide.shapes.add_textbox(IN2(IN(panel.left) + 0.10), IN2(top), IN2(inner_w), IN2(avail))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ln
        _fmt(p, size=sz, bold=False, color=BODY)


def fill_table(shape, values, size=8.5, start_row=1):
    tbl = shape.table
    for rr, row_vals in enumerate(values, start=start_row):
        if rr >= len(tbl.rows):
            break
        for cc, val in enumerate(row_vals):
            if val is None or cc >= len(tbl.columns):
                continue
            cell = tbl.cell(rr, cc)
            tf = cell.text_frame
            p = tf.paragraphs[0]
            if p.runs:
                p.runs[0].text = str(val)
                for r in p.runs[1:]:
                    r._r.getparent().remove(r._r)
            else:
                p.text = str(val)
            _fmt(p, size=size, bold=False, color=BODY)


def sh(i, j):
    return S[i].shapes[j]


# ================================================================= SLIDE 2 — TEAM
fill_table(sh(2, 7), [          # col0 التفرغ | col1 الدور | col2 التخصص | col3 التواصل | col4 الاسم
    ["كامل خلال المعسكر", "قيادة المشروع · الجدوى والتحقق", "قيادة وجدوى فنية",
     "____ (يُكتب)", "Ahmad Balubaid"],
    ["كامل خلال المعسكر", "نماذج المخاطر والتعلّم الآلي", "ذكاء اصطناعي · تعلّم آلة",
     "____ (يُكتب)", "Ahmad Hakeem"],
    ["كامل خلال المعسكر", "الأجهزة والاستشعار", "هندسة أجهزة",
     "____ (يُكتب)", "Mohammed Foad"],
    ["كامل خلال المعسكر", "نموذج العمل والتسعير والسوق", "أعمال · نموذج تجاري",
     "____ (يُكتب)", "Faisal Khalili"],
], size=8.0)
# the team is four people: drop the template's surplus fifth row rather than leave it empty
_t4 = sh(2, 7).table
_t4._tbl.remove(_t4.rows[5]._tr)
answer(sh(2, 8), ["· قيادة المشروع والجدوى والتحقق",
                  "· تعلّم آلة ونمذجة السلاسل الزمنية",
                  "· هندسة أجهزة واستشعار",
                  "· نموذج الأعمال والتسعير والسوق"], start=8.5)
answer(sh(2, 11), ["· خبير تحلية: المدخل وDAF وSDI",
                   "· وصول إلى سجلات محطة تحت NDA",
                   "· دعم قانوني للاتفاقية"], start=8.5)

# ================================================================= SLIDE 3 — PROBLEM
put(sh(3, 7), "الانفجار الطحلبي يوقف إنتاج التحلية عبر انسداد المعالجة الأولية، لا عبر تلف الأغشية.")
answer(sh(3, 9), ["مشغلو محطات التناضح العكسي في السعودية،",
                  "والمناطق المعتمدة عليها: عسير وجازان."], start=8.5)
answer(sh(3, 12), ["شقيق ٢٠٢١: خسارة ٢٨ بالمئة من الإنتاج اليومي،",
                   "وخفض الضخ إلى عسير وجازان ٣٠ بالمئة."], start=8.5)
put(sh(3, 15), f"{TICK} مالي       {TICK} تشغيلي       {BOX} بيئي       {TICK} جودة       "
               f"{BOX} كفاءة       {BOX} استدامة       {TICK} سلامة       {BOX} أخرى: ……", size=9.5)
put(sh(3, 17), f"{TICK} بيانات     {BOX} مقابلات     {TICK} دراسات     {BOX} تجربة ميدانية     "
               f"{BOX} جهة مستفيدة", size=9.5)
answer(sh(3, 19), ["القطاع بدأ يتحرك: تقرير ٢٠٢٥، وتجارب كاوست،",
                   "وورقة ٢٠٢٦ للخليج — لكن القرار عند",
                   "المدخل ما زال بلا دعم."], start=8.5)

# ================================================================= SLIDE 4 — SOLUTION
answer(sh(4, 8), ["طبقة قرار لتوقيت الاستجابة: نتوقّع ثم نقرّر.",
                  "برمجيات فقط، بلا أي جهاز جديد."], start=8.5)
answer(sh(4, 10), ["سجل المحطة ← سمات ← احتمال ←",
                   "قاعدة القرار ← إجراء ومهلة."], start=8.5)
answer(sh(4, 12), ["HistGB · قاعدة قرار · U-Net · ConvLSTM"], start=8.5)
answer(sh(4, 14), ["نبيع توقيت الاستجابة، ولا ندّعي",
                   "السيطرة على حمل التلوث."], start=8.5)
answer(sh(4, 16), ["القرار بين التوقع الجوي والمدخل",
                   "غير مخدوم اليوم."], start=8.5)
fill_table(sh(4, 19), [
    ["حكم المشغل اليدوي بلا دعم", "توقع موسمي عام بلا مهلة",
     "١٠ من ١٠ أحداث رئيسية مُلتقطة", "الأداء"],
    ["بلا تكلفة إضافية لكن بلا إنذار", "يحتاج أجهزة وشبكة استشعار",
     "بلا capex: نستخدم ما تملكه المحطة", "التكلفة"],
    ["يستهلك وقت المشغل", "لا يعطي قراراً",
     "عتبة محسوبة من نظرية القرار", "الكفاءة"],
    ["منهجية معلنة ونتائج سلبية منشورة", "لا تفصح عن فشلها",
     "نقيس على سجلات المحطة قبل أي ادعاء", "معيار آخر: الشفافية"],
], size=8.0)
_hb = sh(4, 19).table
for _c, _t in ((0, "البديل ٢: حكم يدوي"), (1, "البديل ١: توقع عام")):
    _p = _hb.cell(0, _c).text_frame.paragraphs[0]
    _p.text = _t
    _fmt(_p, size=8.5, bold=True)
for j in (25, 27, 29):
    _t = sh(4, j)
    put(_t, "☑ " + _t.text_frame.text.replace("☐ ", ""), size=9.5)
for j in (21, 23):
    _t = sh(4, j)
    put(_t, "☐ " + _t.text_frame.text.replace("☑ ", ""), size=9.5)
answer(sh(4, 30), ["نموذج عامل + نتائج مُقاسة على بيانات",
                   "عامة مجانية + لوحة عرض."], start=8.5)
answer(sh(4, 33), ["نموذج onset مُقاس (AUC 0.899)",
                   "+ خط بيانات + لوحة ويب."], start=8.5)
put(sh(4, 36), "٦٠ بالمئة", size=12.0, bold=True)

# ================================================================= SLIDE 5 — CUSTOMER
answer(sh(5, 8), ["مهندس تشغيل المدخل في غرفة التحكم."], start=8.5)
answer(sh(5, 11), ["مشغل المحطة: المسؤول عن تكلفة التشغيل."], start=8.5)
answer(sh(5, 14), ["مدير التشغيل أو الأصول في المحطة."], start=8.5)
answer(sh(5, 18), ["توقيت أفضل: خسارة إنتاج أقل، وغسيل",
                   "كيميائي أقل، وبلا إنفاق رأسمالي."], start=8.5)
put(sh(5, 21), f"{TICK} خفض تكلفة    {BOX} توفير مياه    {TICK} رفع كفاءة    "
               f"{TICK} تقليل وقت    {TICK} تحسين جودة", size=9.5)
answer(sh(5, 27), ["· الوصول إلى سجلات المحطة",
                   "· لا مستشعر TEP — نستخدم بدائل",
                   "· معايرة التكاليف تحتاج بيانات محطة"], start=8.5)
fill_table(sh(5, 25), [
    ["الهدف: طلب ١٢ إلى ٢٤ شهراً من السجلات", "لا يوجد تواصل بعد",
     "مشغلو محطات SWRO في السعودية"],
    ["لا خطوة بعد", "مراجعة مكتبية", "باحثو ورقة ٢٠٢٦ (الخليج وخليج عمان)"],
], size=8.0)

# ================================================================= SLIDE 6 — FEASIBILITY
answer(sh(6, 8), ["أن إشارة توقيت الاستجابة تُحسّن قرار",
                  "التشغيل على سجلات المحطة نفسها."], start=8.5)
answer(sh(6, 10), ["① قراءة السجل  ② حساب الاحتمال",
                   "③ قاعدة القرار  ④ تنبيه ومهلة."], start=8.5)
answer(sh(6, 12), ["Software + AI فقط. لا Hardware.",
                   "شبكة استشعار اختيارية للمواقع بلا تغطية."], start=8.5)
put(sh(6, 14), f"{BOX} Hardware      {TICK} Software      {TICK} AI\n"
               f"{BOX} IoT      {BOX} مواد      {BOX} أجهزة      {BOX} أخرى: ……", size=9.0)
fill_table(sh(6, 17), [
    ["AUC 0.899 على بيانات عامة", "٠٫٨٥ أو أعلى", "قوة التمييز (AUC)"],
    ["Precision 73.9% / Recall 61.5%", "٠٫٧٠ و٠٫٦٠ أو أعلى", "الدقة عند العتبة"],
    ["١٠ من ١٠ أحداث، وسيط ١٠ أيام", "٧ أيام أو أكثر", "المهلة الزمنية"],
    ["٠٫٥٤٥ مقابل ٠٫٦١٤ (baseline)", "نُبلّغ عن الفشل إن وُجد", "النتيجة السلبية"],
], size=8.0)
answer(sh(6, 19), ["تدقيق رجعي على ١٢ إلى ٢٤ شهراً من سجلات",
                   "محطة واحدة، بتقسيم زمني صارم."], start=8.5)
answer(sh(6, 21), ["· لا بيانات محطة بعد — الخطر الأول",
                   "· لا مستشعر TEP، نستخدم بدائل",
                   "· معايرة التكاليف تحتاج سجلات المحطة"], start=8.5)

# ================================================================= SLIDE 7 — DIAGRAM
put(sh(7, 8), "① سجل المحطة (عكارة، SDI، CIP، الجرعات)\n"
              "② محرّك السمات (فترات، متوسطات، انحدارات)\n"
              "③ نموذج المخاطر (HistGradientBoosting)\n"
              "④ قاعدة القرار (cost-loss)\n"
              "⑤ الاستجابات الخمس الصناعية\n"
              "⑥ التنبيه والمهلة للمشغل", size=10.5, bold=True)
fill_table(sh(7, 10), [
    ["يقرأ العكارة وSDI وأحداث الغسيل يومياً", "سجل المحطة اليومي", None],
    ["يبني الفترات والمتوسطات والانحدارات", "محرّك السمات", None],
    ["يحسب احتمال onset في الأيام القادمة", "نموذج المخاطر", None],
    ["يحوّل الاحتمال إلى «نفّذ أو انتظر»", "قاعدة القرار", None],
    ["يقترح الإجراء من قائمة الصناعة الخمس", "طبقة الاستجابات", None],
    ["يُظهر التنبيه والإجراء والمهلة", "لوحة التنبيه", None],
], size=8.0)
answer(sh(7, 12), ["الماء وبيانات المحطة"], start=8.0)
answer(sh(7, 15), ["بناء السمات ← نموذج ← قرار"], start=8.0)
answer(sh(7, 18), ["تنبيه ومهلة وإجراء"], start=8.0)

# ================================================================= SLIDE 8 — EXECUTION
fill_table(sh(8, 8), [            # col0 المحطة | 6..1 أسابيع | col7 المسؤول | col8 المرحلة
    ["الوصول إلى البيانات + تدقيق مجاني", "", "", "", "", "✓", "✓", "قائد الفريق", "المرحلة ١: البيانات"],
    ["معايرة التكاليف وعتبة المحطة", "", "", "✓", "✓", "", "", "فريق النمذجة", "المرحلة ٢: المعايرة"],
    ["اختبار مسبق التسجيل: نجاح أو null", "", "✓", "", "", "", "", "الفريق كاملاً", "المرحلة ٣: التحقق"],
    ["عرض النتائج وقرار pilot", "✓", "", "", "", "", "", "قائد الفريق", "المرحلة ٤: القرار"],
], size=8.0)
for j, txt in ((10, ["حوسبة فقط — لا أجهزة"]),
               (12, ["لا يحتاج مختبراً"]),
               (14, ["CMEMS مجانية · Python وPyTorch"]),
               (16, ["نمذجة · بيانات · عمليات تحلية (ناقص)"]),
               (18, ["محطة شريكة · جهة أكاديمية"]),
               (20, ["تعريف بمشغل · دعم قانوني · موجه أكاديمي"])):
    answer(sh(8, j), txt, start=8.0)
put(sh(8, 22), "٦ أسابيع حتى نموذج قابل للاختبار", size=10.5, bold=True)
put(sh(8, 24), "٦٠٠ إلى ٢٣٠٠ ريال (حوسبة فقط)", size=10.5, bold=True)

# ================================================================= SLIDE 9 — VIABILITY
for j, txt in ((8, ["تدقيق مجاني ← اشتراك شهري ← نسبة نجاح"]),
               (10, ["مشغل المحطة: مقابل توقيت يحمي الإنتاج"]),
               (12, ["بلا capex على المعالجة — اشتراك فقط"]),
               (14, ["محطات SWRO في السعودية والخليج"]),
               (16, ["أي محطة لها سجل عكارة يومي"]),
               (18, ["اتفاقية سرية — لا اعتماد تنظيمي للمياه"])):
    answer(sh(9, j), txt, start=8.0)
fill_table(sh(9, 21), [
    ["طلب NDA + تدقيق مجاني كبوابة", "تجاري", "غياب الوصول إلى سجلات المحطة"],
    ["نستخدم بدائل ونُعلن الحد", "فني", "لا مستشعر TEP للقياس المباشر"],
    ["نحسب العتبة من سجلات المحطة", "تجاري", "معايرة التكاليف تحتاج بيانات"],
], size=8.0)
answer(sh(9, 23), ["خسائر إنتاج أقل، وإمداد أكثر",
                   "استقراراً للمناطق المعتمدة على التحلية."], start=8.0)
for j, txt in ((27, ["لا نبيع توقعاً، بل قراراً"]),
               (29, ["كل رقم مُقاس أو موسوم"]),
               (31, ["بلا capex: نستخدم ما تملكه المحطة"])):
    answer(sh(9, j), txt, start=8.0)

# ================================================================= SLIDE 10 — ONE PAGER
put(sh(10, 7), "الانفجار الطحلبي يوقف إنتاج المحطة عبر انسداد المعالجة الأولية، لا تلف الأغشية.")
answer(sh(10, 9), ["طبقة قرار لتوقيت الاستجابة:",
                   "نتوقّع ثم نقرّر — برمجيات فقط."], start=8.5)
answer(sh(10, 12), ["مهندس تشغيل المدخل في محطة",
                    "تحلية بالتناضح العكسي."], start=8.5)
answer(sh(10, 15), ["١. خسارة إنتاج أقل",
                    "٢. غسيل كيميائي أقل",
                    "٣. بلا إنفاق رأسمالي"], start=8.5)
put(sh(10, 18), "١. قراءة سجل المحطة\n٢. حساب احتمال onset\n٣. تنبيه بإجراء ومهلة", size=9.0)
put(sh(10, 21), f"{BOX} مواد ومكونات      {BOX} مختبرات\n"
                f"{TICK} برمجيات وبيانات      {TICK} خبراء      {TICK} جهات للاختبار", size=9.0)
answer(sh(10, 24), ["٦٠٠ إلى ٢٣٠٠ ريال", "(حوسبة فقط)"], start=9.0)
for j, txt in ((30, ["قرار لا توقع"]),
               (32, ["شفافية كاملة"]),
               (34, ["بلا capex"])):
    answer(sh(10, j), txt, start=9.0)

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print("wrote", OUT)
