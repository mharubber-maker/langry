from dataclasses import dataclass, field

from app.shared.utils.ids import generate_uuid


@dataclass(slots=True)
class UUIDMixin:
    id: str = field(default_factory=generate_uuid)
