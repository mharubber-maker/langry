from dataclasses import dataclass, field

from app.core.exceptions import DomainError


@dataclass(frozen=True, slots=True)
class ProductionRoutingStep:
    sequence_no: int
    step_code: str
    step_name: str
    setup_minutes: float = 0
    run_minutes: float = 0

    def __post_init__(self) -> None:
        if self.sequence_no <= 0:
            raise DomainError("Routing sequence must start from 1.", code="invalid_sequence")
        if self.setup_minutes < 0 or self.run_minutes < 0:
            raise DomainError("Routing times cannot be negative.", code="invalid_minutes")


@dataclass(slots=True)
class ProductionRouting:
    product_id: str
    code: str
    steps: list[ProductionRoutingStep] = field(default_factory=list)

    def add_step(self, step: ProductionRoutingStep) -> None:
        self.steps.append(step)

    def validate(self) -> None:
        if not self.steps:
            raise DomainError("Routing must contain at least one step.", code="empty_routing")
        ordered = [step.sequence_no for step in self.steps]
        if ordered != sorted(ordered):
            raise DomainError("Routing steps must be ordered by sequence.", code="invalid_sequence")
