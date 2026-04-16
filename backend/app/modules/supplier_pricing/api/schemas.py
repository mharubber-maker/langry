from pydantic import BaseModel, Field


class SupplierProductPricePayload(BaseModel):
    supplier_id: str
    product_id: str
    unit_price: float = Field(ge=0)
    currency_code: str = Field(min_length=3, max_length=3, default="EGP")
    minimum_order_qty: float = Field(gt=0, default=1)
    lead_time_days: int = Field(ge=0, default=0)
    is_active: bool = True
    note: str | None = None
