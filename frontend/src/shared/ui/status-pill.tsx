import { titleCase } from "@/shared/lib/format";

const toneByStatus: Record<string, string> = {
  draft: "status-pill status-pill--slate",
  pending_approval: "status-pill status-pill--amber",
  approved: "status-pill status-pill--emerald",
  posted: "status-pill status-pill--blue",
  closed: "status-pill status-pill--violet",
  canceled: "status-pill status-pill--rose",
  healthy: "status-pill status-pill--emerald",
};

export function StatusPill({ value }: { value: string }) {
  const normalized = value.toLowerCase();
  const className = toneByStatus[normalized] || "status-pill status-pill--slate";
  return <span className={className}>{titleCase(value)}</span>;
}
