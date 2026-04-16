import unittest

from app.modules.inventory.domain.entities import StockTransfer, StockTransferItem
from app.shared.enums.inventory import StockTransferStatus


class InventoryTests(unittest.TestCase):
    def test_transfer_requires_distinct_warehouses(self) -> None:
        with self.assertRaises(Exception):
            StockTransfer(reference="TR-1", from_warehouse_id="A", to_warehouse_id="A")

    def test_transfer_posts_after_approval(self) -> None:
        transfer = StockTransfer(reference="TR-1", from_warehouse_id="A", to_warehouse_id="B")
        transfer.add_item(StockTransferItem(product_id="SKU-1", quantity=10))

        transfer.approve()
        transfer.post()

        self.assertEqual(transfer.status, StockTransferStatus.POSTED)


if __name__ == "__main__":
    unittest.main()
