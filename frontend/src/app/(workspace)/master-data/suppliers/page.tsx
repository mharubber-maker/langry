import { getMasterDataSnapshot } from "@/features/master-data/api/get-master-data-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function SuppliersPage() {
  const data = await getMasterDataSnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إدارة الموردين" description="قاعدة بيانات الموردين وشركاء توريد الخامات والمواد." badge="دليل الموردين" />
      <SectionCard title="قائمة الموردين" description="جميع الموردين المسجلين في النظام." action={<Link href="/master-data/suppliers/new" className="primary-btn">إضافة مورد جديد</Link>}>
        <DataTable emptyMessage="لا يوجد موردين حالياً." rows={data.suppliers} columns={[ { key: "name", label: "اسم المورد", render: (row) => row.name }, { key: "email", label: "البريد الإلكتروني", render: (row) => row.email || "—" }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">تعديل</button> } ]} />
      </SectionCard>
    </div>
  );
}
