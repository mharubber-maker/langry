from pydantic import BaseModel, Field


class PurchaseOrderItemPayload(BaseModel):
    product_id: str
    quantity: float = Field(gt=0)
    unit_cost: float = Field(ge=0)


class PurchaseOrderPayload(BaseModel):
    supplier_id: str
    purchase_request_id: str | None = None
    items: list[PurchaseOrderItemPayload]
