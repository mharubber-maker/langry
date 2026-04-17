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
        eyebrow="Operational Surface"
        title="Factory command workspace with procurement discipline."
        description="This frontend mirrors the backend architecture: modular, traceable, and production-minded. Procurement, operations, and finance are surfaced as connected execution lanes rather than isolated screens."
        badge="Live API-linked"
      />

      <section className="metrics-grid">
        <MetricCard
          eyebrow="Demand"
          value={String(data.purchaseRequests.length)}
          title="Purchase requests in motion"
          description="Current inbound demand signals from the plant and procurement teams."
          accent="mint"
        />
        <MetricCard
          eyebrow="Sourcing"
          value={String(data.rfqs.length + data.quotations.length)}
          title="Competitive procurement workload"
          description="RFQs and supplier quotations tracked together as one sourcing lane."
          accent="amber"
        />
        <MetricCard
          eyebrow="Execution"
          value={String(data.productionOrders.length)}
          title="Production orders visible"
          description="Open manufacturing work with issue and receipt activity surfaced nearby."
          accent="blue"
        />
        <MetricCard
          eyebrow="Controls"
          value={String(data.postingProfiles.length)}
          title="Posting rules active"
          description="Operational documents remain tied to accounting policy, not ad-hoc posting."
          accent="coral"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="Procurement Snapshot"
          title="Document lane health"
          description="A quick read across the commercial chain."
        >
          <div className="status-list">
            <div className="status-list__row">
              <span>Purchase Requests</span>
              <strong>{data.purchaseRequests.length}</strong>
            </div>
            <div className="status-list__row">
              <span>RFQs</span>
              <strong>{data.rfqs.length}</strong>
            </div>
            <div className="status-list__row">
              <span>Supplier Quotations</span>
              <strong>{data.quotations.length}</strong>
            </div>
            <div className="status-list__row">
              <span>Purchase Orders</span>
              <strong>{data.purchaseOrders.length}</strong>
            </div>
          </div>
        </SectionCard>

        <SectionCard
          kicker="Manufacturing Pulse"
          title="Production execution"
          description="Orders, issues, and receipts are shown side by side to expose imbalance quickly."
        >
          <div className="status-list">
            <div className="status-list__row">
              <span>Production Orders</span>
              <strong>{data.productionOrders.length}</strong>
            </div>
            <div className="status-list__row">
              <span>Material Issues</span>
              <strong>{data.materialIssues.length}</strong>
            </div>
            <div className="status-list__row">
              <span>Production Receipts</span>
              <strong>{data.productionReceipts.length}</strong>
            </div>
          </div>
        </SectionCard>
      </div>

      <SectionCard
        kicker="Recent Procurement Requests"
        title="Demand queue"
        description="The frontend starts by showing the demand signal before the downstream sourcing documents."
      >
        <DataTable
          emptyMessage="No purchase requests yet."
          rows={data.purchaseRequests.slice(0, 6)}
          columns={[
            {
              key: "requestNo",
              label: "Request",
              render: (row) => row.request_no,
            },
            {
              key: "requester",
              label: "Requester",
              render: (row) => row.requester_id,
            },
            {
              key: "items",
              label: "Items",
              render: (row) => row.items_count,
            },
            {
              key: "status",
              label: "Status",
              render: (row) => <StatusPill value={row.status} />,
            },
          ]}
        />
      </SectionCard>
    </div>
  );
}
