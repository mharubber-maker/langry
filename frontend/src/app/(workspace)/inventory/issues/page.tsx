import { getInventorySnapshot } from "@/features/inventory/api/get-inventory-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function MaterialIssuesPage() {
  const data = await getInventorySnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="المخازن" title="أذون صرف الخامات" description="إدارة أذون الصرف لصالات الإنتاج والأوامر الجارية." badge="أذون صرف" />
      <SectionCard title="قائمة أذون الصرف" description="جميع الأذون المسجلة مع تفاصيل الأمر المرتبط بها." action={<Link href="/inventory/issues/new" className="primary-btn">إنشاء إذن صرف جديد</Link>}>
        <DataTable emptyMessage="لا يوجد أذون صرف حالياً." rows={data.materialIssues} columns={[ { key: "issue_no", label: "رقم الإذن", render: (row) => row.issue_no }, { key: "production_order_id", label: "أمر الإنتاج", render: (row) => row.production_order_id }, { key: "items_count", label: "عدد الأصناف", render: (row) => row.items_count }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">عرض التفاصيل</button> } ]} />
      </SectionCard>
    </div>
  );
}
