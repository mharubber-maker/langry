import { fetchApi } from "@/shared/lib/api";
import {
  MaterialIssueRow,
  ProductionOrderRow,
  ProductionReceiptRow,
} from "@/shared/types/api";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function OperationsPage() {
  const [productionOrders, materialIssues, productionReceipts] = await Promise.all([
    fetchApi<ProductionOrderRow[]>("/production-orders/", []),
    fetchApi<MaterialIssueRow[]>("/material-issues/", []),
    fetchApi<ProductionReceiptRow[]>("/production-receipts/", []),
  ]);

  return (
    <div className="page-stack">
      <Hero
        eyebrow="العمليات"
        title="رؤية واضحة لأرض المصنع وتقليل النقلات اللي من غير تتبع."
        description="التصميم بيركز على العلاقة بين أوامر الإنتاج المُفرج عنها، صرف الخامات، واستلام المنتج النهائي عشان أي خلل في التنفيذ يبان بدري."
        badge="مسار المصنع"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/operations/orders"
          eyebrow="الأوامر"
          value={String(productionOrders.length)}
          title="أوامر إنتاج تحت المتابعة"
          description="أوامر الشغل المفرج عنها واللي قيد التنفيذ ظاهرة لفريق العمليات."
          accent="blue"
        />
        <MetricCard
          href="/inventory/issues"
          eyebrow="الاستهلاك"
          value={String(materialIssues.length)}
          title="حركات صرف خامات مسجلة"
          description="صرف الخامات متربط بأوامر الإنتاج عشان المراجعة تبقى دقيقة."
          accent="amber"
        />
        <MetricCard
          href="/inventory/production-receipts"
          eyebrow="الاستلام"
          value={String(productionReceipts.length)}
          title="استلامات إنتاج مسجلة"
          description="تأكيدات الاستلام اللي بتنقل التشغيل تحت التنفيذ لمنتج جاهز."
          accent="mint"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="طابور التنفيذ"
          title="أوامر الإنتاج"
          description="أوامر الشغل المفرج عنها مع مقارنة الكمية المخططة بالمستلمة."
          action={<Link href="/operations/orders/new" className="ghost-btn">أمر إنتاج جديد</Link>}
        >
          <DataTable
            emptyMessage="لسه مفيش أوامر إنتاج."
            rows={productionOrders}
            columns={[
              { key: "orderNo", label: "الأمر", render: (row) => row.order_no },
              { key: "product", label: "الصنف", render: (row) => row.product_id },
              {
                key: "qty",
                label: "مخطط / مستلم",
                render: (row) => `${row.planned_quantity} / ${row.received_quantity}`,
              },
              { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="إشارات التنفيذ"
          title="مؤشرات الصرف والاستلام"
          description="المستندين الأكثر كشفًا لعدم الاتزان على أرض المصنع."
        >
          <div className="dual-stack">
            <div>
              <h3 className="mini-title">إذن صرف خامات</h3>
              <DataTable
                emptyMessage="مفيش أذون صرف خامات مسجلة."
                rows={materialIssues.slice(0, 5)}
                columns={[
                  { key: "issue", label: "رقم الإذن", render: (row) => row.issue_no },
                  { key: "order", label: "أمر الإنتاج", render: (row) => row.production_order_id },
                  { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
            <div>
              <h3 className="mini-title">استلامات الإنتاج</h3>
              <DataTable
                emptyMessage="مفيش استلامات إنتاج مسجلة."
                rows={productionReceipts.slice(0, 5)}
                columns={[
                  { key: "receipt", label: "رقم الاستلام", render: (row) => row.receipt_no },
                  { key: "order", label: "أمر الإنتاج", render: (row) => row.production_order_id },
                  { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
          </div>
        </SectionCard>
      </div>
    </div>
  );
}
