from pydantic import BaseModel, Field


class WarehousePayload(BaseModel):
    branch_id: str = Field(min_length=1, max_length=36)
    code: str = Field(min_length=1, max_length=30)
    name: str = Field(min_length=2, max_length=150)
    warehouse_type: str = Field(default="STANDARD", min_length=2, max_length=30)
