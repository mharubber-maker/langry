type MetricCardProps = {
  eyebrow: string;
  value: string;
  title: string;
  description: string;
  accent?: "mint" | "coral" | "amber" | "blue";
};

export function MetricCard({
  eyebrow,
  value,
  title,
  description,
  accent = "mint",
}: MetricCardProps) {
  return (
    <article className={`metric-card metric-card--${accent}`}>
      <div className="metric-card__eyebrow">{eyebrow}</div>
      <div className="metric-card__value">{value}</div>
      <h3 className="metric-card__title">{title}</h3>
      <p className="metric-card__description">{description}</p>
    </article>
  );
}
