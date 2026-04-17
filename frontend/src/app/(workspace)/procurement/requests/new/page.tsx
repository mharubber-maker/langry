"use client";

import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewPurchaseRequestPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);

  const addRow = () => setRows([...rows, rows.length + 1]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    // Simulate API call
    setTimeout(() => {
      setIsSubmitting(false);
      alert("تم إرسال طلب الشراء بنجاح!");
      window.location.href = "/procurement";
    }, 1000);
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المشتريات"
        title="إنشاء طلب احتياج / شراء"
        description="تسجيل الاحتياجات الداخلية من الخامات والأدوات لتوجيهها إلى قسم المشتريات للتسعير."
        badge="طلب شراء داخلي"
      />

      <SectionCard title="تفاصيل الطلب الأساسية">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group">
              <label>القسم الطالب</label>
              <select required className="form-control">
                <option value="">-- اختر القسم --</option>
                <option value="1">صالة الإنتاج (خط 1)</option>
                <option value="2">التشطيب والتغليف</option>
                <option value="3">المخازن العامة</option>
              </select>
            </div>
            <div className="form-group">
              <label>تاريخ الاحتياج المتوقع</label>
              <input type="date" required className="form-control" />
            </div>
          </div>

          <div className="form-group">
            <label>ملاحظات إضافية للمشتريات (اختياري)</label>
            <textarea className="form-control" rows={3} placeholder="اكتب أي ملاحظات فنية أو تفضيلات..."></textarea>
          </div>

          <h3 className="mini-title" style={{ marginTop: "24px", marginBottom: "16px" }}>قائمة الخامات المطلوبة</h3>
          
          <table className="form-table">
            <thead>
              <tr>
                <th>الخامة / الصنف</th>
                <th>الكمية المطلوبة</th>
                <th>وحدة القياس</th>
                <th>ملاحظات</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((rowId) => (
                <tr key={rowId}>
                  <td>
                    <input type="text" className="form-control" placeholder="مثال: خيط قطن أبيض..." required />
                  </td>
                  <td>
                    <input type="number" className="form-control" min="1" defaultValue="10" required />
                  </td>
                  <td>
                    <select className="form-control" required>
                      <option value="kg">كيلو</option>
                      <option value="box">بكرة</option>
                      <option value="meter">متر</option>
                    </select>
                  </td>
                  <td>
                    <input type="text" className="form-control" placeholder="مواصفات..." />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          
          <button type="button" className="ghost-btn" style={{ marginTop: "12px", marginBottom: "24px" }} onClick={addRow}>+ إضافة سطر جديد</button>

          <div className="form-actions">
            <Link href="/procurement" className="ghost-btn">إلغاء</Link>
            <button type="submit" className="primary-btn" disabled={isSubmitting}>
              {isSubmitting ? "جاري الإرسال..." : "إرسال طلب الشراء"}
            </button>
          </div>
        </form>
      </SectionCard>
    </div>
  );
}
