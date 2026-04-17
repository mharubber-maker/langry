"use client";
import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";
import { useState } from "react";

export default function NewProductionOrderPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const handleSubmit = (e: React.FormEvent) => { e.preventDefault(); setIsSubmitting(true); setTimeout(() => { setIsSubmitting(false); alert("تم إنشاء أمر الإنتاج بنجاح!"); window.location.href = "/operations/orders"; }, 1000); };
  return (
    <div className="page-stack">
      <Hero eyebrow="العمليات والتصنيع" title="إنشاء أمر إنتاج جديد" description="توجيه صالة الإنتاج لبدء تصنيع صنف معين بناءً على خطة المبيعات أو خطة الإنتاج." badge="أمر تشغيل" />
      <SectionCard title="تفاصيل أمر التشغيل">
        <form onSubmit={handleSubmit} className="standard-form">
          <div className="form-row">
            <div className="form-group"><label>الصنف المراد إنتاجه</label><select required className="form-control"><option value="">-- اختر الصنف التام --</option><option value="1">طقم لانجري قطن (L)</option></select></div>
            <div className="form-group"><label>الكمية المخططة</label><input type="number" className="form-control" min="1" defaultValue="500" required /></div>
          </div>
          <div className="form-row">
            <div className="form-group"><label>تاريخ البدء المتوقع</label><input type="date" required className="form-control" defaultValue={new Date().toISOString().split('T')[0]} /></div>
            <div className="form-group"><label>تاريخ الانتهاء المخطط</label><input type="date" required className="form-control" /></div>
          </div>
          <div className="form-group"><label>ملاحظات إضافية للصالة</label><textarea className="form-control" rows={3}></textarea></div>
          <div className="form-actions"><Link href="/operations/orders" className="ghost-btn">إلغاء</Link><button type="submit" className="primary-btn" disabled={isSubmitting}>{isSubmitting ? "جاري الإصدار..." : "إصدار أمر الإنتاج"}</button></div>
        </form>
      </SectionCard>
    </div>
  );
}
