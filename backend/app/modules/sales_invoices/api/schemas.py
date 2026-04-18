from pydantic import BaseModel, Field


class SalesInvoiceItemPayload(BaseModel):
    product_id: str
    quantity: float = Field(gt=0)
    unit_price: float = Field(ge=0)
    design_image_url: str | None = None


class SalesInvoicePayload(BaseModel):
    customer_id: str
    sales_order_id: str | None = None
    payment_method: str | None = None
    transfer_image_url: str | None = None
    items: list[SalesInvoiceItemPayload]
