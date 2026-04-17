from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class RequestForQuotationItem:
    product_id: str
    quantity: float

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("RFQ quantity must be positive.", code="invalid_rfq_qty")


@dataclass(slots=True)
class RequestForQuotation:
    purchase_request_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[RequestForQuotationItem] = field(default_factory=list)

    def add_item(self, item: RequestForQuotationItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft RFQs can be edited.", code="locked_rfq")
        self.items.append(item)

    def issue(self) -> None:
        if not self.items:
            raise DomainError("RFQ cannot be issued without items.", code="empty_rfq")
        self.status = DocumentStatus.APPROVED
