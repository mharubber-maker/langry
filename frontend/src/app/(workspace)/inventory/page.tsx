import { getInventorySnapshot } from "@/features/inventory/api/get-inventory-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function InventoryPage() {
  const data = await getInventorySnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="إدارة المخازن"
        title="حركة الصنف من الاستلام للصرف بدون فقد في التفاصيل."
        description="هنا بتدير كل الحركات المخزنية، استلام الخامات، صرفها للإنتاج، واستلام المنتج التام، لتأكيد صحة الأرصدة الفعلية."
        badge="استلام مشتريات ← صرف إنتاج ← استلام تام"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/inventory/receipts"
          eyebrow="الاستلامات"
          value={String(data.purchaseReceipts.length)}
          title="استلامات المشتريات"
          description="إيصالات استلام الخامات والمواد من الموردين."
          accent="blue"
        />
        <MetricCard
          href="/inventory/issues"
          eyebrow="الصرفيات"
          value={String(data.materialIssues.length)}
          title="أذون الصرف"
          description="أذون صرف الخامات لصالات الإنتاج والأوامر."
          accent="coral"
        />
        <MetricCard
          href="/inventory/production-receipts"
          eyebrow="الإنتاج"
          value={String(data.productionReceipts.length)}
          title="استلامات الإنتاج"
          description="أذون استلام المنتجات التامة من صالات الإنتاج."
          accent="mint"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="المشتريات"
          title="أذون استلام المشتريات"
          description="الخامات المستلمة واللي زودت الأرصدة المخزنية."
          action={<Link href="/inventory/receipts/new" className="ghost-btn">إذن استلام مشتريات</Link>}
        >
          <DataTable
            emptyMessage="لا توجد استلامات مشتريات."
            rows={data.purchaseReceipts}
            columns={[
              { key: "receipt_no", label: "رقم الإذن", render: (row) => row.receipt_no },
              { key: "supplier_id", label: "المورد", render: (row) => row.supplier_id },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.status} />,
              },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="العمليات"
          title="أذون صرف الخامات"
          description="أذون صرف مسحوبة من المخازن لتغذية الأوامر الإنتاجية."
          action={<Link href="/inventory/issues/new" className="ghost-btn">إذن صرف خامات</Link>}
        >
          <DataTable
            emptyMessage="لا توجد أذون صرف."
            rows={data.materialIssues}
            columns={[
              { key: "issue_no", label: "رقم الإذن", render: (row) => row.issue_no },
              { key: "production_order_id", label: "أمر الإنتاج", render: (row) => row.production_order_id },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.status} />,
              },
            ]}
          />
        </SectionCard>
      </div>

      <SectionCard
        kicker="الإنتاج التام"
        title="أذون استلام الإنتاج"
        description="المنتجات التامة والنص مصنعة المستلمة من أرضية الإنتاج للمخازن."
        action={<Link href="/inventory/production-receipts/new" className="ghost-btn">استلام منتج تام</Link>}
      >
        <DataTable
          emptyMessage="لا توجد استلامات إنتاج."
          rows={data.productionReceipts}
          columns={[
            { key: "receipt_no", label: "رقم الإذن", render: (row) => row.receipt_no },
            { key: "production_order_id", label: "أمر الإنتاج", render: (row) => row.production_order_id },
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
