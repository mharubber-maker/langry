from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class PurchaseReceiptItem:
    product_id: str
    quantity_received: float
    unit_cost: float

    def __post_init__(self) -> None:
        if self.quantity_received <= 0:
            raise DomainError("Received quantity must be positive.", code="invalid_qty")
        if self.unit_cost < 0:
            raise DomainError("Receipt unit cost cannot be negative.", code="invalid_cost")


@dataclass(slots=True)
class PurchaseReceipt:
    purchase_order_id: str
    warehouse_id: str
    supplier_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[PurchaseReceiptItem] = field(default_factory=list)

    def add_item(self, item: PurchaseReceiptItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft receipts can be edited.", code="locked_purchase_receipt")
        self.items.append(item)

    def post(self) -> None:
        if not self.items:
            raise DomainError("Purchase receipt cannot be posted without items.", code="empty_purchase_receipt")
        self.status = DocumentStatus.POSTED
