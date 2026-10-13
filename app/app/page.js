"use client";

import { useEffect, useState } from "react";

/* نسخة أولية (Prototype) — تعمل بالكامل داخل المتصفح.
   لا يوجد خادم: التقرير يُحفظ محليًا على جهازك فقط.
   الصورة ليست تأكيدًا مخبريًا — المصنع هو من يؤكد بنوع الطحلب. */

const SEED_REPORTS = [
  {
    id: "RPT-0412",
    when: "قبل 26 دقيقة",
    where: "نحو ٤ كم شمال المأخذ",
    note: "خطوط بنية في الماء، تتجه نحو الشاطئ",
    status: "بانتظار تقرير ثانٍ",
    tone: "warn",
  },
  {
    id: "RPT-0409",
    when: "أمس ١٨:٥٠",
    where: "قرب المرسى",
    note: "رغوة خضراء على السطح",
    status: "مطابق لمرصد القمر الصناعي",
    tone: "ok",
  },
  {
    id: "RPT-0401",
    when: "قبل يومين",
    where: "٢ كم شرق المأخذ",
    note: "الماء عكر فقط، لا لون غير طبيعي",
    status: "غير مؤكد — بحاجة لمعاينة",
    tone: "muted",
  },
];

const SEA_STATES = ["هدوء", "خفيف", "متوسط", "مرتفع"];

function coarse(lat, lon) {
  // نقرّب الموقع عمدًا — الدقة ليست مطلوبة، وحماية أماكن الصيد أهم
  return `${lat.toFixed(1)}°N ، ${lon.toFixed(1)}°E (تقريب ~10 كم)`;
}

export default function Home() {
  const [photo, setPhoto] = useState(null);
  const [pos, setPos] = useState(null);
  const [posErr, setPosErr] = useState(null);
  const [sea, setSea] = useState(SEA_STATES[1]);
  const [note, setNote] = useState("");
  const [reports, setReports] = useState([]);
  const [receipt, setReceipt] = useState(null);

  useEffect(() => {
    try {
      const mine = JSON.parse(localStorage.getItem("bs_fisher_reports") || "[]");
      setReports(mine);
    } catch {}
  }, []);

  function locate() {
    setPosErr(null);
    if (!navigator.geolocation) {
      setPosErr("تحديد الموقع غير مدعوم في هذا المتصفح");
      return;
    }
    navigator.geolocation.getCurrentPosition(
      (p) => setPos({ lat: p.coords.latitude, lon: p.coords.longitude }),
      () => setPosErr("لم نتمكن من تحديد الموقع — اكتب الوصف يدويًا"),
      { timeout: 8000 }
    );
  }

  function submit(e) {
    e.preventDefault();
    const id = "RPT-" + String(413 + reports.length).padStart(4, "0");
    const r = {
      id,
      when: "الآن",
      where: pos ? coarse(pos.lat, pos.lon) : "الموقع غير محدد",
      note: note || "بدون ملاحظات",
      status: "تم الاستلام — بانتظار الفحص",
      tone: "ok",
    };
    const next = [r, ...reports];
    setReports(next);
    try {
      localStorage.setItem("bs_fisher_reports", JSON.stringify(next));
    } catch {}
    setReceipt(id);
    setPhoto(null);
    setNote("");
    setPos(null);
  }

  return (
    <main className="wrap">
      <header className="top">
        <div className="logo">بلوم شيلد</div>
        <div className="sub">تطبيق الصيادين — نموذج أولي</div>
      </header>

      <div className="advisory">
        <strong>تنبيه ملاحي (تجريبي):</strong> نشاط محتمل للطحالب قرب المأخذ الساحلي
        خلال الأيام القادمة. إن رأيت تغيّرًا في لون الماء، صوّره وأبلغ — تحذيرك قد
        يسبق الرصد الرسمي.
      </div>

      <form className="card" onSubmit={submit}>
        <h2>أبلغ عمّا تراه</h2>

        <label className="capture">
          <input
            type="file"
            accept="image/*"
            capture="environment"
            onChange={(e) => setPhoto(e.target.files?.[0] || null)}
          />
          {photo ? (
            <span className="photo-name">{photo.name}</span>
          ) : (
            <span className="capture-btn">📷 التقط صورة للماء</span>
          )}
        </label>

        <button type="button" className="ghost" onClick={locate}>
          📍 {pos ? coarse(pos.lat, pos.lon) : "حدد موقعي (تقريب فقط)"}
        </button>
        {posErr && <p className="err">{posErr}</p>}

        <div className="row">
          <span>حالة البحر:</span>
          {SEA_STATES.map((s) => (
            <button
              type="button"
              key={s}
              className={"chip" + (sea === s ? " on" : "")}
              onClick={() => setSea(s)}
            >
              {s}
            </button>
          ))}
        </div>

        <textarea
          rows={2}
          placeholder="ملاحظة اختيارية — اللون، الرغوة، الروائح، أسماك ميتة…"
          value={note}
          onChange={(e) => setNote(e.target.value)}
        />

        <button className="send" type="submit">
          إرسال البلاغ
        </button>

        {receipt && (
          <div className="receipt">
            تم استلام البلاغ <b>{receipt}</b>. سيُفحص ويُطابق مع رصد الأقمار
            الصناعية، ولا يتخذ أي إجراء قبل التأكيد.
          </div>
        )}

        <p className="fine">
          نموذج أولي: كل شيء يُحفظ على جهازك فقط ولا يُرسل إلى أي جهة. الصورة ليست
          تأكيدًا مخبريًا — المصنع هو من يؤكد بالفحص المختبري.
        </p>
      </form>

      <section className="card">
        <h2>آخر البلاغات (خريطة الصيادين)</h2>
        <ul className="feed">
          {[...reports, ...SEED_REPORTS].map((r, i) => (
            <li key={r.id + i} className={r.tone}>
              <span className="rid">{r.id}</span>
              <span className="rwhen">{r.when}</span>
              <span className="rwhere">{r.where}</span>
              <span className="rnote">{r.note}</span>
              <span className="rstat">{r.status}</span>
            </li>
          ))}
        </ul>
        <p className="fine">
          البلاغات المؤشر عليها «تجريبي» أمثلة للعرض فقط. البلاغات تُعرض مجتمعة
          للصيادين وللمصنع — معلومة «أين ومتى» تفيد الجميع.
        </p>
      </section>

      <footer className="foot">
        بلوم شيلد — نموذج أولي لمعرض مياه الثون ٢٠٢٦ · لا يتضمن إنذارًا رسميًا
      </footer>
    </main>
  );
}
