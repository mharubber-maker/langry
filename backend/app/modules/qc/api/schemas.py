from pydantic import BaseModel, Field


class QcDecisionPayload(BaseModel):
    production_order_id: str
    accepted_quantity: float = Field(ge=0)
    rejected_quantity: float = Field(ge=0)
