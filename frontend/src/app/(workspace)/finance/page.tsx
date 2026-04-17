import { fetchApi } from "@/shared/lib/api";
import {
  PostingProfileRow,
  PurchaseReceiptRow,
  SalesInvoiceRow,
} from "@/shared/types/api";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { MetricCard } from "@/shared/ui/metric-card";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";

export default async function FinancePage() {
  const [postingProfiles, purchaseReceipts, salesInvoices] = await Promise.all([
    fetchApi<PostingProfileRow[]>("/posting-profiles/", []),
    fetchApi<PurchaseReceiptRow[]>("/purchase-receipts/", []),
    fetchApi<SalesInvoiceRow[]>("/sales-invoices/", []),
  ]);

  return (
    <div className="page-stack">
      <Hero
        eyebrow="Finance Boundaries"
        title="Operational documents with posting visibility, not accounting guesswork."
        description="This screen stays focused on the bridge between operations and finance: active posting rules, posted receipts, and sales invoice readiness."
        badge="Policy-linked"
      />

      <section className="metrics-grid">
        <MetricCard
          eyebrow="Policy"
          value={String(postingProfiles.length)}
          title="Posting profiles available"
          description="Active accounting mappings that protect document posting from drift."
          accent="coral"
        />
        <MetricCard
          eyebrow="Inbound"
          value={String(purchaseReceipts.length)}
          title="Purchase receipts tracked"
          description="Receipts can flow into inventory and accounting through configured profiles."
          accent="mint"
        />
        <MetricCard
          eyebrow="Outbound"
          value={String(salesInvoices.length)}
          title="Sales invoices tracked"
          description="Revenue-side documents ready for controlled posting."
          accent="blue"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="Accounting Guardrails"
          title="Active posting profiles"
          description="The UI keeps finance anchored in document rules instead of hidden automation."
        >
          <DataTable
            emptyMessage="No posting profiles configured."
            rows={postingProfiles}
            columns={[
              { key: "document", label: "Document", render: (row) => row.document_type },
              { key: "event", label: "Event", render: (row) => row.event_code },
              { key: "key", label: "Posting Key", render: (row) => row.posting_key },
              { key: "status", label: "State", render: () => <StatusPill value="HEALTHY" /> },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="Commercial Posting Readiness"
          title="Receipt and invoice pipeline"
          description="The two live lanes currently wired into the posting engine."
        >
          <div className="dual-stack">
            <div>
              <h3 className="mini-title">Purchase Receipts</h3>
              <DataTable
                emptyMessage="No purchase receipts yet."
                rows={purchaseReceipts.slice(0, 5)}
                columns={[
                  { key: "receipt", label: "Receipt", render: (row) => row.receipt_no },
                  { key: "supplier", label: "Supplier", render: (row) => row.supplier_id },
                  { key: "status", label: "Status", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
            <div>
              <h3 className="mini-title">Sales Invoices</h3>
              <DataTable
                emptyMessage="No sales invoices yet."
                rows={salesInvoices.slice(0, 5)}
                columns={[
                  { key: "invoice", label: "Invoice", render: (row) => row.invoice_no },
                  { key: "customer", label: "Customer", render: (row) => row.customer_id },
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
