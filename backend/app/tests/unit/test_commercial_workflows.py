import unittest

from app.modules.purchase_requests.domain.entities import PurchaseRequest, PurchaseRequestItem
from app.modules.posting_profiles.domain.entities import DocumentAccountingProfile
from app.modules.purchase_orders.domain.entities import PurchaseOrder, PurchaseOrderItem
from app.modules.purchase_receipts.domain.entities import PurchaseReceipt, PurchaseReceiptItem
from app.modules.sales_invoices.domain.entities import SalesInvoice, SalesInvoiceItem
from app.modules.sales_orders.domain.entities import SalesOrder, SalesOrderItem
from app.shared.enums.document_status import DocumentStatus


class CommercialWorkflowTests(unittest.TestCase):
    def test_purchase_order_requires_items_before_approval(self) -> None:
        purchase_order = PurchaseOrder(supplier_id="SUP-1")

        with self.assertRaises(Exception):
            purchase_order.approve()

        purchase_order.add_item(PurchaseOrderItem(product_id="P-1", quantity=5, unit_cost=10))
        purchase_order.approve()
        self.assertEqual(purchase_order.status, DocumentStatus.APPROVED)

    def test_purchase_receipt_posts_with_items(self) -> None:
        receipt = PurchaseReceipt(
            purchase_order_id="PO-1",
            warehouse_id="WH-1",
            supplier_id="SUP-1",
        )
        receipt.add_item(PurchaseReceiptItem(product_id="P-1", quantity_received=5, unit_cost=12))
        receipt.post()
        self.assertEqual(receipt.status, DocumentStatus.POSTED)

    def test_sales_invoice_posts_with_items(self) -> None:
        invoice = SalesInvoice(customer_id="C-1", sales_order_id="SO-1")
        invoice.add_item(SalesInvoiceItem(product_id="P-1", quantity=2, unit_price=50))
        invoice.post()
        self.assertEqual(invoice.status, DocumentStatus.POSTED)

    def test_purchase_request_requires_submit_before_approval_flow(self) -> None:
        request = PurchaseRequest(requester_id="U-1")
        request.add_item(PurchaseRequestItem(product_id="P-1", quantity=3))
        request.submit()
        self.assertEqual(request.status, DocumentStatus.PENDING_APPROVAL)

    def test_sales_order_confirms_with_valid_items(self) -> None:
        order = SalesOrder(customer_id="C-1")
        order.add_item(SalesOrderItem(product_id="P-1", quantity=2, unit_price=25))
        order.confirm()
        self.assertEqual(order.status, DocumentStatus.APPROVED)

    def test_posting_profile_requires_distinct_accounts(self) -> None:
        profile = DocumentAccountingProfile(
            document_type="SALES_INVOICE",
            event_code="AR_REVENUE",
            debit_account_id="A1",
            credit_account_id="A1",
            posting_key="sales-ar",
        )

        with self.assertRaises(Exception):
            profile.validate()


if __name__ == "__main__":
    unittest.main()
