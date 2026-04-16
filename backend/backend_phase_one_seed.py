from uuid import uuid4

from app.shared.enums.accounting import AccountNormalBalance
from app.shared.enums.inventory import InventoryDirection

ACCOUNT_TYPES = [
    ("ASSET", "Assets", AccountNormalBalance.DEBIT.value),
    ("LIABILITY", "Liabilities", AccountNormalBalance.CREDIT.value),
    ("EQUITY", "Equity", AccountNormalBalance.CREDIT.value),
    ("REVENUE", "Revenue", AccountNormalBalance.CREDIT.value),
    ("EXPENSE", "Expense", AccountNormalBalance.DEBIT.value),
    ("COGS", "Cost of Goods Sold", AccountNormalBalance.DEBIT.value),
]

INVENTORY_TXN_TYPES = [
    ("PURCHASE_RECEIPT", "Purchase Receipt", InventoryDirection.INBOUND.value, True, True),
    ("PURCHASE_RETURN", "Purchase Return", InventoryDirection.OUTBOUND.value, True, True),
    ("PRODUCTION_ISSUE", "Production Issue", InventoryDirection.OUTBOUND.value, True, True),
    ("PRODUCTION_RECEIPT", "Production Receipt", InventoryDirection.INBOUND.value, True, True),
    ("TRANSFER_OUT", "Transfer Out", InventoryDirection.OUTBOUND.value, True, True),
    ("TRANSFER_IN", "Transfer In", InventoryDirection.INBOUND.value, True, True),
    ("ADJUSTMENT_IN", "Adjustment In", InventoryDirection.INBOUND.value, True, True),
    ("ADJUSTMENT_OUT", "Adjustment Out", InventoryDirection.OUTBOUND.value, True, True),
]


def build_seed_preview() -> dict[str, list[dict[str, str | bool]]]:
    return {
        "account_types": [
            {
                "id": str(uuid4()),
                "code": code,
                "name": name,
                "normal_balance": balance,
            }
            for code, name, balance in ACCOUNT_TYPES
        ],
        "inventory_txn_types": [
            {
                "id": str(uuid4()),
                "code": code,
                "name": name,
                "direction": direction,
                "affects_cost": affects_cost,
                "is_system": is_system,
            }
            for code, name, direction, affects_cost, is_system in INVENTORY_TXN_TYPES
        ],
    }


if __name__ == "__main__":
    preview = build_seed_preview()
    for group, rows in preview.items():
        print(group)
        for row in rows:
            print(row)
