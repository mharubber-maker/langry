from dataclasses import dataclass

from app.shared.base.aggregate_root import AggregateRoot


@dataclass(slots=True)
class Branch(AggregateRoot):
    company_id: str = ""
    code: str = ""
    name: str = ""
    branch_type: str = "OPERATIONS"
    is_active: bool = True
