"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewPurchaseReceiptPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
  const addRow = () => setRows([...rows, rows.length + 1]);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ إذن الاستلام بنجاح!"); window.location.href = "/inventory/receipts"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="المخازن" title="إنشاء إذن استلام مشتريات" description="تسجيل استلام بضاعة أو خامات من مورد بناءً على أمر شراء مسبق." badge="إضافة للمخزن" />
      <SectionCard title="تفاصيل إذن الاستلام">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>المورد</label><select required className="form-control"><option value="">-- اختر المورد --</option><option value="1">مصنع الغزل والنسيج</option><option value="2">شركة بلاستيك الشرق</option></select></div>
            <div className="form-group"><label>مرجع أمر الشراء</label><select required className="form-control"><option value="">-- اختر أمر الشراء --</option><option value="PO-2604-001">PO-2604-001</option></select></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>المخزن المستلم</label><select required className="form-control"><option value="">-- اختر المخزن --</option><option value="1">مخزن الخامات الرئيسي</option></select></div>
            <div className="form-group"><label>تاريخ الاستلام</label><input type="date" required className="form-control" defaultValue={new Date().toISOString().split('T')[0]} /></div>
          </div>
          <h3 className="mini-title" style={{ marginTop: "24px", marginBottom: "16px" }}>الأصناف المستلمة</h3>
          <table className="form-table">
            <thead><tr><th>الصنف</th><th>الكمية المستلمة</th><th>ملاحظات الفحص</th></tr></thead>
            <tbody>{rows.map(rowId => (<tr key={rowId}><td><select className="form-control" required><option value="1">خيط قطن درجة أولى</option></select></td><td><input type="number" className="form-control" min="1" defaultValue="100" required /></td><td><input type="text" className="form-control" placeholder="سليم..." /></td></tr>))}</tbody>
          </table>
          <button type="button" className="ghost-btn" style={{ marginTop: "12px", marginBottom: "24px" }} onClick={addRow}>+ إضافة صنف</button>
          <div className="form-actions"><Link href="/inventory/receipts" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "تأكيد الاستلام"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
