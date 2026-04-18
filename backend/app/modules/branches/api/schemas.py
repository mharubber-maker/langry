from pydantic import BaseModel, Field


class BranchPayload(BaseModel):
    company_id: str = Field(min_length=1, max_length=100)
    code: str = Field(min_length=1, max_length=30)
    name: str = Field(min_length=2, max_length=150)
    branch_type: str = Field(default="OPERATIONS", min_length=2, max_length=30)
    phone: str | None = Field(default=None, max_length=30)
    address: str | None = Field(default=None, max_length=500)
