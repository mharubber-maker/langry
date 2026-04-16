from pydantic import BaseModel, Field


class DocumentNumberSeriesPayload(BaseModel):
    document_type: str = Field(min_length=2, max_length=50)
    series_code: str = Field(min_length=1, max_length=50)
    prefix: str = Field(default="", max_length=30)
    suffix: str = Field(default="", max_length=30)
    padding_length: int = Field(default=6, ge=1, le=20)
