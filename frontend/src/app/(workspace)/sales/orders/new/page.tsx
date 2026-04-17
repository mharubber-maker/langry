"use client";

import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewSalesOrderPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);

  const addRow = () => setRows([...rows, rows.length + 1]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    // Simulate API call
    setTimeout(() => {
      setIsSubmitting(false);
      alert("تم حفظ أمر البيع بنجاح!");
      window.location.href = "/sales/orders";
    }, 1000);
  };

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المبيعات"
        title="إنشاء أمر بيع جديد"
        description="تسجيل طلب عميل جديد وتحديد الأصناف والكميات المطلوبة تمهيداً لصرفها وفوترتها."
        badge="أمر بيع"
      />

      <SectionCard title="تفاصيل الأمر التجاري">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group">
              <label>العميل</label>
              <select required className="form-control">
                <option value="">-- اختر العميل --</option>
                <option value="1">شركة التوفيق للتجارة</option>
                <option value="2">محلات الأمل</option>
                <option value="3">مؤسسة النور</option>
              </select>
            </div>
            <div className="form-group">
              <label>تاريخ الأمر</label>
              <input type="date" required className="form-control" defaultValue={new Date().toISOString().split('T')[0]} />
            </div>
          </div>

          <h3 className="mini-title" style={{ marginTop: "24px", marginBottom: "16px" }}>الأصناف المطلوبة</h3>
          
          <table className="form-table">
            <thead>
              <tr>
                <th>الصنف</th>
                <th>الكمية</th>
                <th>السعر المتفق عليه</th>
                <th>الإجمالي</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((rowId) => (
                <tr key={rowId}>
                  <td>
                    <select className="form-control" required>
                      <option value="">-- اختر --</option>
                      <option value="1">لانجري قطن موديل A</option>
                      <option value="2">لانجري حرير موديل B</option>
                    </select>
                  </td>
                  <td>
                    <input type="number" className="form-control" min="1" defaultValue="1" required />
                  </td>
                  <td>
                    <input type="number" className="form-control" min="1" defaultValue="150" required />
                  </td>
                  <td>
                    <span style={{ padding: "8px", display: "block", color: "var(--muted)" }}>150 EGP</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          
          <button type="button" className="ghost-btn" style={{ marginTop: "12px", marginBottom: "24px" }} onClick={addRow}>+ إضافة صنف آخر</button>

          <div className="form-actions">
            <Link href="/sales" className="ghost-btn">إلغاء</Link>
            <button type="submit" className="primary-btn" disabled={isSubmitting}>
              {isSubmitting ? "جاري الحفظ..." : "حفظ وتأكيد الأمر"}
            </button>
          </div>
        </form>
      </SectionCard>
    </div>
  );
}
