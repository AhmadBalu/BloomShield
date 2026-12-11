"""Fill the MiyahThon 12-slide Arabic template with BloomShield content.

Rebuild from the pristine template every time:
    /root/venv/bin/python fill_miyahthon_deck.py
Writes /root/BloomShield_Miyahthon_Deck_AR.pptx
"""
from pptx import Presentation
from pptx.util import Pt, Inches
from pptx.oxml.ns import qn
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR

SRC = "/root/.hermes/cache/scratch/template.pptx"
OUT = "/root/BloomShield_Miyahthon_Deck_AR.pptx"

RLM = "\u200f"


def wrap(t):
    return RLM + t.strip() + RLM


def _style_runs(p, size=None):
    for r in p.runs:
        if size:
            r.font.size = Pt(size)
        r.font.underline = False
        rPr0 = r._r.find(qn("a:rPr"))
        if rPr0 is not None:
            rPr0.attrib.pop("u", None)
        rPr = r._r.get_or_add_rPr()
        for tag in ("a:cs", "a:ea"):
            for el in rPr.findall(qn(tag)):
                rPr.remove(el)
        rPr.append(rPr.makeelement(qn("a:cs"), {"typeface": "Arial"}))
        rPr.append(rPr.makeelement(qn("a:ea"), {"typeface": "Arial"}))


def set_text(shape, text, size=None):
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    if not p.runs:
        p.add_run()
    p.runs[0].text = wrap(text)
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
    for extra in tf.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    _style_runs(p, size)


def clear(shape):
    p = shape.text_frame.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)


def para_text(shape, idx, text, size=None):
    p = shape.text_frame.paragraphs[idx]
    if not p.runs:
        p.add_run()
    p.runs[0].text = wrap(text)
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
    _style_runs(p, size)


def by_id(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == sid:
            return sh
    raise KeyError(sid)


FILL = {
    1: {
        5: ("BloomShield، ١ من ١٢", 13),
        7: ("نُنبّه المشغّل خمسة أيام قبل الازدهار", 22),
        8: ("طبقة قرار لمشغّلي محطات التناضح العكسي: تنبيه قبل خمسة أيام، وتكلفة كل خيار. "
            "١١ من ١١ حادثة على ٥٧٢ يومًا مُحتجزة.", 11),
    },
    2: {
        9: ("الشقيق ٣، أغسطس ٢٠٢١: تعليق إنتاج التناضح العكسي، وفقد نحو ٢٨٪ من الإنتاج اليومي.", 11),
        11: ("٤٥٠٬٠٠٠", 17), 12: ("م³/يوم طاقة الشقيق ٣", 10),
        15: ("٢٨٪", 22), 16: ("الفقد من الإنتاج اليومي", 10),
        19: ("١٢٦٬٠٠٠", 17), 20: ("م³/يوم مفقودة", 10),
        23: ("١٫٧", 22), 24: ("ريال/م³ — افتراض الخطة", 10),
        27: ("٢١٤٬٢٠٠", 17), 28: ("ريال/يوم قيمة الفقد", 10),
        29: ("الاقتصادي: ٢١٤٬٢٠٠ ريال في اليوم. الاجتماعي: خفض ٣٠٪ من الضخ إلى عسير وجازان.", 10),
        32: ("الشقيق ٣، البحر الأحمر — تعليق إنتاج التناضح العكسي، ٢٠٢١.", 9),
        34: ("٢٨٪ من الإنتاج اليومي = ١٢٦٬٠٠٠ م³ (Alotaibi 2022).", 9),
        36: ("١٢٦٬٠٠٠ × ١٫٧ = ٢١٤٬٢٠٠ ريال/يوم — افتراض.", 9),
        38: ("خفض ٣٠٪ من الضخ إلى عسير وجازان.", 9),
    },
    3: {
        11: ("قياس يومي", 14), 12: ("كلوروفيل وحرارة وجودة بيانات لكل محطة.", 10),
        15: ("تنبؤ يومي", 14), 16: ("احتمال ظهور قبل خمسة أيام لكل محطة.", 10),
        19: ("قرار المشغّل", 14), 20: ("إنذار أو انتظار، مع سجل تدقيق يبرّره.", 10),
        21: ("الاختبار المقترح — محطة واحدة، موسم واحد، ٩٠ يومًا، مقابل القرار الحالي.", 11),
        24: ("الحل: احتمال يومي، عتبة تكلفة، وإنذار مكتوب قبل أن يسدّ الازدهار المأخذ.", 11),
        26: ("الدليل — ١١ من ١١ حادثة على ٥٧٢ يومًا مُحتجزة، وسيط ٥ أيام، AUC 0.917؛ لم يُختبر سعوديًا بعد.", 9),
    },
    4: {
        15: ("ازدهار الطحالب +٥٩٪ عالميًا من ٢٠٠٣ إلى ٢٠٢٠ (Dai et al., Nature 2023).", 11),
        19: ("أعطال تشغيلية متكررة: الشقيق ٢٠٢١، بركاء ٢٠٢٣، العريش ٢٠٢٦.", 11),
        23: ("محطات الأغشية تتصدّر القدرة الجديدة، فجودة مياه السحب صارت العامل الحاسم.", 10),
    },
    5: {
        11: ("٣٠", 30), 12: ("محطة تشغّلها SWCC", 11),
        15: ("٤٥٠٬٠٠٠", 20), 16: ("ريال سنويًا — افتراض الشريحة العليا", 10),
        19: ("١٣٬٥٠٠٬٠٠٠", 16), 20: ("ريال سقف السوق السنوي", 10),
        24: ("مشغّل المحطة — SWCC أو شركة مياه؛ أول عميل محطة ساحلية بسجلات كافية.", 9),
        27: ("٣٠ محطة، AIIB 2024.", 9),
        30: ("محطة تجريبية واحدة، ثم اشتراك مدفوع.", 9),
    },
    6: {
        11: ("١٣٫٥ مليون ريال", 16),
        14: ("٥٫٤ مليون", 14),
        17: ("١٫٣٥ مليون", 10),
        21: ("٣٠ محطة × ٤٥٠ ألف — AIIB 2024", 9),
        25: ("١٢ محطة × ٤٥٠ ألف — قيد بيانات، افتراض", 9),
        35: ("٣ محطات × ٤٥٠ ألف — هدف", 9),
        34: ("حصة مستهدفة، لا محققة", 12),
    },
    7: {
        10: ("المراقبة اليدوية", 14),
        11: ("الكشف بعد الوصول للمأخذ، وبلا عتبة تكلفة أو سجل قرار.", 9),
        14: ("SEAWATCH وأنظمة الإنذار", 13),
        15: ("تنبيه بلا ثمن قرار: لا تكلفة إنذار خاطئ أو يوم فائت معلنة.", 9),
        18: ("BloomShield", 15),
        19: ("عتبة تكلفة لكل محطة، سجل تدقيق، وخفض ٦٥٪ مقابل عدم التحرك.", 9),
        22: ("المعيار: زمن الإنذار قبل المأخذ، وتكلفة القرار لكل حادثة.", 10),
        24: ("الدليل: ٥ أيام وسيطًا، ١١ من ١١ حادثة، ٦٥٪ خفض (٢٧٫٠ مقابل ٧٧٫٠).", 9),
    },
    8: {
        12: ("↑ سبق زمني قبل المأخذ — أيام", 11),
        17: ("قرار بعتبة لكل محطة →", 11),
        27: ("١ إنذار قبل خمسة أيام — قبل وصول الازدهار للمأخذ", 9),
        30: ("٢ عتبة تكلفة مكتوبة لكل محطة", 9),
        34: ("زمن الإنذار · العتبة · سجل التدقيق", 9),
        28: ("من ساعات إلى أيام", 8),
        31: ("من إنذار عام إلى عتبة", 8),
        24: ("SEAWATCH", 10),
        22: ("المراقبة اليدوية", 10),
    },
    9: {
        10: ("١ مراجعة سجلات مجانية", 12), 12: ("٢ تجربة مدفوعة", 12), 14: ("٣ اشتراك سنوي", 12),
        19: ("٠ – ١٥٠٬٠٠٠ ريال", 20),
        21: ("رسوم متكررة سنويًا، مقابل ماذا؟", 12),
        22: ("١٣٥ – ٤٥٠ ألف ريال", 22),
        24: ("من يدفع؟ مشغّل المحطة. أول عميل: تعريف من الحاضنة إلى محطة ساحلية، مراجعة مجانية ثم تجربة.", 9),
        26: ("السعر تقديري، لم يُختبر مع عميل؛ ما تحقّق هو دقة النموذج لا السعر.", 9),
    },
    10: {
        14: ("أحمد بالبيد، القيادة", 12), 15: ("نمذجة وتحقق: ورقة IEEE وAUC 0.917", 8),
        18: ("أحمد حكيم، الذكاء الاصطناعي", 11), 19: ("أنظمة ذكاء اصطناعي، وأبحاث IEEE وWiley", 8),
        22: ("محمد فؤاد، البيانات", 12), 23: ("كلوروفيل وحرارة يوميًا للنموذج", 8),
        26: ("فيصل الخليلي، التطوير", 11), 27: ("موقع bloom-shield.com منشور", 8),
        30: ("مسؤول تطوير الحل — أحمد بالبيد", 10),
        32: ("مسؤول التجربة مع العميل — محمد فؤاد", 10),
    },
    11: {
        8: ("الفترة — السنة الأولى ٢٠٢٧، تقديري، والمبالغ بالريال", 9),
        11: ("٩٠٠٬٠٠٠", 24),
        15: ("٢٧٠٬٠٠٠", 24),
        19: ("٦٣٠٬٠٠٠", 24),
        12: ("محطتان × ٤٥٠ ألف", 8),
        16: ("٣٠٪ من الإيراد، ١٣٥ ألف للمحطة", 8),
        20: ("قبل التطوير والبيع والإدارة", 8),
        23: ("لكل محطة: ٤٥٠ إيراد، ١٣٥ تكلفة، ٣١٥ مساهمة؛ ولا عقد موقّع.", 9),
        25: ("التمويل — لا طلب نقدي: احتضان، محطة شريكة، ووصول بيانات ٩٠ يومًا.", 9),
    },
    12: {
        15: ("نموذج عامل على ٥٧٢ يومًا: ١١ من ١١ حادثة، AUC 0.917.", 8),
        18: ("خطاب نوايا وتقييم سجل محطة واحدة.", 8),
        21: ("١٠ محطات × ٤٥٠ ألف = ٤٫٥ مليون ريال هدفًا.", 8),
        23: ("نطلب تعريفًا بمحطة تجريبية واحدة ووصولًا إلى سجلاتها.", 10),
    },
}

PARAS = {
    (1, 10): [
        ("الفريق — أحمد بالبيد، محمد فؤاد، أحمد حكيم، فيصل الخليلي", 8),
        ("المشروع — BloomShield", 11),
        ("بلا أجهزة جديدة: قرار قبل أن يسدّ المدخل", 11),
    ],
}

CLEAR = [(10, 16), (10, 20), (10, 24), (11, 13), (11, 17), (11, 21),
         (6, 36), (6, 37), (6, 38), (6, 39), (6, 40), (6, 41), (6, 42), (6, 43),
         (6, 44), (6, 45), (6, 46)]

HINTS = {
    (2, 8): "الحساب على حادثة موثّقة: طاقة المحطة × نسبة الفقد × سعر المياه في خطة المشروع.",
    (3, 8): "ثلاث خطوات: قياس، تنبؤ، وقرار يوثّقه المشغّل.",
    (4, 10): "ثلاثة تغييرات خارجية تجعل الإنذار المبكر قابلًا للبيع الآن.",
    (5, 8): "سوق محسوب من الأسفل: ٣٠ محطة × ٤٥٠ ألف ريال، والعدد من AIIB 2024.",
    (6, 10): "من السوق الكلي إلى ما يمكن الفوز به — بافتراضات مكتوبة.",
    (7, 7): "بديلان: مراقبة يدوية وأنظمة إنذار؛ كلاهما يسلّم إشارة، لا قرارًا مسعّرًا.",
    (8, 11): "حلّكم في المربع الأعلى يمينًا: إنذار أبكر وقرار قابل للتبرير.",
    (9, 7): "مراجعة مجانية، ثم تجربة مدفوعة، ثم عقد سنوي لكل محطة.",
    (10, 11): "أربعة أعضاء، أربعة أدوار، وفجوة تشغيلية: مهندس عمليات ومعالجة أولية.",
    (12, 12): "خمس سنوات: ١٠ محطات؛ ٩٠ يومًا: خطاب نوايا وتجربة.",
}

GROW = {(4, 15): 1.15, (4, 19): 1.15, (4, 23): 1.15}

RESIZE = {  # widen the four answer strips to their panel width
    (2, 32): (6.81, 5.97), (2, 34): (0.56, 5.97),
    (2, 36): (6.81, 5.97), (2, 38): (0.56, 5.97),
}


def main():
    prs = Presentation(SRC)
    for si, items in FILL.items():
        slide = prs.slides[si - 1]
        for sid, (txt, size) in items.items():
            set_text(by_id(slide, sid), txt, size)
    for si, sid in CLEAR:
        clear(by_id(prs.slides[si - 1], sid))
    for (si, sid), lines in PARAS.items():
        sh = by_id(prs.slides[si - 1], sid)
        for idx, (txt, size) in enumerate(lines):
            para_text(sh, idx, txt, size)
    for (si, sid), txt in HINTS.items():
        set_text(by_id(prs.slides[si - 1], sid), txt, 10)
    for (si, sid), h in GROW.items():
        by_id(prs.slides[si - 1], sid).height = Inches(h)
    for (si, sid), (l, w) in RESIZE.items():
        sh = by_id(prs.slides[si - 1], sid)
        sh.left = Inches(l)
        sh.width = Inches(w)

    by_id(prs.slides[0], 10).text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE

    clear(by_id(prs.slides[5], 47))

    # restore the imagery the mock-up had
    from pptx.util import Inches as In
    prs.slides[0].shapes.add_picture("product.png", In(0.8), In(1.55), width=In(5.55))
    s10 = prs.slides[9]
    def _card(left_in):
        for shp in s10.shapes:
            if abs(shp.left - In(left_in)) < In(0.06) and 2.6 < shp.top / 914400 < 3.0:
                return shp
        return None
    src_card, dst_card = _card(6.67), _card(0.56)
    if src_card is not None and dst_card is not None:
        dst_card.fill.solid()
        dst_card.fill.fore_color.rgb = src_card.fill.fore_color.rgb
        dst_card.line.color.rgb = src_card.line.color.rgb
        dst_card.line.width = src_card.line.width
    faces = [(13, "face_balubaid.png"), (17, "face_hakim.png"),
             (21, "face_fouad.png"), (25, "face_faisal.png")]
    for sid, img in faces:
        sh = by_id(s10, sid)
        s10.shapes.add_picture(img, sh.left + In(0.04), sh.top + In(0.04),
                               width=sh.width - In(0.08), height=sh.height - In(0.08))
    qr = prs.slides[11].shapes.add_picture("mockimg/img-016.png", In(0.85), In(5.18), height=In(0.5))
    cap = prs.slides[11].shapes.add_textbox(In(1.45), In(5.32), In(3.0), In(0.3))
    rr = cap.text_frame.paragraphs[0].add_run()
    rr.text = wrap("bloom-shield.com")
    rr.font.size = Pt(10)
    rr.font.name = "Arial"
    rr.font.underline = False
    rr.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)

    prs.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
