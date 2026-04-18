import { Hero } from "@/features/dashboard/components/hero";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";

export default function LogisticsPage() {
  return (
    <div className="page-stack">
      <Hero
        eyebrow="الشحن والتوزيع"
        title="إدارة الشحنات وخطوط التوزيع"
        description="متابعة أوامر الشحن، التوصيل للعملاء، وتكاليف النقل والتوزيع."
        badge="أمر بيع ← أمر شحن ← توصيل"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/logistics/shipping-orders"
          eyebrow="الشحنات"
          value="0"
          title="أمر شحن نشط"
          description="إجمالي أوامر الشحن قيد التنفيذ أو التوصيل."
          accent="blue"
        />
        <MetricCard
          href="/logistics/costs"
          eyebrow="التكاليف"
          value="0.00"
          title="تكاليف الشحن"
          description="إجمالي تكاليف النقل المسجلة في الفترة الحالية."
          accent="mint"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="إدارة العمليات"
          title="أوامر الشحن"
          description="متابعة أوامر الشحن الصادرة بناءً على فواتير المبيعات."
          action={<Link href="/logistics/shipping-orders" className="ghost-btn">إدارة الشحن</Link>}
        >
          <p className="empty-table">سيتم إضافة جدول أوامر الشحن قريباً.</p>
        </SectionCard>

        <SectionCard
          kicker="التوزيع"
          title="خطوط التوزيع"
          description="إدارة مسارات التوزيع والمناديب."
          action={<Link href="/logistics/distribution" className="ghost-btn">إدارة التوزيع</Link>}
        >
          <p className="empty-table">سيتم إضافة جدول خطوط التوزيع قريباً.</p>
        </SectionCard>
      </div>
    </div>
  );
}
