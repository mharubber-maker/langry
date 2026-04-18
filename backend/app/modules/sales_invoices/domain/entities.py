from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class SalesInvoiceItem:
    product_id: str
    quantity: float
    unit_price: float
    design_image_url: str | None = None

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("Invoice quantity must be positive.", code="invalid_qty")
        if self.unit_price < 0:
            raise DomainError("Invoice unit price cannot be negative.", code="invalid_price")


@dataclass(slots=True)
class SalesInvoice:
    customer_id: str
    sales_order_id: str | None = None
    status: DocumentStatus = DocumentStatus.DRAFT
    payment_method: str | None = None
    transfer_image_url: str | None = None
    items: list[SalesInvoiceItem] = field(default_factory=list)

    def add_item(self, item: SalesInvoiceItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft invoices can be edited.", code="locked_sales_invoice")
        self.items.append(item)

    def post(self) -> None:
        if not self.items:
            raise DomainError("Sales invoice cannot be posted without items.", code="empty_sales_invoice")
        self.status = DocumentStatus.POSTED
