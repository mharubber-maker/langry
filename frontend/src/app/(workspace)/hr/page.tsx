import { Hero } from "@/features/dashboard/components/hero";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";

export default function HRPage() {
  return (
    <div className="page-stack">
      <Hero
        eyebrow="شئون العاملين"
        title="إدارة الموظفين والرواتب والعهد"
        description="هنا بتدير سجلات الموظفين، الحضور والانصراف، والمدفوعات الخاصة بهم."
        badge="الموظفون ← الرواتب ← العهد"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/hr/employees"
          eyebrow="القوى العاملة"
          value="0"
          title="موظف نشط"
          description="إجمالي عدد الموظفين المسجلين حالياً."
          accent="blue"
        />
        <MetricCard
          href="/hr/payments"
          eyebrow="المالية"
          value="0.00"
          title="مدفوعات الشهر"
          description="إجمالي الرواتب والمدفوعات المصروفة للموظفين."
          accent="amber"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="سجلات الموظفين"
          title="الموظفون"
          description="عرض وإدارة بيانات الموظفين بالشركة."
          action={<Link href="/hr/employees" className="ghost-btn">إدارة الموظفين</Link>}
        >
          <p className="empty-table">سيتم إضافة جدول الموظفين قريباً.</p>
        </SectionCard>

        <SectionCard
          kicker="الحركات المالية"
          title="مدفوعات العاملين"
          description="تسجيل ومتابعة الرواتب والسلف والمكافآت."
          action={<Link href="/hr/payments" className="ghost-btn">إدارة المدفوعات</Link>}
        >
          <p className="empty-table">سيتم إضافة جدول المدفوعات قريباً.</p>
        </SectionCard>
      </div>
    </div>
  );
}
