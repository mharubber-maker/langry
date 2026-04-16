from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.inventory import InventoryDirection, StockTransferStatus


@dataclass(frozen=True, slots=True)
class InventoryTransactionType:
    code: str
    name: str
    direction: InventoryDirection
    affects_cost: bool = True


@dataclass(frozen=True, slots=True)
class StockTransferItem:
    product_id: str
    quantity: float

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise DomainError("Transfer item quantity must be greater than zero.", code="invalid_qty")


@dataclass(slots=True)
class StockTransfer:
    reference: str
    from_warehouse_id: str
    to_warehouse_id: str
    items: list[StockTransferItem] = field(default_factory=list)
    status: StockTransferStatus = StockTransferStatus.DRAFT

    def __post_init__(self) -> None:
        if self.from_warehouse_id == self.to_warehouse_id:
            raise DomainError(
                "Source and destination warehouses must be different.",
                code="same_warehouse_transfer",
            )

    def add_item(self, item: StockTransferItem) -> None:
        self.items.append(item)

    def approve(self) -> None:
        if not self.items:
            raise DomainError("Transfer cannot be approved without items.", code="empty_transfer")
        if self.status != StockTransferStatus.DRAFT:
            raise DomainError("Only draft transfers can be approved.", code="invalid_transfer_state")
        self.status = StockTransferStatus.APPROVED

    def post(self) -> None:
        if self.status != StockTransferStatus.APPROVED:
            raise DomainError("Only approved transfers can be posted.", code="invalid_transfer_state")
        self.status = StockTransferStatus.POSTED
