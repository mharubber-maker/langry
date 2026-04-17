import { getProcurementSnapshot } from "@/features/procurement/api/get-procurement-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function PurchaseOrdersPage() {
  const data = await getProcurementSnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="المشتريات" title="أوامر الشراء (PO)" description="إدارة الالتزامات التجارية مع الموردين ومتابعة توريد الخامات." badge="الالتزام التجاري" />
      <SectionCard title="قائمة أوامر الشراء" description="جميع أوامر الشراء المصدرة وحالتها من ناحية التوريد والفوترة." action={<Link href="/procurement/orders/new" className="primary-btn">إنشاء أمر شراء جديد</Link>}>
        <DataTable emptyMessage="لا يوجد أوامر شراء حالياً." rows={data.purchaseOrders} columns={[ { key: "order_no", label: "رقم الأمر", render: (row) => row.order_no }, { key: "supplier_id", label: "المورد", render: (row) => row.supplier_id }, { key: "items_count", label: "عدد الأصناف", render: (row) => row.items_count }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">عرض الأمر</button> } ]} />
      </SectionCard>
    </div>
  );
}
