import unittest

from app.modules.costing.domain.entities import ProductCostSnapshot
from app.modules.material_issues.domain.entities import MaterialIssue, MaterialIssueItem
from app.modules.production_orders.domain.entities import ProductionOrder
from app.modules.production_receipts.domain.entities import ProductionReceipt, ProductionReceiptItem
from app.modules.qc.domain.entities import QcInspection
from app.shared.enums.document_status import DocumentStatus
from app.shared.enums.production import ProductionOrderStatus


class ProductionAndCostingTests(unittest.TestCase):
    def test_production_order_releases_and_completes(self) -> None:
        order = ProductionOrder(product_id="P-1", warehouse_id="W-1", planned_quantity=10)
        order.release()
        order.receive(10)
        self.assertEqual(order.status, ProductionOrderStatus.COMPLETED)

    def test_production_order_moves_to_in_progress_on_partial_receipt(self) -> None:
        order = ProductionOrder(product_id="P-1", warehouse_id="W-1", planned_quantity=10)
        order.release()
        order.receive(4)
        self.assertEqual(order.status, ProductionOrderStatus.IN_PROGRESS)

    def test_material_issue_posts_with_items(self) -> None:
        issue = MaterialIssue(production_order_id="PO-1", warehouse_id="W-1")
        issue.add_item(MaterialIssueItem(product_id="RM-1", quantity_issued=4))
        issue.post()
        self.assertEqual(issue.status, DocumentStatus.POSTED)

    def test_production_receipt_posts_with_items(self) -> None:
        receipt = ProductionReceipt(production_order_id="PO-1", warehouse_id="FG-1")
        receipt.add_item(ProductionReceiptItem(product_id="FG-1", quantity_received=7))
        receipt.post()
        self.assertEqual(receipt.status, DocumentStatus.POSTED)

    def test_qc_decision_sets_partial_when_needed(self) -> None:
        qc = QcInspection(production_order_id="PO-1")
        qc.decide(accepted_quantity=8, rejected_quantity=2)
        self.assertEqual(qc.decision, "PARTIAL")

    def test_cost_snapshot_calculates_total_and_unit(self) -> None:
        snapshot = ProductCostSnapshot(
            quantity_basis=10,
            material_cost=100,
            labor_cost=50,
            overhead_cost=20,
            waste_cost=10,
        )
        snapshot.finalize()
        self.assertEqual(snapshot.total_cost, 180)
        self.assertEqual(snapshot.cost_per_unit, 18)


if __name__ == "__main__":
    unittest.main()
