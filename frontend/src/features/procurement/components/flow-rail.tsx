type FlowRailProps = {
  counts: {
    requests: number;
    rfqs: number;
    quotations: number;
    orders: number;
  };
};

export function FlowRail({ counts }: FlowRailProps) {
  const steps = [
    { label: "طلبات الشراء", value: counts.requests },
    { label: "طلبات عروض الأسعار", value: counts.rfqs },
    { label: "عروض الموردين", value: counts.quotations },
    { label: "أوامر الشراء", value: counts.orders },
  ];

  return (
    <div className="flow-rail">
      {steps.map((step, index) => (
        <div className="flow-rail__step" key={step.label}>
          <div className="flow-rail__node">
            <span>{index + 1}</span>
          </div>
          <div className="flow-rail__content">
            <div className="flow-rail__label">{step.label}</div>
            <div className="flow-rail__value">{step.value}</div>
          </div>
        </div>
      ))}
    </div>
  );
}
