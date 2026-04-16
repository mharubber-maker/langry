from pydantic import BaseModel, Field


class ProductCostSnapshotPayload(BaseModel):
    quantity_basis: float = Field(gt=0)
    material_cost: float = Field(default=0, ge=0)
    labor_cost: float = Field(default=0, ge=0)
    overhead_cost: float = Field(default=0, ge=0)
    waste_cost: float = Field(default=0, ge=0)
