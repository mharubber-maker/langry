import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "لانجري ERP | لوحة تشغيل المصنع",
  description: "واجهة تشغيل احترافية للمشتريات والعمليات والمالية باللهجة المصرية.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="ar" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
