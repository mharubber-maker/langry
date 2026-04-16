from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class SoftDeleteMixin:
    deleted_at: datetime | None = None
    deleted_by: str | None = None
    delete_reason: str | None = None
