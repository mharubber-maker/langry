"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewWarehousePage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ المخزن بنجاح!"); window.location.href = "/master-data/warehouses"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إضافة مخزن جديد" description="تكويد موقع تخزيني جديد سواء كان مخزن رئيسي، فرعي، أو صالة إنتاج." badge="تكويد مخزن" />
      <SectionCard title="بيانات المخزن">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>اسم المخزن</label><input type="text" required className="form-control" /></div>
            <div className="form-group"><label>نوع المخزن</label><select className="form-control"><option>مخزن خامات</option><option>مخزن منتج تام</option><option>صالة تشغيل</option></select></div>
          </div>
          <div className="form-group"><label>الموقع الجغرافي / الوصف</label><input type="text" className="form-control" /></div>
          <div className="form-actions"><Link href="/master-data/warehouses" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "حفظ المخزن"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
