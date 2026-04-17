import { getInventorySnapshot } from "@/features/inventory/api/get-inventory-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function ProductionReceiptsPage() {
  const data = await getInventorySnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="المخازن" title="استلامات الإنتاج التام" description="إدارة أذون الإضافة للمنتجات التامة الواردة من صالات الإنتاج." badge="منتج تام" />
      <SectionCard title="قائمة استلامات الإنتاج" description="جميع إيصالات الإنتاج التام المسجلة." action={<Link href="/inventory/production-receipts/new" className="primary-btn">تسجيل استلام إنتاج جديد</Link>}>
        <DataTable emptyMessage="لا يوجد استلامات إنتاج حالياً." rows={data.productionReceipts} columns={[ { key: "receipt_no", label: "رقم الإذن", render: (row) => row.receipt_no }, { key: "production_order_id", label: "أمر الإنتاج", render: (row) => row.production_order_id }, { key: "items_count", label: "عدد الأصناف", render: (row) => row.items_count }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">عرض التفاصيل</button> } ]} />
      </SectionCard>
    </div>
  );
}
