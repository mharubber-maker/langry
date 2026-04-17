export function formatNumber(value: number) {
  return new Intl.NumberFormat("ar-EG").format(value);
}

export function formatMoney(value: number, currency = "EGP") {
  return new Intl.NumberFormat("ar-EG", {
    style: "currency",
    currency,
    maximumFractionDigits: 0,
  }).format(value);
}

export function titleCase(value: string) {
  const statusMap: Record<string, string> = {
    draft: "مسودة",
    pending_approval: "بانتظار الاعتماد",
    approved: "معتمد",
    posted: "مُرحّل",
    closed: "مغلق",
    canceled: "ملغي",
    healthy: "سليم",
  };
  const normalized = value.toLowerCase();
  if (statusMap[normalized]) return statusMap[normalized];

  return value
    .toLowerCase()
    .split(/[_\s-]+/)
    .filter(Boolean)
    .map((chunk) => chunk[0].toUpperCase() + chunk.slice(1))
    .join(" ");
}
