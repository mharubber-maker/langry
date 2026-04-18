import { getProcurementSnapshot } from "@/features/procurement/api/get-procurement-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { FlowRail } from "@/features/procurement/components/flow-rail";
import { formatMoney } from "@/shared/lib/format";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function ProcurementPage() {
  const data = await getProcurementSnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="قيادة المشتريات"
        title="من احتياج داخلي لقرار توريد واضح من غير أي مناطق ضبابية."
        description="الصفحة ماشية بنفس مسار الباك إند الحقيقي: طلب شراء، طلب عروض أسعار، عروض الموردين، قرار ترسية، وبعدها أمر شراء. المقارنة والتسعير هنا أساس القرار مش ملاحظات جانبية."
        badge="طلب شراء ← طلب عروض ← عروض موردين ← ترسية ← أمر شراء"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/master-data/suppliers"
          eyebrow="الكتالوج"
          value={String(data.supplierPrices.length)}
          title="أسعار موردين مفهرسة"
          description="أسطر أسعار جاهزة للاستخدام بتسرّع تجهيز عروض الأسعار."
          accent="blue"
        />
        <MetricCard
          href="/procurement/rfqs"
          eyebrow="المسار"
          value={String(data.quotations.length)}
          title="عروض موردين نشطة"
          description="عروض تجارية قابلة للتفاوض ومربوطة بطلبات العروض وطلبات الشراء."
          accent="amber"
        />
        <MetricCard
          href="/procurement/rfqs"
          eyebrow="القرار"
          value={data.comparison[0] ? formatMoney(data.comparison[0].total_amount) : "لسه مفيش ترسية"}
          title="أفضل عرض حاليًا"
          description="أعلى نتيجة تجارية موزونة بناءً على آخر مصفوفة مقارنة."
          accent="mint"
        />
        <MetricCard
          href="/procurement/orders"
          eyebrow="الالتزام"
          value={String(data.purchaseOrders.length)}
          title="أوامر شراء مُصدرة"
          description="الالتزام التجاري بيحصل بعد انضباط التوريد، مش قبله."
          accent="coral"
        />
      </section>

      <SectionCard
        kicker="رفع صور وطرق دفع"
        title="أمر شراء جديد: تصاميم ودفع"
        description="في صفحة «أمر شراء جديد» ستجد في البطاقة الأولى رفع صور التصاميم واختيار نقدي أو فودافون كاش أو إنستاباي وصور التحويل."
        action={
          <Link href="/procurement/orders/new" className="primary-btn">
            أمر شراء جديد (مرفقات ودفع)
          </Link>
        }
      >
        <p className="empty-table" style={{ margin: 0 }}>
          لو التعديلات مش ظاهرة: أعد بناء صورة الواجهة أو استخدم compose.dev.yaml مع ربط مجلد frontend.
        </p>
      </SectionCard>

      <SectionCard
        kicker="تدفق المستندات"
        title="مسار المشتريات"
        description="شريط بصري واحد بيوضح حركة الأحجام الحالية عبر دورة التوريد."
        action={<Link href="/procurement/requests/new" className="ghost-btn">طلب شراء جديد</Link>}
      >
        <FlowRail
          counts={{
            requests: data.purchaseRequests.length,
            rfqs: data.rfqs.length,
            quotations: data.quotations.length,
            orders: data.purchaseOrders.length,
          }}
        />
      </SectionCard>

      <div className="content-grid">
        <SectionCard
          kicker="مصفوفة المقارنة"
          title="ترتيب آخر طلب عروض"
          description="الترتيب مبني على الوزن التجاري ومدة التوريد حسب سياسة التقييم في الباك إند."
          action={<Link href="/procurement/rfqs" className="ghost-btn">عرض التفاصيل</Link>}
        >
          <DataTable
            emptyMessage="مفيش عروض قابلة للمقارنة لحد دلوقتي."
            rows={data.comparison}
            columns={[
              { key: "rank", label: "الترتيب", render: (row) => `#${row.rank}` },
              { key: "supplier", label: "المورد", render: (row) => row.supplier_id },
              {
                key: "amount",
                label: "إجمالي القيمة",
                render: (row) => formatMoney(row.total_amount),
              },
              {
                key: "lead",
                label: "زمن التوريد",
                render: (row) => `${row.max_lead_time_days} يوم`,
              },
              {
                key: "score",
                label: "إجمالي النقاط",
                render: (row) => row.total_score,
              },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="كتالوج الموردين"
          title="جاهزية التسعير"
          description="محرك التوريد يقدر يسحب مباشرة من الكتالوج ده لتجهيز مسودات عروض أولية."
          action={<Link href="/master-data/suppliers" className="ghost-btn">إدارة الكتالوج</Link>}
        >
          <DataTable
            emptyMessage="لسه مفيش أسعار موردين مُعرّفة."
            rows={data.supplierPrices.slice(0, 6)}
            columns={[
              { key: "supplier", label: "المورد", render: (row) => row.supplier_id },
              { key: "product", label: "الصنف", render: (row) => row.product_id },
              {
                key: "price",
                label: "سعر الوحدة",
                render: (row) => formatMoney(row.unit_price, row.currency_code),
              },
              {
                key: "lead",
                label: "زمن التوريد",
                render: (row) => `${row.lead_time_days} يوم`,
              },
            ]}
          />
        </SectionCard>
      </div>

      <SectionCard
        kicker="الالتزامات التجارية"
        title="أوامر الشراء المصدرة"
        description="أوامر الشراء دلوقتي محتفظة بمرجعية العرض، عشان التتبع يفضل واضح بعد انتهاء التوريد."
        action={<Link href="/procurement/orders/new" className="ghost-btn">أمر شراء مباشر</Link>}
      >
        <DataTable
          emptyMessage="لسه مفيش أوامر شراء."
          rows={data.purchaseOrders}
          columns={[
            { key: "po", label: "رقم الأمر", render: (row) => row.order_no },
            { key: "supplier", label: "المورد", render: (row) => row.supplier_id },
            {
              key: "quotation",
              label: "مرجع عرض السعر",
              render: (row) => row.supplier_quotation_id || "أمر مباشر",
            },
            {
              key: "status",
              label: "الحالة",
              render: (row) => <StatusPill value={row.status} />,
            },
          ]}
        />
      </SectionCard>
    </div>
  );
}
