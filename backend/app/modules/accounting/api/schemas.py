from pydantic import BaseModel, Field


class JournalEntryLinePayload(BaseModel):
    account_id: str
    debit: float = Field(default=0, ge=0)
    credit: float = Field(default=0, ge=0)


class JournalEntryPayload(BaseModel):
    reference: str
    source_type: str
    source_id: str
    lines: list[JournalEntryLinePayload]
