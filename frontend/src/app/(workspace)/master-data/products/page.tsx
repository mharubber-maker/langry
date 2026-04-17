import { getMasterDataSnapshot } from "@/features/master-data/api/get-master-data-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function ProductsPage() {
  const data = await getMasterDataSnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="البيانات الأساسية" title="إدارة الأصناف (الكتالوج)" description="تكويد وتعريف المنتجات التامة والخامات ومواد التعبئة." badge="دليل الأصناف" />
      <SectionCard title="قائمة الأصناف" description="جميع الأصناف المسجلة في قاعدة البيانات." action={<Link href="/master-data/products/new" className="primary-btn">إضافة صنف جديد</Link>}>
        <DataTable emptyMessage="لا يوجد أصناف حالياً." rows={data.products} columns={[ { key: "sku", label: "كود الصنف", render: (row) => row.sku }, { key: "name", label: "اسم الصنف", render: (row) => row.name }, { key: "product_type", label: "النوع", render: (row) => row.product_type }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">تعديل</button> } ]} />
      </SectionCard>
    </div>
  );
}
