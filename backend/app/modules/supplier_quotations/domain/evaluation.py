from dataclasses import dataclass

from app.core.exceptions import DomainError


@dataclass(frozen=True, slots=True)
class SupplierQuotationComparisonCandidate:
    quotation_id: str
    supplier_id: str
    total_amount: float
    max_lead_time_days: int

    def __post_init__(self) -> None:
        if self.total_amount < 0:
            raise DomainError("Comparison total amount cannot be negative.", code="invalid_comparison_amount")
        if self.max_lead_time_days < 0:
            raise DomainError("Comparison lead time cannot be negative.", code="invalid_comparison_lead_time")


@dataclass(frozen=True, slots=True)
class SupplierQuotationComparisonRow:
    quotation_id: str
    supplier_id: str
    total_amount: float
    max_lead_time_days: int
    price_score: float
    lead_time_score: float
    total_score: float
    rank: int


@dataclass(frozen=True, slots=True)
class NegotiatedQuotationItem:
    product_id: str
    unit_price: float
    lead_time_days: int = 0

    def __post_init__(self) -> None:
        if self.unit_price < 0:
            raise DomainError("Negotiated unit price cannot be negative.", code="invalid_negotiated_price")
        if self.lead_time_days < 0:
            raise DomainError("Negotiated lead time cannot be negative.", code="invalid_negotiated_lead_time")
