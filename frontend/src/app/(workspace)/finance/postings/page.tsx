import { fetchApi } from "@/shared/lib/api";
import { PostingProfileRow } from "@/shared/types/api";
import { Hero } from "@/features/dashboard/components/hero";
import { DataTable } from "@/shared/ui/data-table";
import { SectionCard } from "@/shared/ui/section-card";
import { StatusPill } from "@/shared/ui/status-pill";
import Link from "next/link";

export default async function PostingsPage() {
  const postingProfiles = await fetchApi<PostingProfileRow[]>("/posting-profiles/", []);
  return (
    <div className="page-stack">
      <Hero eyebrow="المالية والتكاليف" title="ملفات وقواعد الترحيل" description="إدارة القواعد المحاسبية التي تحدد التوجيه الآلي للقيود من المستندات التشغيلية." badge="سياسات الترحيل" />
      <SectionCard title="قائمة سياسات الترحيل" description="السياسات الفعالة لربط التشغيل بالمالية." action={<Link href="/finance/postings/new" className="primary-btn">إنشاء سياسة جديدة</Link>}>
        <DataTable emptyMessage="لا توجد سياسات ترحيل حالياً." rows={postingProfiles} columns={[ { key: "document", label: "نوع المستند", render: (row) => row.document_type }, { key: "event", label: "الحدث التشغيلي", render: (row) => row.event_code }, { key: "key", label: "مفتاح الترحيل", render: (row) => row.posting_key }, { key: "status", label: "الحالة", render: (row) => <StatusPill value={row.is_active ? "نشط" : "موقوف"} /> }, { key: "actions", label: "إجراءات", render: () => <button className="ghost-btn">تعديل التوجيه</button> } ]} />
      </SectionCard>
    </div>
  );
}
