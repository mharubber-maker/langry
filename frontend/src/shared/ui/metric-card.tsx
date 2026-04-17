import Link from "next/link";

type MetricCardProps = {
  eyebrow: string;
  value: string;
  title: string;
  description: string;
  accent?: "mint" | "coral" | "amber" | "blue";
  href?: string;
};

export function MetricCard({
  eyebrow,
  value,
  title,
  description,
  accent = "mint",
  href,
}: MetricCardProps) {
  const content = (
    <>
      <div className="metric-card__eyebrow">{eyebrow}</div>
      <div className="metric-card__value">{value}</div>
      <h3 className="metric-card__title">{title}</h3>
      <p className="metric-card__description">{description}</p>
    </>
  );

  if (href) {
    return (
      <Link href={href} className={`metric-card metric-card--${accent} is-interactive`}>
        {content}
      </Link>
    );
  }

  return <article className={`metric-card metric-card--${accent}`}>{content}</article>;
}
