"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewProductPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم حفظ الصنف بنجاح!"); window.location.href = "/master-data/products"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إضافة صنف جديد" description="تكويد منتج تام، خامة، أو مادة تعبئة وتغليف جديدة على النظام." badge="تكويد صنف" />
      <SectionCard title="بيانات الصنف">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>اسم الصنف</label><input type="text" required className="form-control" placeholder="أدخل اسم الصنف" /></div>
            <div className="form-group"><label>الكود (SKU)</label><input type="text" required className="form-control" placeholder="كود فريد للصنف" /></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>نوع الصنف</label><select required className="form-control"><option value="RAW_MATERIAL">خامة (Raw Material)</option><option value="FINISHED_PRODUCT">منتج تام (Finished Product)</option><option value="PACKAGING">مادة تعبئة (Packaging)</option></select></div>
            <div className="form-group"><label>وحدة القياس القياسية</label><select required className="form-control"><option value="Piece">قطعة</option><option value="Kg">كيلوجرام</option><option value="Meter">متر</option></select></div>
          </div>
          <div className="form-group"><label>وصف الصنف</label><textarea className="form-control" rows={3}></textarea></div>
          <div className="form-actions"><Link href="/master-data/products" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الحفظ..." : "حفظ التكويد"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
