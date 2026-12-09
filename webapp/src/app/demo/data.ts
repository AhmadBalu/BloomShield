export type Day = {
  d: string; p: number; chl: number; thr: number; bloom: number;
  label: string; note: string; noteAr: string; action?: string; actionAr?: string;
};

export const DAYS: Day[] = [
  { d: "2025-10-30", p: 0.0003, chl: 0.77, thr: 23.18, bloom: 0, label: "Quiet", note: "Chlorophyll 0.8 \u00b5g/L, well under the seasonal threshold. No alert.", noteAr: "بلغ الكلوروفيل 0.8 ميكروغرام/لتر، وهو أدنى بكثير من العتبة الموسمية. لا يوجد تنبيه." },
  { d: "2025-10-31", p: 0.0017, chl: 0.7, thr: 23.18, bloom: 0, label: "Quiet", note: "Flat. The model is quiet because the water is.", noteAr: "استقرت القياسات وبقي النموذج هادئًا." },
  { d: "2025-11-01", p: 0.0029, chl: 0.47, thr: 22.33, bloom: 0, label: "Quiet", note: "Lowest reading of the run.", noteAr: "أدنى قراءة خلال فترة العرض." },
  { d: "2025-11-02", p: 0.0051, chl: 0.68, thr: 22.33, bloom: 0, label: "Quiet", note: "Still under 1 \u00b5g/L.", noteAr: "لا يزال التركيز دون 1 ميكروغرام/لتر." },
  { d: "2025-11-03", p: 0.0029, chl: 0.85, thr: 22.33, bloom: 0, label: "Quiet", note: "No signal.", noteAr: "لا توجد إشارة إلى ازدهار." },
  { d: "2025-11-04", p: 0.0029, chl: 1.1, thr: 22.33, bloom: 0, label: "Quiet", note: "A slight upward drift, far below threshold.", noteAr: "ارتفاع طفيف، ولا تزال القراءة بعيدة عن العتبة." },
  { d: "2025-11-05", p: 0.0067, chl: 1.51, thr: 22.33, bloom: 0, label: "Quiet", note: "First day above 1.5 \u00b5g/L. Probability still under 1%.", noteAr: "أول يوم يتجاوز فيه التركيز 1.5 ميكروغرام/لتر. لا يزال الاحتمال أقل من 1٪." },
  { d: "2025-11-06", p: 0.0175, chl: 2.42, thr: 22.33, bloom: 0, label: "Quiet", note: "Chlorophyll doubles in a day. Probability rises to 2%, still below the operating point.", noteAr: "تضاعف الكلوروفيل خلال يوم. ارتفع الاحتمال إلى نحو 2٪، وهو دون عتبة التنبيه." },
  { d: "2025-11-07", p: 0.3575, chl: 4.38, thr: 22.33, bloom: 0, label: "Alert", note: "Chlorophyll doubles again. Probability jumps and crosses the 9% operating point.", action: "Alert raised. Verify the intake reading, bring coagulant forward, shorten the cleaning interval, tell the shift supervisor.", noteAr: "تضاعف الكلوروفيل مجددًا. ارتفع الاحتمال وتجاوز عتبة التنبيه البالغة 9٪.", actionAr: "صدر التنبيه. يُوصى بالتحقق من قراءة المأخذ وتجهيز المخثّر وتقصير الفترة بين دورات التنظيف وإبلاغ مشرف الوردية." },
  { d: "2025-11-08", p: 0.1952, chl: 6.08, thr: 22.33, bloom: 0, label: "Alert", note: "Probability falls back on a one-day dip, but stays above the operating point.", noteAr: "انخفض الاحتمال ليوم واحد وبقي فوق عتبة التنبيه." },
  { d: "2025-11-09", p: 0.7722, chl: 9.12, thr: 22.33, bloom: 0, label: "Alert", note: "Chlorophyll has quadrupled in three days.", noteAr: "بلغ الكلوروفيل أربعة أضعاف قيمته قبل ثلاثة أيام." },
  { d: "2025-11-10", p: 0.9004, chl: 12.18, thr: 22.33, bloom: 0, label: "Alert", note: "The ramp is no longer ambiguous.", noteAr: "أصبح الاتجاه التصاعدي واضحًا." },
  { d: "2025-11-11", p: 0.991, chl: 16.96, thr: 22.33, bloom: 0, label: "Alert", note: "Peak probability, two days before the first bloom day; chlorophyll is closing on the seasonal threshold.", action: "Act. Draw from storage, run pretreatment at the high-AOM setting, hold the plant off the intake peak.", noteAr: "بلغ الاحتمال ذروته قبل بدء الازدهار بيومين. يقترب الكلوروفيل من العتبة الموسمية.", actionAr: "يُوصى بالسحب من المخزون وضبط المعالجة الأولية للحمل العضوي الطحلبي المرتفع وتجنب ذروة التركيز عند المأخذ." },
  { d: "2025-11-12", p: 0.9362, chl: 22.02, thr: 22.33, bloom: 0, label: "Alert", note: "Chlorophyll is a fraction of a microgram under the threshold.", noteAr: "يفصل الكلوروفيل عن العتبة جزء من ميكروغرام لكل لتر." },
  { d: "2025-11-13", p: 0.0004, chl: 27.02, thr: 22.33, bloom: 1, label: "Bloom day", note: "First bloom day: chlorophyll above the seasonal threshold. The alert has been open for six days.", noteAr: "أول يوم ازدهار. تجاوز الكلوروفيل العتبة الموسمية بعد ستة أيام من صدور التنبيه." },
  { d: "2025-11-14", p: 0.0001, chl: 34.46, thr: 22.33, bloom: 1, label: "Bloom day", note: "The event is building.", noteAr: "تزداد شدة الازدهار." },
  { d: "2025-11-15", p: 0.0001, chl: 41.58, thr: 22.33, bloom: 1, label: "Bloom day", note: "Still climbing.", noteAr: "يواصل التركيز الارتفاع." },
  { d: "2025-11-16", p: 0.0002, chl: 43.16, thr: 22.33, bloom: 1, label: "Bloom day", note: "Peak of the event.", noteAr: "اقترب الازدهار من ذروته." },
  { d: "2025-11-17", p: 0.0008, chl: 44.08, thr: 22.33, bloom: 1, label: "Bloom day", note: "The last measured day of the episode.", action: "Sustain. The question is now how long the plant stays off the intake, not whether the bloom is coming.", noteAr: "آخر يوم قياس في هذه الفترة.", actionAr: "تستمر الاحتياطات. بعد بدء الازدهار يصبح القرار هو مدة الاعتماد على مصادر بديلة عن المأخذ." },
];

export const META = {
  station: "Newport Beach Pier (SCCOOS/CALOOS)",
  onset: "2025-11-13",
  firstAlert: "2025-11-07",
  leadDays: 6,
  peakChl: 44.08,
  peakP: 0.991,
  operatingPoint: 0.09,
  threshold: 22.33,
};
