from pydantic import BaseModel, Field


class PurchaseReceiptItemPayload(BaseModel):
    product_id: str
    quantity_received: float = Field(gt=0)
    unit_cost: float = Field(ge=0)


class PurchaseReceiptPayload(BaseModel):
    purchase_order_id: str
    warehouse_id: str
    supplier_id: str
    items: list[PurchaseReceiptItemPayload]
