from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class PurchaseRequestItem:
    product_id: str
    quantity: float

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("Requested quantity must be positive.", code="invalid_qty")


@dataclass(slots=True)
class PurchaseRequest:
    requester_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[PurchaseRequestItem] = field(default_factory=list)

    def add_item(self, item: PurchaseRequestItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft requests can be edited.", code="locked_request")
        self.items.append(item)

    def submit(self) -> None:
        if not self.items:
            raise DomainError("Purchase request cannot be submitted without items.", code="empty_request")
        self.status = DocumentStatus.PENDING_APPROVAL
