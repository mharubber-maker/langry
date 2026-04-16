from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(slots=True)
class AuditMixin:
    created_by: str | None = None
    updated_by: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))
