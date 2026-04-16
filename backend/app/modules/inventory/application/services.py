from app.modules.inventory.domain.entities import InventoryTransactionType
from app.shared.enums.inventory import InventoryDirection


class InventoryBlueprintService:
    def transaction_types(self) -> list[InventoryTransactionType]:
        return [
            InventoryTransactionType("PURCHASE_RECEIPT", "Purchase Receipt", InventoryDirection.INBOUND),
            InventoryTransactionType("PURCHASE_RETURN", "Purchase Return", InventoryDirection.OUTBOUND),
            InventoryTransactionType("PRODUCTION_ISSUE", "Production Issue", InventoryDirection.OUTBOUND),
            InventoryTransactionType("PRODUCTION_RECEIPT", "Production Receipt", InventoryDirection.INBOUND),
            InventoryTransactionType("TRANSFER_OUT", "Transfer Out", InventoryDirection.OUTBOUND),
            InventoryTransactionType("TRANSFER_IN", "Transfer In", InventoryDirection.INBOUND),
        ]
