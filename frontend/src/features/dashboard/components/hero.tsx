type HeroProps = {
  title: string;
  description: string;
  eyebrow: string;
  badge?: string;
};

export function Hero({ title, description, eyebrow, badge }: HeroProps) {
  return (
    <section className="hero-panel">
      <div className="hero-panel__copy">
        <div className="hero-panel__eyebrow">{eyebrow}</div>
        <h1 className="hero-panel__title">{title}</h1>
        <p className="hero-panel__description">{description}</p>
      </div>
      {badge && <div className="hero-panel__badge">{badge}</div>}
    </section>
  );
}
