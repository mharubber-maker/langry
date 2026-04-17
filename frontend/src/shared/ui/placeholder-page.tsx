import { Hero } from "@/features/dashboard/components/hero";
import { SectionCard } from "@/shared/ui/section-card";
import Link from "next/link";

export function PlaceholderPage({ 
  title, 
  description, 
  backUrl, 
  backLabel 
}: { 
  title: string; 
  description: string; 
  backUrl: string; 
  backLabel: string;
}) {
  return (
    <div className="page-stack">
      <Hero
        eyebrow="قيد التطوير"
        title={title}
        description={description}
        badge="مرحلة البناء"
      />
      <SectionCard title="واجهة الإدخال" description="النموذج قيد التجهيز حالياً.">
        <div style={{ padding: "40px 20px", textAlign: "center", color: "var(--muted)" }}>
          <p style={{ marginBottom: "20px" }}>
            جاري العمل على تجهيز واجهة الإدخال وتوصيلها بخدمات الباك إند الخاصة بـ {title}.
          </p>
          <Link href={backUrl} className="ghost-btn">
            العودة إلى {backLabel}
          </Link>
        </div>
      </SectionCard>
    </div>
  );
}
