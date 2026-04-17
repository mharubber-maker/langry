import { getMasterDataSnapshot } from "@/features/master-data/api/get-master-data-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function WarehousesPage() {
  const data = await getMasterDataSnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إدارة المخازن" description="إدارة المواقع التخزينية وصالات الإنتاج المعتمدة كنقاط تخزين." badge="المواقع التخزينية" />
      <SectionCard title="قائمة المخازن" description="جميع المخازن المسجلة في النظام." action={<Link href="/master-data/warehouses/new" className="primary-btn">إضافة مخزن جديد</Link>}>
        <DataTable emptyMessage="لا توجد مخازن حالياً." rows={data.warehouses} columns={[ { key: "name", label: "اسم المخزن", render: (row) => row.name }, { key: "location", label: "الموقع", render: (row) => row.location || "—" }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">تعديل</button> } ]} />
      </SectionCard>
    </div>
  );
}
