import { getSalesSnapshot } from "@/features/sales/api/get-sales-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function SalesOrdersPage() {
  const data = await getSalesSnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="المبيعات"
        title="أوامر البيع"
        description="إدارة كافة طلبات العملاء ومتابعة حالة تنفيذها خطوة بخطوة."
        badge="طلبات العملاء"
      />

      <SectionCard
        title="قائمة أوامر البيع"
        description="كل الأوامر المسجلة في النظام مع تفاصيل العميل وحالة الأمر."
        action={<Link href="/sales/orders/new" className="primary-btn">إنشاء أمر بيع جديد</Link>}
      >
        <DataTable
          emptyMessage="لا يوجد أوامر بيع حالياً."
          rows={data.salesOrders}
          columns={[
            { key: "order_no", label: "رقم الأمر", render: (row) => row.order_no },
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
