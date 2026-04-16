from pydantic import BaseModel, Field


class MaterialIssueItemPayload(BaseModel):
    product_id: str
    quantity_issued: float = Field(gt=0)


class MaterialIssuePayload(BaseModel):
    production_order_id: str
    warehouse_id: str
    items: list[MaterialIssueItemPayload]
