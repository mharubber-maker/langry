import { getMasterDataSnapshot } from "@/features/master-data/api/get-master-data-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function CustomersPage() {
  const data = await getMasterDataSnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إدارة العملاء" description="قاعدة بيانات العملاء والتجار المرتبطين بعمليات المبيعات." badge="دليل العملاء" />
      <SectionCard title="قائمة العملاء" description="جميع العملاء المسجلين في قاعدة البيانات." action={<Link href="/master-data/customers/new" className="primary-btn">إضافة عميل جديد</Link>}>
        <DataTable emptyMessage="لا يوجد عملاء حالياً." rows={data.customers} columns={[ { key: "name", label: "اسم العميل", render: (row) => row.name }, { key: "email", label: "البريد الإلكتروني", render: (row) => row.email || "—" }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">تعديل</button> } ]} />
      </SectionCard>
    </div>
  );
}
