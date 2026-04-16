from dataclasses import dataclass

from app.shared.base.aggregate_root import AggregateRoot


@dataclass(slots=True)
class Warehouse(AggregateRoot):
    branch_id: str = ""
    code: str = ""
    name: str = ""
    warehouse_type: str = "STANDARD"
    is_active: bool = True
