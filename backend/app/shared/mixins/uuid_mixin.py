from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(slots=True)
class UUIDMixin:
    id: str = field(default_factory=lambda: str(uuid4()))
