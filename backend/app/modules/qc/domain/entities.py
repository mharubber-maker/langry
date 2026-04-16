from dataclasses import dataclass

from app.core.exceptions import DomainError


@dataclass(slots=True)
class QcInspection:
    production_order_id: str
    accepted_quantity: float = 0
    rejected_quantity: float = 0
    decision: str = "PENDING"

    def decide(self, accepted_quantity: float, rejected_quantity: float) -> None:
        if accepted_quantity < 0 or rejected_quantity < 0:
            raise DomainError("QC quantities cannot be negative.", code="invalid_qty")
        if accepted_quantity == 0 and rejected_quantity == 0:
            raise DomainError("QC decision requires accepted or rejected quantity.", code="empty_qc")
        self.accepted_quantity = accepted_quantity
        self.rejected_quantity = rejected_quantity
        self.decision = "PASS" if rejected_quantity == 0 else "PARTIAL" if accepted_quantity > 0 else "REJECT"
