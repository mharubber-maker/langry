import { getInventorySnapshot } from "@/features/inventory/api/get-inventory-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function PurchaseReceiptsPage() {
  const data = await getInventorySnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="المخازن" title="استلامات المشتريات" description="إدارة أذون الإضافة للمخازن الناتجة عن توريدات الموردين." badge="أذون إضافة" />
      <SectionCard title="قائمة استلامات المشتريات" description="جميع الإيصالات المسجلة في النظام مع تفاصيل المورد وحالة الاستلام." action={<Link href="/inventory/receipts/new" className="primary-btn">إنشاء إذن استلام جديد</Link>}>
        <DataTable emptyMessage="لا يوجد استلامات مشتريات حالياً." rows={data.purchaseReceipts} columns={[ { key: "receipt_no", label: "رقم الإذن", render: (row) => row.receipt_no }, { key: "supplier_id", label: "المورد", render: (row) => row.supplier_id }, { key: "items_count", label: "عدد الأصناف", render: (row) => row.items_count }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">عرض التفاصيل</button> } ]} />
      </SectionCard>
    </div>
  );
}
