from pydantic import BaseModel, Field


class ProductionOrderPayload(BaseModel):
    product_id: str
    warehouse_id: str
    planned_quantity: float = Field(gt=0)
