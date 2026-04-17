"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewSupplierPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ المورد بنجاح!"); window.location.href = "/master-data/suppliers"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إضافة مورد جديد" description="تكويد مورد جديد لربطه بعروض الأسعار وأوامر الشراء." badge="تكويد مورد" />
      <SectionCard title="بيانات المورد">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>اسم المورد / الشركة</label><input type="text" required className="form-control" /></div>
            <div className="form-group"><label>البريد الإلكتروني</label><input type="email" className="form-control" /></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>رقم الهاتف</label><input type="text" className="form-control" /></div>
            <div className="form-group"><label>الرقم الضريبي</label><input type="text" className="form-control" /></div>
          </div>
          <div className="form-group"><label>تصنيف المورد</label><select className="form-control"><option>مورد خامات رئيسية</option><option>مورد مواد تعبئة</option><option>مورد خدمات عامة</option></select></div>
          <div className="form-actions"><Link href="/master-data/suppliers" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "حفظ المورد"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
