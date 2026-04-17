import { getProcurementSnapshot } from "@/features/procurement/api/get-procurement-snapshot";
import { Hero } from "@/features/dashboard/components/hero";
import { FlowRail } from "@/features/procurement/components/flow-rail";
import { formatMoney } from "@/shared/lib/format";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";

export default async function ProcurementPage() {
  const data = await getProcurementSnapshot();

  return (
    <div className="page-stack">
      <Hero
        eyebrow="Procurement Control"
        title="From internal demand to awarded sourcing with zero blind spots."
        description="The page follows the real backend workflow: purchase requests, RFQs, quotations, awards, then purchase orders. Pricing and comparison are treated as first-class data, not side notes."
        badge="PR → RFQ → SQ → Award → PO"
      />

      <section className="metrics-grid">
        <MetricCard
          eyebrow="Catalog"
          value={String(data.supplierPrices.length)}
          title="Supplier prices indexed"
          description="Reusable supplier catalog lines that speed quotation generation."
          accent="blue"
        />
        <MetricCard
          eyebrow="Flow"
          value={String(data.quotations.length)}
          title="Live supplier quotations"
          description="Negotiable commercial offers tied back to RFQs and requests."
          accent="amber"
        />
        <MetricCard
          eyebrow="Decision"
          value={data.comparison[0] ? formatMoney(data.comparison[0].total_amount) : "No award lane"}
          title="Current top-ranked offer"
          description="Best weighted commercial outcome from the latest comparison matrix."
          accent="mint"
        />
        <MetricCard
          eyebrow="Commitment"
          value={String(data.purchaseOrders.length)}
          title="Purchase orders released"
          description="Commercial commitments created after sourcing discipline, not before."
          accent="coral"
        />
      </section>

      <SectionCard
        kicker="Document Flow"
        title="Procurement rail"
        description="A single visual lane showing how current volume moves through sourcing."
      >
        <FlowRail
          counts={{
            requests: data.purchaseRequests.length,
            rfqs: data.rfqs.length,
            quotations: data.quotations.length,
            orders: data.purchaseOrders.length,
          }}
        />
      </SectionCard>

      <div className="content-grid">
        <SectionCard
          kicker="Comparison Matrix"
          title="Latest RFQ ranking"
          description="Weighted by commercial amount and lead time using the backend evaluation policy."
        >
          <DataTable
            emptyMessage="No comparable quotations yet."
            rows={data.comparison}
            columns={[
              { key: "rank", label: "Rank", render: (row) => `#${row.rank}` },
              { key: "supplier", label: "Supplier", render: (row) => row.supplier_id },
              {
                key: "amount",
                label: "Total Amount",
                render: (row) => formatMoney(row.total_amount),
              },
              {
                key: "lead",
                label: "Lead Time",
                render: (row) => `${row.max_lead_time_days} d`,
              },
              {
                key: "score",
                label: "Total Score",
                render: (row) => row.total_score,
              },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="Supplier Catalog"
          title="Price readiness"
          description="The sourcing engine can pull directly from this catalog for initial quotation drafting."
        >
          <DataTable
            emptyMessage="No supplier prices configured."
            rows={data.supplierPrices.slice(0, 6)}
            columns={[
              { key: "supplier", label: "Supplier", render: (row) => row.supplier_id },
              { key: "product", label: "Product", render: (row) => row.product_id },
              {
                key: "price",
                label: "Unit Price",
                render: (row) => formatMoney(row.unit_price, row.currency_code),
              },
              {
                key: "lead",
                label: "Lead Time",
                render: (row) => `${row.lead_time_days} d`,
              },
            ]}
          />
        </SectionCard>
      </div>

      <SectionCard
        kicker="Commercial Commitments"
        title="Released purchase orders"
        description="Orders now retain their quotation lineage so auditability survives after sourcing ends."
      >
        <DataTable
          emptyMessage="No purchase orders yet."
          rows={data.purchaseOrders}
          columns={[
            { key: "po", label: "PO", render: (row) => row.order_no },
            { key: "supplier", label: "Supplier", render: (row) => row.supplier_id },
            {
              key: "quotation",
              label: "Quotation Link",
              render: (row) => row.supplier_quotation_id || "Direct order",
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
