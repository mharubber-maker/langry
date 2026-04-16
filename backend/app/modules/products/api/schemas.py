from pydantic import BaseModel, Field


class ProductPayload(BaseModel):
    sku: str = Field(min_length=1, max_length=50)
    name: str = Field(min_length=2, max_length=150)
    product_type: str = Field(default="FINISHED_GOOD", min_length=2, max_length=30)
    default_uom: str = Field(default="EA", min_length=1, max_length=20)
