from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class PurchaseOrderItem:
    product_id: str
    quantity: float
    unit_cost: float

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("Purchase order quantity must be positive.", code="invalid_qty")
        if self.unit_cost < 0:
            raise DomainError("Purchase order cost cannot be negative.", code="invalid_cost")


@dataclass(slots=True)
class PurchaseOrder:
    supplier_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[PurchaseOrderItem] = field(default_factory=list)

    def add_item(self, item: PurchaseOrderItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft purchase orders can be edited.", code="locked_purchase_order")
        self.items.append(item)

    def approve(self) -> None:
        if not self.items:
            raise DomainError("Purchase order cannot be approved without items.", code="empty_purchase_order")
        self.status = DocumentStatus.APPROVED
