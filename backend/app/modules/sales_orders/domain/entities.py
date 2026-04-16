from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class SalesOrderItem:
    product_id: str
    quantity: float
    unit_price: float

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("Sales order quantity must be positive.", code="invalid_qty")
        if self.unit_price < 0:
            raise DomainError("Sales order price cannot be negative.", code="invalid_price")


@dataclass(slots=True)
class SalesOrder:
    customer_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[SalesOrderItem] = field(default_factory=list)

    def add_item(self, item: SalesOrderItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Confirmed orders cannot be edited.", code="locked_order")
        self.items.append(item)

    def confirm(self) -> None:
        if not self.items:
            raise DomainError("Sales order cannot be confirmed without items.", code="empty_order")
        self.status = DocumentStatus.APPROVED

    def close(self) -> None:
        if self.status != DocumentStatus.POSTED:
            raise DomainError("Only posted orders can be closed.", code="invalid_close_state")
        self.status = DocumentStatus.CLOSED
