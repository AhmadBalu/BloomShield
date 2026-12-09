"use client";

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from "react";

import workspaceEn from "./workspace-en";
import workspaceAr from "./workspace-ar";

export type Lang = "en" | "ar";

const STORAGE_KEY = "bs-lang";

/* Segmented strings (…1 / strong / …2) keep inline <b> emphasis translatable
   without putting markup in the dictionary. */

const en = {
  ...workspaceEn,
  "nav.reach": "What we reached",
  "nav.how": "How it works",
  "nav.limits": "Limits",
  "nav.live": "Live plant →",
  "nav.demo": "A real event →",
  "nav.lang": "العربية",
  "nav.langLabel": "Switch to Arabic",

  "hero.eyebrow": "Harmful algal bloom early warning · desalination intakes",
  "hero.h1a": "The bloom is already in the water.",
  "hero.h1b": "Know days before it reaches the intake.",
  "hero.lede1": "BloomShield is a",
  "hero.ledeStrong": "response-timing and production-loss decision layer",
  "hero.lede2":
    "for seawater desalination. It reads the water the plant already measures, learns that site’s own seasonal rhythm, and turns a bloom risk into one operational answer: act now, or wait.",
  "hero.scope":
    "It does not forecast the bloom, does not sell hardware, and does not treat your water. The plant keeps every lever; we make the timing call.",
  "hero.cta1": "Open the live plant panel",
  "hero.cta2": "See what we measured",
  "hero.cta3": "Replay a real bloom",
  "hero.provenance":
    "Every number below is either measured on a blind holdout of real records, or a documented negative. Nothing is projected, and nothing is priced in this page.",

  "how.title": "How it works",
  "how.lede":
    "Four steps, no new physics. The plant’s existing record is the input; the output is a timing decision a shift supervisor can act on.",
  "step.1.t": "Read the water",
  "step.1.d":
    "The plant's own intake record is the input. Nothing is bought to start — we begin with the history the plant already logs.",
  "step.2.t": "Learn its rhythm",
  "step.2.d":
    "Every site has a seasonal baseline. We learn the baseline and flag when the water departs from it in the direction that precedes a bloom.",
  "step.3.t": "Decide, don't just alert",
  "step.3.d":
    "A cost–loss rule weighs an avoided production loss against the price of a false alarm, and returns one answer: act now, or wait.",
  "step.4.t": "Record it",
  "step.4.d":
    "What was seen, what was recommended, what happened. The audit trail finance and regulators ask for after an event.",
  "chip.1": "intake record",
  "chip.2": "seasonal baseline",
  "chip.3": "risk",
  "chip.4": "decision",
  "chip.5": "operator",

  "reach.title": "What we reached",
  "reach.lede":
    "Measured on 13 years of public real-world records, with the final test period held out completely — no tuning against it, no second look.",
  "m.1.v": "0.917",
  "m.1.l": "AUC",
  "m.1.s": "Blind holdout — 572 days the model never saw during training.",
  "m.2.v": "77.0%",
  "m.2.l": "precision at 61.0% recall",
  "m.2.s": "Same holdout, at the operating point the decision layer uses.",
  "m.3.v": "10 days",
  "m.3.l": "median first warning",
  "m.3.s":
    "Median lead ahead of the event on 10 of 10 majors (peak ≥35 µg/L) in the untouched test period; range 2–30 days.",
  "m.4.v": "68",
  "m.4.l": "bloom episodes catalogued",
  "m.4.s":
    "2013–2026 across four public shore stations — 51 of them major. This coast does this every year.",
  "honest.head": "And the parts that did not work",
  "neg.1":
    "Satellite alone: replicated on Gulf water and scored no better than chance. Ocean colour is context and tracking — it never feeds the onset model.",
  "neg.2":
    "Crossing to a new site is not free: without local calibration, transfer precision drops to about 58%.",
  "neg.3":
    "Untested on Saudi water. We have zero measurements there, and we say so rather than extrapolate.",
  "honest.small":
    "We publish our negatives because a warning system is only worth trusting if its failures are on the record too.",

  "runs.title": "What it runs on",
  "runs.lede":
    "Free and public data, plus the plant’s own records. No purchase is required to run the version that produced the numbers above.",
  "src.1.t": "Shore-station fluorometer records",
  "src.1.d": "Public network, ~4-minute sampling, 13 years, land-side piers.",
  "src.2.t": "Ocean colour",
  "src.2.d": "Sentinel-3A OLCI daily chlorophyll, land-masked before use.",
  "src.3.t": "Sea-surface temperature",
  "src.3.d": "Satellite and reanalysis fields, keyless and gap-free.",
  "src.4.t": "Toxicity nowcast",
  "src.4.d":
    "NOAA C-HARM Pseudo-nitzschia probability — the toxicity layer we consume, never predict.",
  "src.5.t": "Species and toxin counts",
  "src.5.d":
    "Weekly microscope counts and domoic acid from a public coastal monitoring programme.",
  "runs.small":
    "One sensor changes the accuracy materially — a fluorometer at the intake itself, because it measures the plant’s own water instead of the water 35 km up the coast. That is the plant’s capital decision, and the free audit tells us whether it is needed.",

  "limits.title": "What this is not",
  "lim.1.b": "Not a control system.",
  "lim.1.t": "It recommends. There is no write path anywhere in it.",
  "lim.2.b": "Not a toxin detector.",
  "lim.2.t":
    "Chlorophyll measures biomass, not toxicity; toxicity is a separate, consumed signal.",
  "lim.3.b": "Not validated in the Gulf yet.",
  "lim.3.t":
    "The method is portable; the numbers are not, until a site’s own data exists.",
  "lim.4.b": "Not finished.",
  "lim.4.t": "This is a research prototype with a working live panel, not a shipped product.",

  "ask.title": "The ask is small and the first step is free",
  "ask.body":
    "One plant, one dataset: 12–24 months of production, dosing, cleaning and turbidity records. We return a retrospective on what the last bloom actually cost that plant — free, under NDA, before anyone discusses a pilot.",
  "ask.cta": "See the live panel first →",

  "foot.1": "research prototype, Effat University, Jeddah.",
  "foot.2":
    "Live data: SCCOOS/CALOOS shore stations · NOAA CoastWatch (Sentinel-3A OLCI, C-HARM) · open sea-surface temperature fields · public coastal cell-count monitoring.",
  "foot.3":
    "Figures on this page are measured on a blind holdout of real records or reported as documented negatives. Method details are held back deliberately.",
};

const ar: Record<keyof typeof en, string> = {
  ...workspaceAr,
  "nav.reach": "ما وصلنا إليه",
  "nav.how": "كيف يعمل",
  "nav.limits": "الحدود",
  "nav.live": "المحطة المباشرة ←",
  "nav.demo": "حالة حقيقية ←",
  "nav.lang": "English",
  "nav.langLabel": "التبديل إلى الإنجليزية",

  "hero.eyebrow": "إنذار مبكر بالازدهار الطحلبي الضار · مآخذ محطات التحلية",
  "hero.h1a": "الازدهار موجود في الماء بالفعل.",
  "hero.h1b": "اعرف قبل أيام من وصوله إلى المأخذ.",
  "hero.lede1": "BloomShield هي",
  "hero.ledeStrong": "طبقة قرار لتوقيت الاستجابة وخسارة الإنتاج",
  "hero.lede2":
    "لمحطات تحلية مياه البحر. تقرأ الماء الذي تقيسه المحطة أصلاً، وتتعلّم الإيقاع الموسمي لذلك الموقع بعينه، وتحوّل خطر الازدهار إلى إجابة تشغيلية واحدة: تصرّف الآن، أم انتظر.",
  "hero.scope":
    "لا تتوقّع الازدهار، ولا تبيع أجهزة، ولا تعالج مياهك. المحطة تحتفظ بكل مقبض؛ ونحن نتّخذ قرار التوقيت.",
  "hero.cta1": "افتح لوحة المحطة المباشرة",
  "hero.cta2": "اطّلع على ما قِسناه",
  "hero.cta3": "شاهد ازدهاراً حقيقياً",
  "hero.provenance":
    "كل رقم أدناه إما مقيس على فترة اختبار محجوزة من سجلات حقيقية، وإما نتيجة سلبية موثّقة. لا شيء مُسقَط، ولا شيء مُسعَّر في هذه الصفحة.",

  "how.title": "كيف يعمل",
  "how.lede":
    "أربع خطوات، بلا فيزياء جديدة. سجل المحطة القائم هو المدخل؛ والمخرج قرار توقيت يستطيع مشرف المناوبة التصرف بناءً عليه.",
  "step.1.t": "اقرأ الماء",
  "step.1.d":
    "سجل المأخذ الخاص بالمحطة هو المدخل. لا يُشترى شيء للبدء — نبدأ بالتاريخ الذي تسجّله المحطة أصلاً.",
  "step.2.t": "تعلّم إيقاعه",
  "step.2.d":
    "لكل موقع خط أساس موسمي. نتعلّم خط الأساس وننبّه عندما يخرج الماء عنه في الاتجاه الذي يسبق الازدهار.",
  "step.3.t": "قرّر، لا تنبّه فقط",
  "step.3.d":
    "قاعدة الخسارة والتكلفة توازن بين خسارة إنتاج تم تجنّبها وسعر إنذار خاطئ، وتعيد إجابة واحدة: تصرّف الآن، أم انتظر.",
  "step.4.t": "سجّله",
  "step.4.d":
    "ما رُصد، وما وُصي به، وما حدث. سجل التدقيق الذي تطلبه الإدارة المالية والجهات التنظيمية بعد أي حدث.",
  "chip.1": "سجل المأخذ",
  "chip.2": "خط الأساس الموسمي",
  "chip.3": "الخطر",
  "chip.4": "القرار",
  "chip.5": "المشغّل",

  "reach.title": "ما وصلنا إليه",
  "reach.lede":
    "مقيس على 13 عاماً من سجلات عامة حقيقية، مع حجز فترة الاختبار النهائية بالكامل — بلا معايرة عليها، وبلا نظرة ثانية.",
  "m.1.v": "0.917",
  "m.1.l": "AUC",
  "m.1.s": "فترة اختبار محجوزة — 572 يوماً لم يرها النموذج أثناء التدريب.",
  "m.2.v": "77.0%",
  "m.2.l": "الدقة عند استدعاء 61.0٪",
  "m.2.s": "نفس الفترة المحجوزة، عند نقطة التشغيل التي تستخدمها طبقة القرار.",
  "m.3.v": "10 أيام",
  "m.3.l": "وسيط أول إنذار",
  "m.3.s":
    "وسيط المهلة قبل الحدث في 10 من 10 أحداث كبرى (ذروة ≥35 ميكروغرام/لتر) خلال فترة الاختبار غير الملموسة؛ المدى 2–30 يوماً.",
  "m.4.v": "68",
  "m.4.l": "حالة ازدهار موثّقة",
  "m.4.s":
    "2013–2026 عبر أربع محطات ساحلية عامة — منها 51 حدثاً كبيراً. هذا الساحل يفعل ذلك كل عام.",
  "honest.head": "والأجزاء التي لم تنجح",
  "neg.1":
    "الأقمار وحدها: أُعيدت التجربة على مياه الخليج ولم تتفوق على الصدفة. لون المحيط سياق وتتبّع — ولا يدخل نموذج بداية الازدهار أبداً.",
  "neg.2":
    "الانتقال إلى موقع جديد ليس مجانياً: بدون معايرة محلية تهبط دقة النقل إلى نحو 58٪.",
  "neg.3":
    "غير مُختبر على المياه السعودية. لدينا صفر قياسات هناك، ونقول ذلك بدل الاستقراء.",
  "honest.small":
    "ننشر نتائجنا السلبية لأن نظام الإنذار لا يستحق الثقة إلا إذا كانت إخفاقاته مسجّلة أيضاً.",

  "runs.title": "على ماذا يعمل",
  "runs.lede":
    "بيانات حرة وعامة، إضافة إلى سجلات المحطة نفسها. لا يلزم أي شراء لتشغيل النسخة التي أنتجت الأرقام أعلاه.",
  "src.1.t": "سجلات مقاييس الفلورة في المحطات الساحلية",
  "src.1.d": "شبكة عامة، أخذ عينات كل ~4 دقائق، 13 عاماً، أرصفة على جهة البر.",
  "src.2.t": "لون المحيط",
  "src.2.d": "كلوروفيل يومي من Sentinel-3A OLCI، مع قناع يابسة قبل الاستخدام.",
  "src.3.t": "حرارة سطح البحر",
  "src.3.d": "حقول أقمار وإعادة تحليل، بلا مفاتيح وبلا فجوات.",
  "src.4.t": "تنبؤ السمّية الآني",
  "src.4.d":
    "احتمال Pseudo-nitzschia من NOAA C-HARM — طبقة السمّية التي نستهلكها ولا نتوقعها أبداً.",
  "src.5.t": "أعداد الأنواع والسموم",
  "src.5.d":
    "عدّ مجهري أسبوعي وحمض دومويك من برنامج رصد ساحلي عام.",
  "runs.small":
    "مستشعر واحد يغيّر الدقة جوهرياً — مقياس فلورة عند المأخذ نفسه، لأنه يقيس ماء المحطة بدلاً من الماء على بعد 35 كم على الساحل. هذا قرار المحطة الرأسمالي، والتدقيق المجاني يخبرنا إن كان لازماً.",

  "limits.title": "ما ليس هذا",
  "lim.1.b": "ليس نظام تحكّم.",
  "lim.1.t": "إنه يوصي. لا يوجد أي مسار كتابة فيه.",
  "lim.2.b": "ليس كاشف سموم.",
  "lim.2.t": "الكلوروفيل يقيس الكتلة الحيوية لا السمّية؛ والسمّية إشارة منفصلة نستهلكها.",
  "lim.3.b": "لم يُعتمد في الخليج بعد.",
  "lim.3.t": "الطريقة قابلة للنقل؛ أما الأرقام فلا، حتى توجد بيانات الموقع نفسها.",
  "lim.4.b": "لم يكتمل.",
  "lim.4.t": "هذا نموذج بحثي بلوحة مباشرة تعمل، وليس منتجاً جاهزاً للبيع.",

  "ask.title": "الطلب صغير والخطوة الأولى مجانية",
  "ask.body":
    "محطة واحدة ومجموعة بيانات واحدة: من 12 إلى 24 شهراً من سجلات الإنتاج والجرعات والغسيل والعكارة. نعيد مراجعة لما كلّفه الازدهار الأخير تلك المحطة فعلياً — مجاناً، تحت اتفاقية عدم إفصاح، قبل أن يتحدث أحد عن تجربة.",
  "ask.cta": "شاهد اللوحة المباشرة أولاً ←",

  "foot.1": "نموذج بحثي، جامعة عفت، جدة.",
  "foot.2":
    "بيانات حية: محطات SCCOOS/CALOOS الساحلية · NOAA CoastWatch (Sentinel-3A OLCI وC-HARM) · حقول حرارة سطح البحر المفتوحة · رصد عام لأعداد الخلايا الساحلية.",
  "foot.3":
    "الأرقام في هذه الصفحة مقيسة على فترة محجوزة من سجلات حقيقية أو مُبلغ عنها كنتائج سلبية موثّقة. تفاصيل الطريقة محجوبة عن قصد.",
};

const DICTS = { en, ar } as const;

export const langInitScript = `(function(){try{var l=localStorage.getItem("${STORAGE_KEY}");if(l!=="en"&&l!=="ar")l="en";var h=document.documentElement;h.lang=l;h.dir=l==="ar"?"rtl":"ltr";h.dataset.lang=l;}catch(e){}})();`;

type Ctx = {
  lang: Lang;
  dir: "ltr" | "rtl";
  setLang: (l: Lang) => void;
  toggle: () => void;
  t: (key: keyof typeof en, values?: Record<string, string | number>) => string;
};

const LanguageContext = createContext<Ctx | null>(null);

export function LanguageProvider({ children }: { children: ReactNode }) {
  const [lang, setLangState] = useState<Lang>("en");

  useEffect(() => {
    let saved: string | null = null;
    try { saved = window.localStorage.getItem(STORAGE_KEY); } catch { /* Storage is optional. */ }
    if (saved === "ar" || saved === "en") setLangState(saved);
    const syncLanguage = (event: StorageEvent) => {
      if (event.key === STORAGE_KEY) setLangState(event.newValue === "ar" ? "ar" : "en");
    };
    window.addEventListener("storage", syncLanguage);
    return () => window.removeEventListener("storage", syncLanguage);
  }, []);

  useEffect(() => {
    const html = document.documentElement;
    html.lang = lang;
    html.dir = lang === "ar" ? "rtl" : "ltr";
    html.dataset.lang = lang;
  }, [lang]);

  const setLang = useCallback((l: Lang) => {
    setLangState(l);
    try {
      window.localStorage.setItem(STORAGE_KEY, l);
    } catch {
      /* ignore */
    }
  }, []);

  const toggle = useCallback(() => setLang(lang === "ar" ? "en" : "ar"), [lang, setLang]);

  const value = useMemo<Ctx>(() => {
    const dict = DICTS[lang];
    return {
      lang,
      dir: lang === "ar" ? "rtl" : "ltr",
      setLang,
      toggle,
      t: (key, values) => {
        const hit = (dict as Record<string, string>)[key] ?? (en as Record<string, string>)[key];
        if (hit === undefined && process.env.NODE_ENV !== "production") {
          console.warn(`[i18n] missing key: ${key}`);
        }
        const message = hit ?? String(key);
        return values ? message.replace(/\{(\w+)\}/g, (token, name) => String(values[name] ?? token)) : message;
      },
    };
  }, [lang, setLang, toggle]);

  return <LanguageContext.Provider value={value}>{children}</LanguageContext.Provider>;
}

export function useI18n() {
  const ctx = useContext(LanguageContext);
  if (!ctx) throw new Error("useI18n must be used inside <LanguageProvider>");
  return ctx;
}
