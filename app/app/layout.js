import "./globals.css";

export const metadata = {
  title: "بلوم شيلد — تطبيق الصيادين",
  description: "أبلغ عن تغيّر لون الماء قبالة الساحل — نموذج أولي",
};

export default function RootLayout({ children }) {
  return (
    <html lang="ar" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
