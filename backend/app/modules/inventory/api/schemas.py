from pydantic import BaseModel, Field


class StockTransferItemPayload(BaseModel):
    product_id: str
    quantity: float = Field(gt=0)


class StockTransferPayload(BaseModel):
    reference: str
    from_warehouse_id: str
    to_warehouse_id: str
    items: list[StockTransferItemPayload]
