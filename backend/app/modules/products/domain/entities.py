from dataclasses import dataclass

from app.shared.base.aggregate_root import AggregateRoot


@dataclass(slots=True)
class Product(AggregateRoot):
    sku: str = ""
    name: str = ""
    product_type: str = "FINISHED_GOOD"
    default_uom: str = "EA"
    is_active: bool = True
