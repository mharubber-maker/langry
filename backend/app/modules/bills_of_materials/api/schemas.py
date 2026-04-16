from pydantic import BaseModel, Field


class BillOfMaterialItemPayload(BaseModel):
    component_product_id: str
    quantity: float = Field(gt=0)
    scrap_factor: float = Field(default=0, ge=0)


class BillOfMaterialPayload(BaseModel):
    product_id: str
    code: str = Field(min_length=1, max_length=50)
    base_quantity: float = Field(default=1, gt=0)
    items: list[BillOfMaterialItemPayload]
