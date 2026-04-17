from pydantic import BaseModel


class RequestForQuotationFromPurchaseRequestPayload(BaseModel):
    purchase_request_id: str
