from pydantic import BaseModel, Field


class ProductionRoutingStepPayload(BaseModel):
    sequence_no: int = Field(ge=1)
    step_code: str = Field(min_length=1, max_length=50)
    step_name: str = Field(min_length=2, max_length=150)
    setup_minutes: float = Field(default=0, ge=0)
    run_minutes: float = Field(default=0, ge=0)


class ProductionRoutingPayload(BaseModel):
    product_id: str
    code: str = Field(min_length=1, max_length=50)
    steps: list[ProductionRoutingStepPayload]
