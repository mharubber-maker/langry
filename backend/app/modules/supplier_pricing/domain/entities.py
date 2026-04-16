from dataclasses import dataclass
from datetime import datetime

from app.core.exceptions import DomainError


@dataclass(frozen=True, slots=True)
class SupplierProductPrice:
    supplier_id: str
    product_id: str
    unit_price: float
    currency_code: str = "EGP"
    minimum_order_qty: float = 1
    lead_time_days: int = 0
    is_active: bool = True
    valid_from: datetime | None = None
    valid_to: datetime | None = None
    note: str | None = None

    def __post_init__(self) -> None:
        if self.unit_price < 0:
            raise DomainError("Supplier unit price cannot be negative.", code="invalid_supplier_price")
        if self.minimum_order_qty <= 0:
            raise DomainError("Minimum order quantity must be positive.", code="invalid_minimum_order_qty")
        if self.lead_time_days < 0:
            raise DomainError("Lead time cannot be negative.", code="invalid_lead_time")
        if len(self.currency_code) != 3:
            raise DomainError("Currency code must be 3 characters.", code="invalid_currency_code")
        if self.valid_from and self.valid_to and self.valid_from > self.valid_to:
            raise DomainError("Price validity range is invalid.", code="invalid_validity_range")


@dataclass(frozen=True, slots=True)
class SourcingQuote:
    supplier_id: str
    product_id: str
    unit_price: float
    quantity: float
    currency_code: str
    lead_time_days: int
    minimum_order_qty: float

    @property
    def line_total(self) -> float:
        return self.unit_price * self.quantity


@dataclass(frozen=True, slots=True)
class SourcingDecision:
    supplier_id: str
    currency_code: str
    quotes: list[SourcingQuote]

    @property
    def total_amount(self) -> float:
        return sum(quote.line_total for quote in self.quotes)

    @property
    def max_lead_time_days(self) -> int:
        return max((quote.lead_time_days for quote in self.quotes), default=0)
