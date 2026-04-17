import { getProcurementSnapshot } from "@/features/procurement/api/get-procurement-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function RfqsPage() {
  const data = await getProcurementSnapshot();
  return (
    <div className="page-stack">
      <Hero eyebrow="المشتريات" title="طلبات عروض الأسعار (RFQ)" description="إدارة طلبات التسعير المرسلة للموردين للمقارنة واتخاذ أفضل قرار توريد." badge="عروض الموردين" />
      <SectionCard title="قائمة طلبات العروض" description="جميع طلبات التسعير الجارية والمنتهية." action={<Link href="/procurement" className="ghost-btn">العودة للوحة المشتريات</Link>}>
        <DataTable emptyMessage="لا يوجد طلبات عروض أسعار حالياً." rows={data.rfqs} columns={[ { key: "rfq_no", label: "رقم الطلب", render: (row) => row.rfq_no }, { key: "purchase_request_id", label: "طلب الشراء المرتبط", render: (row) => row.purchase_request_id }, { key: "items_count", label: "عدد الأصناف", render: (row) => row.items_count }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">مصفوفة المقارنة</button> } ]} />
      </SectionCard>
    </div>
  );
}
