"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewMaterialIssuePage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [rows, setRows] = useState([1]);
  const addRow = () => setRows([...rows, rows.length + 1]);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ إذن الصرف بنجاح!"); window.location.href = "/inventory/issues"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="المخازن" title="إنشاء إذن صرف خامات" description="تسجيل منصرف خامات ومواد تعبئة لتغذية أمر إنتاج." badge="صرف خامات" />
      <SectionCard title="تفاصيل إذن الصرف">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>أمر الإنتاج</label><select required className="form-control"><option value="">-- اختر أمر الإنتاج --</option><option value="PRD-2604-001">PRD-2604-001</option></select></div>
            <div className="form-group"><label>المخزن المنصرف منه</label><select required className="form-control"><option value="">-- اختر المخزن --</option><option value="1">مخزن الخامات الرئيسي</option></select></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>تاريخ الصرف</label><input type="date" required className="form-control" defaultValue={new Date().toISOString().split('T')[0]} /></div>
            <div className="form-group"><label>القسم المستلم</label><input type="text" required className="form-control" defaultValue="صالة الإنتاج رقم 1" /></div>
          </div>
          <h3 className="mini-title" style={{ marginTop: "24px", marginBottom: "16px" }}>الأصناف المنصرفة</h3>
          <table className="form-table">
            <thead><tr><th>الصنف</th><th>الكمية المنصرفة</th><th>ملاحظات</th></tr></thead>
            <tbody>{rows.map(rowId => (<tr key={rowId}><td><select className="form-control" required><option value="1">قماش قطن 100%</option></select></td><td><input type="number" className="form-control" min="1" defaultValue="500" required /></td><td><input type="text" className="form-control" placeholder="طبقا للـ BOM" /></td></tr>))}</tbody>
          </table>
          <button type="button" className="ghost-btn" style={{ marginTop: "12px", marginBottom: "24px" }} onClick={addRow}>+ إضافة صنف</button>
          <div className="form-actions"><Link href="/inventory/issues" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "اعتماد الصرف"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
