from pydantic import BaseModel, Field


class ProductionReceiptItemPayload(BaseModel):
    product_id: str
    quantity_received: float = Field(gt=0)


class ProductionReceiptPayload(BaseModel):
    production_order_id: str
    warehouse_id: str
    items: list[ProductionReceiptItemPayload]
