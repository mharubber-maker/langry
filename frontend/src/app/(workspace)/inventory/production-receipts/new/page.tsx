"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewProductionReceiptPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
  const addRow = () => setRows([...rows, rows.length + 1]);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم استلام الإنتاج بنجاح!"); window.location.href = "/inventory/production-receipts"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="المخازن" title="تسجيل استلام منتج تام" description="استلام البضاعة التامة الصنع من خطوط الإنتاج لإضافتها لمخزن المنتج التام." badge="استلام إنتاج" />
      <SectionCard title="تفاصيل إذن الاستلام">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>أمر الإنتاج</label><select required className="form-control"><option value="">-- اختر أمر الإنتاج --</option><option value="PRD-2604-001">PRD-2604-001</option></select></div>
            <div className="form-group"><label>المخزن المستلم</label><select required className="form-control"><option value="">-- اختر المخزن --</option><option value="2">مخزن المنتج التام الرئيسي</option></select></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>تاريخ الاستلام</label><input type="date" required className="form-control" defaultValue={new Date().toISOString().split('T')[0]} /></div>
            <div className="form-group"><label>درجة الفرز</label><select required className="form-control"><option value="1">فرز أول</option><option value="2">فرز ثاني</option></select></div>
          </div>
          <h3 className="mini-title" style={{ marginTop: "24px", marginBottom: "16px" }}>الأصناف التامة المستلمة</h3>
          <table className="form-table">
            <thead><tr><th>الصنف التام</th><th>الكمية المستلمة</th><th>ملاحظات الجودة</th></tr></thead>
            <tbody>{rows.map(rowId => (<tr key={rowId}><td><select className="form-control" required><option value="1">طقم لانجري قطن (L)</option></select></td><td><input type="number" className="form-control" min="1" defaultValue="200" required /></td><td><input type="text" className="form-control" placeholder="مطابق للمواصفات" /></td></tr>))}</tbody>
          </table>
          <button type="button" className="ghost-btn" style={{ marginTop: "12px", marginBottom: "24px" }} onClick={addRow}>+ إضافة صنف</button>
          <div className="form-actions"><Link href="/inventory/production-receipts" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "اعتماد استلام المنتج"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
