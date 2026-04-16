from dataclasses import dataclass

from app.shared.base.aggregate_root import AggregateRoot


@dataclass(slots=True)
class Supplier(AggregateRoot):
    code: str = ""
    name: str = ""
    phone: str | None = None
    email: str | None = None
    is_active: bool = True
