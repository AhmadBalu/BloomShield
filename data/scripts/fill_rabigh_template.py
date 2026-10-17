#!/usr/bin/env python3
"""Fill the Rabigh camp template (الملف النهائي للمعسكر) with BloomShield content.

DESIGN RULES OBSERVED
---------------------
* Nothing is deleted or restyled. Each field in the template is a light panel (AUTO_SHAPE) with a
  small grey heading (TEXT_BOX) inside it. The answer is ADDED as a text box inside the panel,
  below its heading, so the template's own layout, colours and headings survive untouched.
* Checkbox lists are re-written in place with the chosen boxes ticked.
* Placeholder lines ("…… ٪", "…… أسبوع", "…… ريال") are replaced in place.
* Font is matched to the deck's own: IBM Plex Sans Arabic, RTL paragraph flag set, right-aligned.
* BIDI: no hyphen between digits (Arabic word "إلى" instead), no ≥/≤, Arabic-Indic numerals inside
  Arabic sentences, and technical metrics kept as pure-Latin tokens.

NOT INVENTED: no team member names, phone numbers or email addresses appear anywhere in the source
material, so those cells carry an explicit fill-me marker instead of a guess.
"""
from __future__ import annotations

import copy
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Inches, Pt

SRC = Path("/root/.hermes/cache/documents/doc_93df55c4db41_الملف النهائي لمعسكر رابغ (1).pptx")
OUT = Path("/root/bloomshield Latest/docs/pitch/BloomShield_ملف_رابغ_النهائي.pptx")
FONT = "IBM Plex Sans Arabic"
INK = RGBColor(0x00, 0x17, 0x42)
BODY = RGBColor(0x1D, 0x2A, 0x3C)
TICK = "☑"
BOX = "☐"

prs = Presentation(str(SRC))
S = prs.slides


# ----------------------------------------------------------------- helpers
def _rtl(p):
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1")


def _style(p, size, bold=False, color=BODY):
    p.alignment = PP_ALIGN.RIGHT
    _rtl(p)
    for r in p.runs:
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        # Arabic needs the complex-script font slot too, or renderers pick a fallback
        rPr = r._r.get_or_add_rPr()
        ns = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        for tag in ("cs", "ea"):
            for old in rPr.findall(f"{ns}{tag}"):
                rPr.remove(old)
            rPr.append(rPr.makeelement(f"{ns}{tag}", {"typeface": FONT}))


def replace_text(shape, text, size=None, bold=None, color=None):
    """Overwrite a shape's text while KEEPING its first run's formatting as the base."""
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
    _style(p0, size or (p0.runs[0].font.size.pt if p0.runs and p0.runs[0].font.size else 10.5),
           bold if bold is not None else False, color or BODY)
    tf.word_wrap = True


def panel_text(slide, panel, lines, size=9.0, top_pad=0.34, color=BODY):
    """Add a text box INSIDE a panel, below its heading."""
    L, T = panel.left, panel.top
    W, H = panel.width, panel.height
    tb = slide.shapes.add_textbox(Emu(int(L + Inches(0.09))), Emu(int(T + Inches(top_pad))),
                                 Emu(int(W - Inches(0.18))), Emu(int(H - Inches(top_pad + 0.06))))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ln
        _style(p, size, False, color)
    return tb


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
            _style(p, size, False, BODY)


def sh(i, j):
    return S[i].shapes[j]


# ================================================================= SLIDE 2 — TEAM
fill_table(sh(2, 7), [
    # col0 التفرغ ٪ | col1 الدور | col2 التخصص | col3 التواصل | col4 الاسم   (col5 = القالب)
    ["٪١٠٠ خلال المعسكر", "قيادة المشروع، النمذجة، منهجية التحقق، العرض", "علوم حاسب · تعلّم آلة",
     "____ (يُكتب)", "____ (يُكتب)"],
    ["٪١٠٠ خلال المعسكر", "هندسة البيانات: خط أنابيب CMEMS وFWC والتحقق", "علوم حاسب · بيانات",
     "____ (يُكتب)", "____ (يُكتب)"],
    ["٪١٠٠ خلال المعسكر", "النماذج المكانية العميقة: U-Net وConvLSTM", "علوم حاسب · رؤية حاسوبية",
     "____ (يُكتب)", "____ (يُكتب)"],
    ["٪١٠٠ خلال المعسكر", "الواجهة واللوحة: Next.js وStreamlit", "علوم حاسب · تطوير واجهات",
     "____ (يُكتب)", "____ (يُكتب)"],
    ["٪١٠٠ خلال المعسكر", "البحث والتوثيق وسجل الأدلة والتمويل", "علوم حاسب · بحث",
     "____ (يُكتب)", "____ (يُكتب)"],
])
panel_text(S[2], sh(2, 8), [
    "· نمذجة السلاسل الزمنية على سجلات محطات حقيقية (AUC 0.899 على بيانات عامة)",
    "· خط أنابيب بيانات مجاني بالكامل: CMEMS وFWC وSCCOOS",
], size=8.5)
panel_text(S[2], sh(2, 11), [
    "· خبير تحلية (عمليات مدخل، DAF، SDI) — لا يوجد في الفريق",
    "· وصول مباشر إلى سجلات محطة تحت NDA",
    "· دعم قانوني لاتفاقية السرية",
], size=8.5)

# ================================================================= SLIDE 3 — PROBLEM
replace_text(sh(3, 7),
             "الانفجار الطحلبي يوقف الإنتاج عند مدخل محطة التناضح العكسي عبر انسداد أنظمة المعالجة "
             "الأولية، لا عبر تلف الأغشية.", size=10.0, bold=True, color=INK)
panel_text(S[3], sh(3, 9), [
    "مشغلو محطات التحلية بالتناضح العكسي في السعودية (SWCC/SWA والمشغلون الخاصون)،",
    "والمناطق التي تعتمد على إمدادها: عسير وجازان نموذجاً.",
], size=8.5)
panel_text(S[3], sh(3, 12), [
    "شقيق، البحر الأحمر، أغسطس ٢٠٢١: تعليق كامل لنظام الإنتاج، وفقدان نحو ٪٢٨ من",
    "الإنتاج اليومي، وخفض الضخ إلى عسير وجازان بنسبة ٪٣٠.",
    "نموذج الخسارة التقديري: نحو ٨٩٧ ألف ريال للحدث غير المستعد.",
], size=8.0)
replace_text(sh(3, 15),
             f"{TICK} مالي       {TICK} تشغيلي       {BOX} بيئي       {TICK} جودة       "
             f"{BOX} كفاءة       {BOX} استدامة       {TICK} سلامة       {BOX} أخرى: ……",
             size=9.5)
replace_text(sh(3, 17),
             f"{TICK} بيانات     {BOX} مقابلات     {TICK} دراسات     {BOX} تجربة ميدانية     "
             f"{BOX} جهة مستفيدة",
             size=9.5)
panel_text(S[3], sh(3, 19), [
    "لأن القطاع بدأ يتحرك: تقرير هيئة المياه السعودية عن تطبيقات الذكاء الاصطناعي (٢٠٢٥)،",
    "وتجارب كاوست، وورقة ٢٠٢٦ للتنبؤ بالانفجارات في الخليج العربي وخليج عمان —",
    "لكن القرار عند المدخل ما زال بلا دعم قرار.",
], size=8.0)

# ================================================================= SLIDE 4 — SOLUTION
panel_text(S[4], sh(4, 8), [
    "طبقة قرار لتوقيت الاستجابة عند مدخل محطة التحلية: نتوقّع ثم نقرّر.",
    "برمجيات فقط، وبلا أي جهاز جديد على مسار المعالجة.",
], size=8.5)
panel_text(S[4], sh(4, 10), [
    "① سجل المحطة اليومي يُحوّل إلى سمات ← ② نموذج مخاطر يحسب الاحتمال ←",
    "③ قاعدة القرار (cost-loss) تحوّل الاحتمال إلى «نفّذ أو انتظر» ← ④ إجراء مقترح ومهلة زمنية.",
], size=8.5)
panel_text(S[4], sh(4, 12), [
    "HistGradientBoosting للنموذج الزمني · قاعدة عتبة من نظرية القرار ·",
    "U-Net لخرائط الانفجار وConvLSTM للخريطة التالية · بيانات CMEMS المجانية.",
], size=8.0)
panel_text(S[4], sh(4, 14), [
    "· نبيع توقيت الاستجابة والخسارة المُتجنّبة، ولا ندّعي السيطرة على حمل التلوث.",
    "· العتبة تأتي من قاعدة قرار محسوبة، لا من رقم مُختار يدوياً.",
    "· منهجية مُعلنة بالكامل، بما فيها النتائج السلبية التي كشفناها بأنفسنا.",
], size=8.0)
panel_text(S[4], sh(4, 16), [
    "القرار الواقع بين التوقع الجوي والمدخل غير مخدوم اليوم: التوقع موجود،",
    "والقرار يُتخذ بالحكم الشخصي بلا دعم. هذا الفراغ هو موقعنا.",
], size=8.0)
fill_table(sh(4, 19), [
    # col0 = البديل 2 | col1 = البديل 1 | col2 = حلّنا | col3 = المعيار
    ["حكم المشغل اليدوي بلا دعم قرار", "توقع موسمي عام بلا مهلة زمنية",
     "نتيجة مُقاسة على بيانات عامة: 10 من 10 أحداث رئيسية مُلتقطة", "الأداء"],
    ["بلا تكلفة إضافية لكن بلا إنذار", "يحتاج أجهزة وشبكة استشعار",
     "بلا capex: نستخدم ما تملكه المحطة", "التكلفة"],
    ["يستهلك وقت المشغل", "لا يعطي قراراً",
     "يخفض الإنذارات الكاذبة ويحدّد العتبة رقمياً", "الكفاءة"],
    ["نقيس الأداء على سجلات المحطة قبل أي ادعاء", "", "منهجية معلنة ونتائج سلبية منشورة",
     "معيار آخر: الشفافية"],
], size=8.0)
# name the two alternatives in the comparison header (template ships them as "البديل 1: ……")
_hb = sh(4, 19).table
for _c, _t in ((0, "البديل ٢: حكم المشغل اليدوي"), (1, "البديل ١: توقع موسمي عام")):
    _p = _hb.cell(0, _c).text_frame.paragraphs[0]
    _p.text = _t
    _style(_p, 8.5, True, INK)

for j in (25, 27, 29):        # نموذج / تجربة / نتائج أولية
    tb = sh(4, j)
    replace_text(tb, "☑ " + tb.text_frame.text.replace("☐ ", ""), size=9.5, bold=True, color=INK)
for j in (21, 23):            # فكرة / تصميم stay unticked
    replace_text(sh(4, j), "☐ " + sh(4, j).text_frame.text.replace("☑ ", ""), size=9.5)
panel_text(S[4], sh(4, 30), [
    "نموذج عامل + نتائج مُقاسة على بيانات عامة مجانية + لوحة عرض،",
    "مع تدقيق مسبق التسجيل لكل خطوة.",
], size=8.5)
panel_text(S[4], sh(4, 33), [
    "نموذج onset مُقاس (AUC 0.899، 10 من 10 أحداث رئيسية)، خط أنابيب بيانات،",
    "لوحة ويب، وسجل أدلة موثّق.",
], size=8.5)
replace_text(sh(4, 36), "٪٦٠  ", size=12.0, bold=True, color=INK)

# ================================================================= SLIDE 5 — CUSTOMER
panel_text(S[5], sh(5, 8), [
    "مهندس تشغيل المدخل في غرفة التحكم — من يقرر تشغيل أو تجاوز المعالجة الأولية.",
], size=8.5)
panel_text(S[5], sh(5, 11), [
    "مشغل المحطة (SWCC/SWA أو مشغل خاص)، لأنه المسؤول تجارياً عن تكلفة التشغيل والجاهزية.",
], size=8.5)
panel_text(S[5], sh(5, 14), [
    "مدير التشغيل أو الأصول في المحطة، بالتنسيق مع إدارة المخاطر.",
], size=8.5)
panel_text(S[5], sh(5, 18), [
    "توقيت أفضل للاستجابة نفسها: خسارة إنتاج أقل، وتكرار أقل لعمليات الغسيل الكيميائي،",
    "وبلا إنفاق رأسمالي على المعالجة.",
], size=8.5)
replace_text(sh(5, 21),
             f"{TICK} خفض تكلفة    {BOX} توفير مياه    {TICK} رفع كفاءة    {TICK} تقليل وقت    "
             f"{TICK} تحسين جودة",
             size=9.5)
panel_text(S[5], sh(5, 27), [
    "· الحاجة إلى سجلات المحطة تحت NDA قبل أي قياس حقيقي",
    "· لا يوجد مستشعر TEP — نستخدم بدائل ونُعلن ذلك",
    "· معايرة التكاليف تحتاج بيانات محطة واحدة",
], size=8.0)
fill_table(sh(5, 25), [
    ["لا يوجد بعد — الهدف: SWCC/SWA ومشغل خاص", "لا يوجد دليل تواصل بعد", "مشغلو محطات SWRO في السعودية"],
    ["قائمة أولية للأهداف", "مراجعة مكتبية", "ورقة 2026 للتنبؤ في الخليج وخليج عمان"],
], size=8.0)

# ================================================================= SLIDE 6 — FEASIBILITY
panel_text(S[6], sh(6, 8), [
    "أن إشارة توقيت الاستجابة تُحسّن قرار التشغيل على سجلات المحطة نفسها،",
    "مقارنةً بالحكم اليدوي الحالي.",
], size=8.5)
panel_text(S[6], sh(6, 10), [
    "① قراءة سجل المحطة اليومي (عكارة، SDI، CIP، الجرعات)  ② حساب احتمال onset",
    "③ تطبيق قاعدة القرار وإخراج عتبة خاصة بالمحطة  ④ تنبيه + إجراء + مهلة.",
], size=8.0)
panel_text(S[6], sh(6, 12), [
    "Software + AI فقط. لا Hardware. شبكة استشعار اختيارية للمواقع التي لا تملك",
    "أي تغطية قياس (إضافة منفصلة).",
], size=8.0)
replace_text(sh(6, 14),
             f"{BOX} Hardware      {TICK} Software      {TICK} AI\n"
             f"{BOX} IoT      {BOX} مواد      {BOX} أجهزة      {BOX} أخرى: ……",
             size=9.0)
fill_table(sh(6, 17), [
    ["AUC 0.899 على بيانات عامة", "0.85 أو أعلى", "قوة التمييز (AUC)"],
    ["Precision 73.9% وRecall 61.5%", "70% أو أعلى / 60% أو أعلى", "الدقة عند عتبة القرار"],
    ["10 من 10 أحداث رئيسية، وسيط 10 أيام (2 إلى 30)", "7 أيام أو أكثر", "المهلة الزمنية"],
    ["0.545 مقابل 0.614 baseline — no-skill معلن", "نُبلّغ عن الفشل إن وُجد", "النتيجة السلبية"],
], size=8.0)
panel_text(S[6], sh(6, 19), [
    "تدقيق رجعي (retrospective) على ١٢ إلى ٢٤ شهراً من سجلات محطة واحدة تحت NDA،",
    "بتقسيم زمني صارم: تدريب على الماضي واختبار على فترة لم يرها النموذج.",
], size=8.0)
panel_text(S[6], sh(6, 21), [
    "· لا توجد أي بيانات محطة حتى الآن — هذا هو الخطر الأول",
    "· لا يوجد مستشعر TEP، والحل يستخدم بدائل",
    "· معايرة تكاليف الإنذار الكاذب والحدث الحقيقي تحتاج سجلات المحطة",
], size=8.0)

# ================================================================= SLIDE 7 — DIAGRAM
replace_text(sh(7, 8),
             "① سجل المحطة (عكارة، SDI، CIP، الجرعات)\n"
             "② محرّك السمات (فترات، متوسطات، انحدارات، فجوات)\n"
             "③ نموذج المخاطر (HistGradientBoosting)\n"
             "④ قاعدة القرار (cost-loss وعتبة p*)\n"
             "⑤ الاستجابات الخمس الصناعية\n"
             "⑥ التنبيه والمهلة للمشغل",
             size=11.0, bold=True, color=INK)
fill_table(sh(7, 10), [
    ["يقرأ العكارة وSDI وأحداث الغسيل والجرعات يومياً", "سجل المحطة اليومي", None],
    ["يبني الفترات والمتوسطات والانحدارات والفجوات", "محرّك السمات", None],
    ["يحسب احتمال onset في الأيام القادمة", "نموذج المخاطر (HistGB)", None],
    ["يحوّل الاحتمال إلى «نفّذ أو انتظر» بعتبة محسوبة", "قاعدة القرار (cost-loss)", None],
    ["يقترح الإجراء من قائمة الصناعة الخمس", "طبقة الاستجابات", None],
    ["يُظهر التنبيه والإجراء والمهلة للمشغل", "لوحة التنبيه", None],
], size=8.0)
panel_text(S[7], sh(7, 12), ["الماء وبيانات المحطة: عكارة، SDI، CIP، الجرعات"], size=8.0, top_pad=0.3)
panel_text(S[7], sh(7, 15), ["بناء السمات ← نموذج المخاطر ← قاعدة القرار"], size=8.0, top_pad=0.3)
panel_text(S[7], sh(7, 18), ["تنبيه باحتمال ومهلة زمنية وإجراء مقترح"], size=8.0, top_pad=0.3)

# ================================================================= SLIDE 8 — EXECUTION
fill_table(sh(8, 8), [
    # RTL column order: col0 المحطة | col1=أسبوع6 col2=أسبوع5 col3=أسبوع4 col4=أسبوع3
    #                   col5=أسبوع2 col6=أسبوع1 | col7 المسؤول | col8 المرحلة
    ["الوصول إلى البيانات + تدقيق رجعي مجاني", "", "", "", "", "✓", "✓", "قائد الفريق",
     "المرحلة ١: البيانات"],
    ["معايرة التكاليف واستخراج عتبة المحطة", "", "", "✓", "✓", "", "", "فريق النمذجة",
     "المرحلة ٢: المعايرة"],
    ["اختبار مسبق التسجيل: نجاح أو null معلن", "", "✓", "", "", "", "", "الفريق كاملاً",
     "المرحلة ٣: التحقق"],
    ["عرض النتائج وقرار pilot مُدفوع", "✓", "", "", "", "", "", "قائد الفريق",
     "المرحلة ٤: القرار"],
], size=8.0)
for j, txt in ((10, ["حوسبة فقط — لا أجهزة مطلوبة"]),
               (12, ["لا يحتاج مختبراً في هذه المرحلة"]),
               (14, ["بيانات CMEMS مجانية · Python وPyTorch وscikit-learn"]),
               (16, ["نمذجة سلاسل زمنية · هندسة بيانات · عمليات تحلية (ناقص)"]),
               (18, ["محطة تحلية شريكة للاختبار · جهة أكاديمية للتحكيم"]),
               (20, ["تعريفنا بمشغل محطة · دعم قانوني لـ NDA · موجه أكاديمي"])):
    panel_text(S[8], sh(8, j), txt, size=8.0)
replace_text(sh(8, 22), "٦ أسابيع حتى نموذج قابل للاختبار", size=10.5, bold=True, color=INK)
replace_text(sh(8, 24), "٦٠٠ إلى ٢٣٠٠ ريال (حوسبة فقط)", size=10.5, bold=True, color=INK)

# ================================================================= SLIDE 9 — VIABILITY
for j, txt in ((8, ["تدقيق مجاني ← اشتراك شهري ← نسبة نجاح على التكلفة المُحقَّقة"]),
               (10, ["مشغل المحطة: مقابل توقيت يحمي الإنتاج، لا مقابل جهاز"]),
               (12, ["بلا capex على المعالجة — اشتراك برمجي فقط"]),
               (14, ["محطات SWRO في السعودية والخليج؛ سقف واقعي 0.5 إلى 1.0 مليون دولار سنوياً"]),
               (16, ["أي محطة لها مدخل ولو سجل عكارة يومي"]),
               (18, ["اتفاقية سرية ومصادقة تشغيلية — ولا اعتماد تنظيمي لمياه الشرب"])):
    panel_text(S[9], sh(9, j), txt, size=8.0)
fill_table(sh(9, 21), [
    ["طلب NDA + تدقيق مجاني كبوابة أولى", "تجاري", "غياب الوصول إلى سجلات المحطة"],
    ["نستخدم بدائل ونُعلن الحد بوضوح", "فني", "لا يوجد مستشعر TEP للقياس المباشر"],
    ["نحسب العتبة من سجلات المحطة نفسها", "تجاري", "معايرة التكاليف تحتاج بيانات محطة"],
], size=8.0)
panel_text(S[9], sh(9, 23), [
    "توقيت أفضل يعني خسائر إنتاج أقل، وإمداداً أكثر استقراراً للمناطق",
    "المعتمدة على التحلية.",
], size=8.0)
for j, txt in ((27, ["لا نبيع توقعاً، بل قراراً"]),
               (29, ["كل رقم مُقاس أو موسوم بأنه مُنمذج"]),
               (31, ["بلا إنفاق رأسمالي: نستخدم ما تملكه المحطة"])):
    panel_text(S[9], sh(9, j), txt, size=8.5)

# ================================================================= SLIDE 10 — ONE PAGER
replace_text(sh(10, 7),
             "الانفجار الطحلبي يوقف إنتاج محطة التحلية عبر انسداد المعالجة الأولية وليس تلف الأغشية.",
             size=11.0, bold=True, color=INK)
panel_text(S[10], sh(10, 9), [
    "طبقة قرار لتوقيت الاستجابة عند المدخل: نتوقّع ثم نقرّر، برمجيات فقط.",
], size=8.0)
panel_text(S[10], sh(10, 12), [
    "مهندس تشغيل المدخل في محطة تحلية بالتناضح العكسي.",
], size=8.0)
panel_text(S[10], sh(10, 15), [
    "١. خسارة إنتاج أقل  ٢. غسيل كيميائي أقل  ٣. بلا capex",
], size=8.0)
replace_text(sh(10, 18),
             "١. قراءة سجل المحطة اليومي\n٢. حساب احتمال onset\n٣. إخراج تنبيه بإجراء ومهلة",
             size=9.0, bold=False, color=BODY)
replace_text(sh(10, 21),
             f"{BOX} مواد ومكونات      {BOX} مختبرات وتجهيزات\n"
             f"{TICK} برمجيات وبيانات      {TICK} خبراء      {TICK} جهات للاختبار",
             size=9.0)
panel_text(S[10], sh(10, 24), [
    "٦٠٠ إلى ٢٣٠٠ ريال (حوسبة فقط)",
], size=8.5)
for j, txt in ((30, ["قرار لا توقع: نملأ الفراغ بين التوقع والمدخل"]),
               (32, ["شفافية كاملة: أرقام مُقاسة أو موسومة، ونتائج سلبية منشورة"]),
               (34, ["لا capex: نستخدم المعالجة المثبَّتة وتُوقَّت أفضل"])):
    panel_text(S[10], sh(10, j), txt, size=8.0)

# ================================================================= SAVE
OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print("wrote", OUT)
print("slides:", len(prs.slides._sldIdLst))
