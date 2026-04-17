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
import Link from "next/link";

export default async function FinancePage() {
  const [postingProfiles, purchaseReceipts, salesInvoices] = await Promise.all([
    fetchApi<PostingProfileRow[]>("/posting-profiles/", []),
    fetchApi<PurchaseReceiptRow[]>("/purchase-receipts/", []),
    fetchApi<SalesInvoiceRow[]>("/sales-invoices/", []),
  ]);

  return (
    <div className="page-stack">
      <Hero
        eyebrow="حدود المالية"
        title="مستندات تشغيلية برؤية ترحيل واضحة، مش تخمين محاسبي."
        description="الشاشة مركزة على الجسر بين التشغيل والمالية: قواعد ترحيل فعالة، استلامات مُرحلة، وجاهزية فواتير المبيعات."
        badge="مرتبط بالسياسات"
      />

      <section className="metrics-grid">
        <MetricCard
          href="/finance/postings"
          eyebrow="السياسات"
          value={String(postingProfiles.length)}
          title="ملفات ترحيل متاحة"
          description="ربط محاسبي فعّال بيحمي ترحيل المستندات من أي انحراف."
          accent="coral"
        />
        <MetricCard
          href="/inventory/receipts"
          eyebrow="الوارد"
          value={String(purchaseReceipts.length)}
          title="استلامات شراء تحت المتابعة"
          description="الاستلامات بتتنقل للمخزون والقيود من خلال ملفات الترحيل المعرّفة."
          accent="mint"
        />
        <MetricCard
          href="/sales/invoices"
          eyebrow="الصادر"
          value={String(salesInvoices.length)}
          title="فواتير مبيعات تحت المتابعة"
          description="مستندات الإيراد جاهزة للترحيل بشكل منضبط."
          accent="blue"
        />
      </section>

      <div className="content-grid">
        <SectionCard
          kicker="ضوابط محاسبية"
          title="ملفات الترحيل الفعّالة"
          description="الواجهة بتثبت المالية على قواعد مستندية واضحة بدل الأتمتة الخفية."
          action={<Link href="/finance/postings/new" className="ghost-btn">ملف ترحيل جديد</Link>}
        >
          <DataTable
            emptyMessage="لسه مفيش ملفات ترحيل مُعدّة."
            rows={postingProfiles}
            columns={[
              { key: "document", label: "نوع المستند", render: (row) => row.document_type },
              { key: "event", label: "الحدث", render: (row) => row.event_code },
              { key: "key", label: "مفتاح الترحيل", render: (row) => row.posting_key },
              { key: "status", label: "الحالة", render: () => <StatusPill value="HEALTHY" /> },
            ]}
          />
        </SectionCard>

        <SectionCard
          kicker="جاهزية الترحيل التجاري"
          title="مسار الاستلامات والفواتير"
          description="المسارين الحيين المتصلين حاليًا بمحرك الترحيل."
        >
          <div className="dual-stack">
            <div>
              <h3 className="mini-title">استلامات الشراء</h3>
              <DataTable
                emptyMessage="لسه مفيش استلامات شراء."
                rows={purchaseReceipts.slice(0, 5)}
                columns={[
                  { key: "receipt", label: "رقم الاستلام", render: (row) => row.receipt_no },
                  { key: "supplier", label: "المورد", render: (row) => row.supplier_id },
                  { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
            <div>
              <h3 className="mini-title">فواتير المبيعات</h3>
              <DataTable
                emptyMessage="لسه مفيش فواتير مبيعات."
                rows={salesInvoices.slice(0, 5)}
                columns={[
                  { key: "invoice", label: "رقم الفاتورة", render: (row) => row.invoice_no },
                  { key: "customer", label: "العميل", render: (row) => row.customer_id },
                  { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.status} /> },
                ]}
              />
            </div>
          </div>
        </SectionCard>
      </div>
    </div>
  );
}
