from dataclasses import dataclass

from app.core.exceptions import DomainError
from app.shared.enums.production import ProductionOrderStatus


@dataclass(slots=True)
class ProductionOrder:
    product_id: str
    warehouse_id: str
    planned_quantity: float
    status: ProductionOrderStatus = ProductionOrderStatus.DRAFT
    received_quantity: float = 0

    def release(self) -> None:
        if self.planned_quantity <= 0:
            raise DomainError("Production order must have positive planned quantity.", code="invalid_qty")
        if self.status != ProductionOrderStatus.DRAFT:
            raise DomainError("Only draft production orders can be released.", code="invalid_state")
        self.status = ProductionOrderStatus.RELEASED

    def receive(self, quantity: float) -> None:
        if quantity <= 0:
            raise DomainError("Received quantity must be positive.", code="invalid_qty")
        if self.status not in {ProductionOrderStatus.RELEASED, ProductionOrderStatus.IN_PROGRESS}:
            raise DomainError("Production order is not ready for receipt.", code="invalid_state")
        self.received_quantity += quantity
        self.status = (
            ProductionOrderStatus.COMPLETED
            if self.received_quantity >= self.planned_quantity
            else ProductionOrderStatus.IN_PROGRESS
        )
