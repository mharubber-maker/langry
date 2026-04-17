import { fetchApi } from "@/shared/lib/api";
import {
  MaterialIssueRow,
  ProductionOrderRow,
  ProductionReceiptRow,
} from "@/shared/types/api";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";

export default async function OperationsPage() {
  const [productionOrders, materialIssues, productionReceipts] = await Promise.all([
    fetchApi<ProductionOrderRow[]>("/production-orders/", []),
    fetchApi<MaterialIssueRow[]>("/material-issues/", []),
    fetchApi<ProductionReceiptRow[]>("/production-receipts/", []),
  ]);

  return (
    <div className="page-stack">
      <Hero
        eyebrow="Operations"
        title="Shop-floor visibility with fewer blind transfers."
        description="The layout emphasizes the relationship between released production, consumed material, and received finished goods so execution mismatches become obvious early."
        badge="Factory lane"
      />

      <section className="metrics-grid">
        <MetricCard
          eyebrow="Orders"
          value={String(productionOrders.length)}
          title="Production orders tracked"
          description="Released and in-progress work orders visible to operations."
          accent="blue"
        />
        <MetricCard
          eyebrow="Consumption"
          value={String(materialIssues.length)}
          title="Material issues recorded"
          description="Outbound raw material activity tied back to production orders."
          accent="amber"
        />
        <MetricCard
          eyebrow="Receipts"
          value={String(productionReceipts.length)}
          title="Finished receipts recorded"
          description="Output confirmations that push WIP towards completion."
          accent="mint"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="Execution Queue"
          title="Production orders"
          description="Released work with planned vs received quantities."
        >
          <DataTable
            emptyMessage="No production orders yet."
            rows={productionOrders}
            columns={[
              { key: "orderNo", label: "Order", render: (row) => row.order_no },
              { key: "product", label: "Product", render: (row) => row.product_id },
              {
                key: "qty",
                label: "Plan / Received",
                render: (row) => `${row.planned_quantity} / ${row.received_quantity}`,
              },
              { key: "status", label: "Status", render: (row) => <StatusPill value={row.status} /> },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="Execution Feedback"
          title="Material and receipt signals"
          description="The two documents that most quickly expose shop-floor imbalance."
        >
          <div className="dual-stack">
            <div>
              <h3 className="mini-title">Material Issues</h3>
              <DataTable
                emptyMessage="No material issues recorded."
                rows={materialIssues.slice(0, 5)}
                columns={[
                  { key: "issue", label: "Issue", render: (row) => row.issue_no },
                  { key: "order", label: "Order", render: (row) => row.production_order_id },
                  { key: "status", label: "Status", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
            <div>
              <h3 className="mini-title">Production Receipts</h3>
              <DataTable
                emptyMessage="No production receipts recorded."
                rows={productionReceipts.slice(0, 5)}
                columns={[
                  { key: "receipt", label: "Receipt", render: (row) => row.receipt_no },
                  { key: "order", label: "Order", render: (row) => row.production_order_id },
                  { key: "status", label: "Status", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
          </div>
        </SectionCard>
      </div>
    </div>
  );
}
