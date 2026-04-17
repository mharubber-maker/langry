from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.document_status import DocumentStatus


@dataclass(frozen=True, slots=True)
class SupplierQuotationItem:
    product_id: str
    quantity: float
    unit_price: float
    lead_time_days: int = 0

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("Quoted quantity must be positive.", code="invalid_quote_qty")
        if self.unit_price < 0:
            raise DomainError("Quoted price cannot be negative.", code="invalid_quote_price")
        if self.lead_time_days < 0:
            raise DomainError("Lead time cannot be negative.", code="invalid_quote_lead_time")


@dataclass(slots=True)
class SupplierQuotation:
    rfq_id: str
    supplier_id: str
    currency_code: str = "EGP"
    status: DocumentStatus = DocumentStatus.DRAFT
    items: list[SupplierQuotationItem] = field(default_factory=list)

    def add_item(self, item: SupplierQuotationItem) -> None:
        if self.status != DocumentStatus.DRAFT:
            raise DomainError("Only draft quotations can be edited.", code="locked_supplier_quotation")
        self.items.append(item)

    def submit(self) -> None:
        if not self.items:
            raise DomainError("Supplier quotation cannot be submitted without items.", code="empty_supplier_quotation")
        self.status = DocumentStatus.PENDING_APPROVAL

    def approve(self) -> None:
        if self.status != DocumentStatus.PENDING_APPROVAL:
            raise DomainError(
                "Only submitted supplier quotations can be approved.",
                code="invalid_supplier_quotation_state",
            )
        self.status = DocumentStatus.APPROVED
