from dataclasses import dataclass, field

from app.core.exceptions import DomainError


@dataclass(frozen=True, slots=True)
class BillOfMaterialItem:
    component_product_id: str
    quantity: float
    scrap_factor: float = 0

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("BOM component quantity must be positive.", code="invalid_qty")
        if self.scrap_factor < 0:
            raise DomainError("Scrap factor cannot be negative.", code="invalid_scrap_factor")


@dataclass(slots=True)
class BillOfMaterial:
    product_id: str
    code: str
    base_quantity: float = 1
    items: list[BillOfMaterialItem] = field(default_factory=list)

    def add_item(self, item: BillOfMaterialItem) -> None:
        self.items.append(item)

    def validate(self) -> None:
        if self.base_quantity <= 0:
            raise DomainError("BOM base quantity must be positive.", code="invalid_qty")
        if not self.items:
            raise DomainError("BOM must contain at least one component.", code="empty_bom")
