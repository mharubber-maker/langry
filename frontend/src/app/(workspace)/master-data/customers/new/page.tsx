"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewCustomerPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ العميل بنجاح!"); window.location.href = "/master-data/customers"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إضافة عميل جديد" description="تكويد عميل جديد لربطه بأوامر البيع والفواتير." badge="تكويد عميل" />
      <SectionCard title="بيانات العميل">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>اسم العميل / الشركة</label><input type="text" required className="form-control" /></div>
            <div className="form-group"><label>البريد الإلكتروني</label><input type="email" className="form-control" /></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>رقم الهاتف</label><input type="text" className="form-control" /></div>
            <div className="form-group"><label>الرقم الضريبي</label><input type="text" className="form-control" /></div>
          </div>
          <div className="form-group"><label>عنوان الفوترة</label><textarea className="form-control" rows={2}></textarea></div>
          <div className="form-actions"><Link href="/master-data/customers" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "حفظ العميل"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
