from pydantic import BaseModel, Field


class SalesOrderItemPayload(BaseModel):
    product_id: str
    quantity: float = Field(gt=0)
    unit_price: float = Field(ge=0)


class SalesOrderPayload(BaseModel):
    customer_id: str
    items: list[SalesOrderItemPayload]
