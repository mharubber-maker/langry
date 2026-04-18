import { getSalesSnapshot } from "@/features/sales/api/get-sales-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { formatMoney } from "@/shared/lib/format";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function SalesPage() {
  const data = await getSalesSnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="إدارة المبيعات"
        title="من طلب العميل لغاية الفوترة والتحصيل."
        description="هنا بتدير دورة المبيعات بالكامل، من استلام أوامر البيع وتأكيدها، ومتابعة الفواتير المصدرة والتحصيل المالي."
        badge="أمر بيع ← صرف بضاعة ← فاتورة مبيعات"
      />

      <SectionCard
        kicker="رفع صور وطرق دفع"
        title="صور التصاميم ونقدي أو فودافون كاش أو إنستاباي"
        description="من هذه الصفحة ادخل على «إنشاء أمر بيع» أو «فاتورة جديدة»؛ في أول بطاقة في النموذج ستجد مربع رفع الصور وأزرار طريقة الدفع وصور التحويل."
        action={
          <div style={{ display: "flex", flexWrap: "wrap", gap: 10 }}>
            <Link href="/sales/orders/new" className="primary-btn">
              أمر بيع جديد (مرفقات ودفع)
            </Link>
            <Link href="/sales/invoices/new" className="ghost-btn">
              فاتورة جديدة (مرفقات ودفع)
            </Link>
          </div>
        }
      >
        <p className="empty-table" style={{ margin: 0 }}>
          لو الحقول مش ظاهرة: أعد بناء صورة الواجهة أو استخدم compose.dev.yaml مع ربط مجلد frontend.
        </p>
      </SectionCard>

      <section className="metrics-grid">
        <MetricCard
          href="/sales/orders"
          eyebrow="الطلبات"
          value={String(data.salesOrders.length)}
          title="أوامر البيع"
          description="إجمالي طلبات العملاء المسجلة في النظام."
          accent="blue"
        />
        <MetricCard
          href="/sales/invoices"
          eyebrow="الفواتير"
          value={String(data.salesInvoices.length)}
          title="فواتير المبيعات"
          description="الفواتير المصدرة للعملاء الجاهزة للتحصيل."
          accent="amber"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="طلبات العملاء"
          title="أوامر البيع النشطة"
          description="أوامر البيع اللي تم استلامها من العملاء ومحتاجة تأكيد وتجهيز."
          action={<Link href="/sales/orders/new" className="ghost-btn">إنشاء أمر بيع</Link>}
        >
          <DataTable
            emptyMessage="لا يوجد أوامر بيع حالياً."
            rows={data.salesOrders}
            columns={[
              { key: "order_no", label: "رقم الأمر", render: (row) => row.order_no },
              { key: "customer_id", label: "العميل", render: (row) => row.customer_id },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.status} />,
              },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="المطالبات المالية"
          title="فواتير المبيعات"
          description="فواتير البيع المصدرة للعملاء واللي بتمثل استحقاقات مالية."
          action={<Link href="/sales/invoices/new" className="ghost-btn">إصدار فاتورة</Link>}
        >
          <DataTable
            emptyMessage="لا يوجد فواتير مبيعات حالياً."
            rows={data.salesInvoices}
            columns={[
              { key: "invoice_no", label: "رقم الفاتورة", render: (row) => row.invoice_no },
              { key: "customer_id", label: "العميل", render: (row) => row.customer_id },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.status} />,
              },
            ]}
          />
        </SectionCard>
      </div>
    </div>
  );
}
