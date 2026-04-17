import { Hero } from "@/features/dashboard/components/hero";
import { getWorkspaceOverview } from "@/features/dashboard/api/get-workspace-overview";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import { DataTable } from "@/shared/ui/data-table";

export default async function OverviewPage() {
  const data = await getWorkspaceOverview();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="الواجهة التشغيلية"
        title="مساحة عمل المصنع بإدارة مشتريات منضبطة."
        description="الواجهة دي بتعكس معمارية الباك اند: مقسمة لموديولات، قابلة للتتبع، ومناسبة للإنتاج. المشتريات، العمليات، والمالية معروضة كمسارات تنفيذ متصلة بدل شاشات معزولة."
        badge="متصل بالواجهة البرمجية"
      />

      <section className="metrics-grid">
        <MetricCard
          eyebrow="الطلب"
          value={String(data.purchaseRequests.length)}
          title="طلبات الشراء الحالية"
          description="إشارات الطلب الحالية من المصنع وفرق المشتريات."
          accent="mint"
          href="/procurement"
        />
        <MetricCard
          eyebrow="التوريد"
          value={String(data.rfqs.length + data.quotations.length)}
          title="حجم عمل المشتريات التنافسي"
          description="متابعة طلبات عروض الأسعار وعروض الموردين مع بعض كمسار توريد واحد."
          accent="amber"
          href="/procurement"
        />
        <MetricCard
          eyebrow="التنفيذ"
          value={String(data.productionOrders.length)}
          title="أوامر الإنتاج المرئية"
          description="شغل التصنيع المفتوح مع عرض حركة الصرف والاستلام جنبه."
          accent="blue"
          href="/operations"
        />
        <MetricCard
          eyebrow="الرقابة"
          value={String(data.postingProfiles.length)}
          title="قواعد الترحيل الفعالة"
          description="المستندات التشغيلية بتفضل مربوطة بسياسة الحسابات، مش بترحيل عشوائي."
          accent="coral"
          href="/finance"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="لقطة للمشتريات"
          title="حالة مسار المستندات"
          description="قراءة سريعة على طول السلسلة التجارية."
        >
          <div className="status-list">
            <div className="status-list__row">
              <span>طلبات الشراء</span>
              <strong>{data.purchaseRequests.length}</strong>
            </div>
            <div className="status-list__row">
              <span>طلبات عروض الأسعار</span>
              <strong>{data.rfqs.length}</strong>
            </div>
            <div className="status-list__row">
              <span>عروض أسعار الموردين</span>
              <strong>{data.quotations.length}</strong>
            </div>
            <div className="status-list__row">
              <span>أوامر الشراء</span>
              <strong>{data.purchaseOrders.length}</strong>
            </div>
          </div>
        </SectionCard>

        <SectionCard
          kicker="نبض التصنيع"
          title="تنفيذ الإنتاج"
          description="الأوامر، الصرف، والاستلامات معروضة جنب بعض عشان توضح أي خلل بسرعة."
        >
          <div className="status-list">
            <div className="status-list__row">
              <span>أوامر الإنتاج</span>
              <strong>{data.productionOrders.length}</strong>
            </div>
            <div className="status-list__row">
              <span>صرف الخامات</span>
              <strong>{data.materialIssues.length}</strong>
            </div>
            <div className="status-list__row">
              <span>استلامات الإنتاج</span>
              <strong>{data.productionReceipts.length}</strong>
            </div>
          </div>
        </SectionCard>
      </div>

      <SectionCard
        kicker="طلبات المشتريات الأخيرة"
        title="طابور الطلبات"
        description="الواجهة بتبدأ بعرض إشارة الطلب قبل مستندات التوريد اللي بتيجي بعدها."
      >
        <DataTable
          emptyMessage="مفيش طلبات شراء لسه."
          rows={data.purchaseRequests.slice(0, 6)}
          columns={[
            {
              key: "requestNo",
              label: "رقم الطلب",
              render: (row) => row.request_no,
            },
            {
              key: "requester",
              label: "الطالب",
              render: (row) => row.requester_id,
            },
            {
              key: "items",
              label: "الأصناف",
              render: (row) => row.items_count,
            },
            {
              key: "status",
              label: "الحالة",
              render: (row) => <StatusPill value={row.status} />,
            },
          ]}
        />
      </SectionCard>
    </div>
  );
}
