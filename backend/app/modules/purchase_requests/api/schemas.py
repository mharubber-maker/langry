from pydantic import BaseModel, Field


class PurchaseRequestItemPayload(BaseModel):
    product_id: str
    quantity: float = Field(gt=0)


class PurchaseRequestPayload(BaseModel):
    requester_id: str
    items: list[PurchaseRequestItemPayload]


class PurchaseRequestToOrderPayload(BaseModel):
    supplier_id: str | None = None
