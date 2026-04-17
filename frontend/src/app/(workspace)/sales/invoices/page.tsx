import { getSalesSnapshot } from "@/features/sales/api/get-sales-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function SalesInvoicesPage() {
  const data = await getSalesSnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المبيعات"
        title="فواتير المبيعات"
        description="إدارة المطالبات المالية والمستحقات الخاصة بالعملاء ومتابعة التحصيل."
        badge="فواتير العملاء"
      />

      <SectionCard
        title="قائمة فواتير المبيعات"
        description="الفواتير المصدرة من النظام سواء كانت ناتجة عن أوامر بيع أو فواتير مباشرة."
        action={<Link href="/sales/invoices/new" className="primary-btn">إصدار فاتورة جديدة</Link>}
      >
        <DataTable
          emptyMessage="لا يوجد فواتير مبيعات حالياً."
          rows={data.salesInvoices}
          columns={[
            { key: "invoice_no", label: "رقم الفاتورة", render: (row) => row.invoice_no },
            { key: "customer_id", label: "العميل", render: (row) => row.customer_id },
            { key: "items_count", label: "عدد الأصناف", render: (row) => row.items_count },
            {
              key: "status",
              label: "الحالة",
              render: (row) => <StatusPill value={row.status} />,
            },
            {
              key: "actions",
              label: "إجراءات",
              render: () => <button className="ghost-btn">عرض التفاصيل</button>
            }
          ]}
        />
      </SectionCard>
    </div>
  );
}
