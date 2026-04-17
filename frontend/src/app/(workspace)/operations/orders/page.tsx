import { fetchApi } from "@/shared/lib/api";
import { ProductionOrderRow } from "@/shared/types/api";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function ProductionOrdersPage() {
  const productionOrders = await fetchApi<ProductionOrderRow[]>("/production-orders/", []);
  return (
    <div className="page-stack">
      <Hero eyebrow="العمليات والتصنيع" title="أوامر الإنتاج" description="إدارة أوامر الشغل على أرض المصنع ومتابعة نسب الإنجاز." badge="أوامر شغل" />
      <SectionCard title="قائمة أوامر الإنتاج" description="جميع الأوامر المفتوحة والمنتهية." action={<Link href="/operations/orders/new" className="primary-btn">إنشاء أمر إنتاج جديد</Link>}>
        <DataTable emptyMessage="لا توجد أوامر إنتاج حالياً." rows={productionOrders} columns={[ { key: "orderNo", label: "الأمر", render: (row) => row.order_no }, { key: "product", label: "الصنف", render: (row) => row.product_id }, { key: "qty", label: "مخطط / مستلم", render: (row) => row.planned_quantity + ' / ' + row.received_quantity }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">صرف خامات للأمر</button> } ]} />
      </SectionCard>
    </div>
  );
}
