from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional


class ShippingOrderBase(BaseModel):
    brand_id: Optional[str] = None
    sales_invoice_id: Optional[str] = None
    customer_id: str
    shipping_no: str
    shipping_date: datetime
    shipping_status: str = "PENDING"
    shipping_cost: float = 0.0
    notes: Optional[str] = None


class ShippingOrderCreate(ShippingOrderBase):
    pass


class ShippingOrder(ShippingOrderBase):
    id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
