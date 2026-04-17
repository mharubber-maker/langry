"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewPostingPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ سياسة الترحيل بنجاح!"); window.location.href = "/finance/postings"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="المالية والتكاليف" title="إنشاء سياسة ترحيل جديدة" description="تعريف التوجيه المحاسبي الآلي لحركة أو مستند تشغيلي معين." badge="قاعدة ترحيل" />
      <SectionCard title="إعدادات الربط المحاسبي">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>نوع المستند التشغيلي</label><select required className="form-control"><option value="">-- اختر --</option><option value="PURCHASE_RECEIPT">إذن استلام مشتريات</option><option value="SALES_INVOICE">فاتورة مبيعات</option><option value="MATERIAL_ISSUE">إذن صرف خامات</option></select></div>
            <div className="form-group"><label>الحدث (Event Code)</label><input type="text" className="form-control" placeholder="مثال: POST_RECEIPT" required /></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>حساب المدين الدائم (Debit)</label><input type="text" className="form-control" placeholder="كود الحساب في الدليل..." required /></div>
            <div className="form-group"><label>حساب الدائن الدائم (Credit)</label><input type="text" className="form-control" placeholder="كود الحساب في الدليل..." required /></div>
          </div>
          <div className="form-group"><label>مفتاح الترحيل (Posting Key)</label><input type="text" className="form-control" placeholder="مثال: PR-INV-001" required /></div>
          <div className="form-actions"><Link href="/finance/postings" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "حفظ وتفعيل القاعدة"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
