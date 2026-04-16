from pydantic import BaseModel, Field


class DocumentAccountingProfilePayload(BaseModel):
    document_type: str = Field(min_length=2, max_length=50)
    event_code: str = Field(min_length=2, max_length=50)
    debit_account_id: str
    credit_account_id: str
    posting_key: str = Field(min_length=2, max_length=100)
    cost_center_id: str | None = None
