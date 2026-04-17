from pydantic import BaseModel, Field


class SupplierQuotationItemPayload(BaseModel):
    product_id: str
    unit_price: float = Field(ge=0)
    lead_time_days: int = Field(ge=0, default=0)


class SupplierQuotationPayload(BaseModel):
    supplier_id: str
    currency_code: str = Field(min_length=3, max_length=3, default="EGP")
    use_supplier_catalog: bool = True
    items: list[SupplierQuotationItemPayload] | None = None


class NegotiationRoundItemPayload(BaseModel):
    product_id: str
    unit_price: float = Field(ge=0)
    lead_time_days: int = Field(ge=0, default=0)


class NegotiationRoundPayload(BaseModel):
    note: str | None = None
    items: list[NegotiationRoundItemPayload]


class SupplierQuotationAwardPayload(BaseModel):
    reason: str | None = None
