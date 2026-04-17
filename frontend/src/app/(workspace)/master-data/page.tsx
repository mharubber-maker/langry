import { getMasterDataSnapshot } from "@/features/master-data/api/get-master-data-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function MasterDataPage() {
  const data = await getMasterDataSnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="البيانات الأساسية"
        title="الأساس اللي بيبني عليه المصنع كل عملياته."
        description="إدارة مركزية لكل الكيانات الأساسية زي الأصناف، العملاء، الموردين، والمخازن. بدون بيانات صحيحة ومحدثة، مفيش عملية هتمشي صح."
        badge="أصناف ← عملاء وموردين ← مخازن"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/master-data/products"
          eyebrow="الأصناف"
          value={String(data.products.length)}
          title="الأصناف المعرفة"
          description="جميع المنتجات التامة والخامات المعرفة على النظام."
          accent="blue"
        />
        <MetricCard
          href="/master-data/customers"
          eyebrow="العملاء"
          value={String(data.customers.length)}
          title="قاعدة العملاء"
          description="عدد العملاء المسجلين والنشطين."
          accent="amber"
        />
        <MetricCard
          href="/master-data/suppliers"
          eyebrow="الموردين"
          value={String(data.suppliers.length)}
          title="قاعدة الموردين"
          description="شركاء التوريد المعتمدين لدى المصنع."
          accent="mint"
        />
        <MetricCard
          href="/master-data/warehouses"
          eyebrow="المخازن"
          value={String(data.warehouses.length)}
          title="مواقع التخزين"
          description="المخازن الرئيسية والفرعية وصالات الإنتاج."
          accent="coral"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="كتالوج المنتجات"
          title="الأصناف والخامات"
          description="قائمة ببعض الأصناف المسجلة وأنواعها المختلفة."
          action={<Link href="/master-data/products/new" className="ghost-btn">صنف جديد</Link>}
        >
          <DataTable
            emptyMessage="لا توجد أصناف مسجلة."
            rows={data.products.slice(0, 5)}
            columns={[
              { key: "sku", label: "الكود", render: (row) => row.sku },
              { key: "name", label: "الاسم", render: (row) => row.name },
              {
                key: "product_type",
                label: "النوع",
                render: (row) => row.product_type,
              },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="شبكة التوزيع"
          title="أهم العملاء"
          description="العملاء المعرفين لبناء أوامر البيع والفواتير."
          action={<Link href="/master-data/customers/new" className="ghost-btn">عميل جديد</Link>}
        >
          <DataTable
            emptyMessage="لا يوجد عملاء."
            rows={data.customers.slice(0, 5)}
            columns={[
              { key: "name", label: "الاسم", render: (row) => row.name },
              { key: "email", label: "البريد الإلكتروني", render: (row) => row.email || "—" },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} />,
              },
            ]}
          />
        </SectionCard>
      </div>

      <div className="content-grid">
        <SectionCard
          kicker="الموردين"
          title="شركاء التوريد"
          description="الموردين المعتمدين اللي بنستقبل منهم عروض أسعار."
          action={<Link href="/master-data/suppliers/new" className="ghost-btn">مورد جديد</Link>}
        >
          <DataTable
            emptyMessage="لا يوجد موردين."
            rows={data.suppliers.slice(0, 5)}
            columns={[
              { key: "name", label: "الاسم", render: (row) => row.name },
              { key: "email", label: "البريد الإلكتروني", render: (row) => row.email || "—" },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} />,
              },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="المواقع التخزينية"
          title="المخازن المتاحة"
          description="أماكن استلام وصرف الخامات والمنتجات التامة."
          action={<Link href="/master-data/warehouses/new" className="ghost-btn">مخزن جديد</Link>}
        >
          <DataTable
            emptyMessage="لا توجد مخازن."
            rows={data.warehouses.slice(0, 5)}
            columns={[
              { key: "name", label: "اسم المخزن", render: (row) => row.name },
              { key: "location", label: "الموقع", render: (row) => row.location || "—" },
              {
                key: "status",
                label: "الحالة",
                render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} />,
              },
            ]}
          />
        </SectionCard>
      </div>
    </div>
  );
}
