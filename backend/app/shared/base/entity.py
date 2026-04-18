from dataclasses import dataclass, field
from datetime import UTC, datetime

from app.shared.utils.ids import generate_uuid


@dataclass(slots=True)
class Entity:
    id: str = field(default_factory=generate_uuid)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))
