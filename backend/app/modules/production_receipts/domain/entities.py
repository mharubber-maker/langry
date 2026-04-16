from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class ProductionReceiptItem:
    product_id: str
    quantity_received: float

    def __post_init__(self) -> None:
        if self.quantity_received <= 0:
            raise DomainError("Production receipt quantity must be positive.", code="invalid_qty")


@dataclass(slots=True)
class ProductionReceipt:
    production_order_id: str
    warehouse_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[ProductionReceiptItem] = field(default_factory=list)

    def add_item(self, item: ProductionReceiptItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft production receipts can be edited.", code="invalid_state")
        self.items.append(item)

    def post(self) -> None:
        if not self.items:
            raise DomainError("Production receipt cannot be posted without items.", code="empty_production_receipt")
        self.status = DocumentStatus.POSTED
