from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class MaterialIssueItem:
    product_id: str
    quantity_issued: float

    def __post_init__(self) -> None:
        if self.quantity_issued <= 0:
            raise DomainError("Issued quantity must be positive.", code="invalid_qty")


@dataclass(slots=True)
class MaterialIssue:
    production_order_id: str
    warehouse_id: str
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[MaterialIssueItem] = field(default_factory=list)

    def add_item(self, item: MaterialIssueItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft material issues can be edited.", code="invalid_state")
        self.items.append(item)

    def post(self) -> None:
        if not self.items:
            raise DomainError("Material issue cannot be posted without items.", code="empty_material_issue")
        self.status = DocumentStatus.POSTED
