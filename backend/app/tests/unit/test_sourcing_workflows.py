import unittest

from app.core.exceptions import DomainError
from app.modules.request_for_quotations.domain.entities import (
    RequestForQuotation,
    RequestForQuotationItem,
)
from app.modules.supplier_quotations.domain.entities import (
    SupplierQuotation,
    SupplierQuotationItem,
)
from app.shared.enums.document_status import DocumentStatus


class SourcingWorkflowTests(unittest.TestCase):
    def test_rfq_issues_with_items(self) -> None:
        rfq = RequestForQuotation(purchase_request_id="PR-1")
        rfq.add_item(RequestForQuotationItem(product_id="P-1", quantity=4))
        rfq.issue()
        self.assertEqual(rfq.status, DocumentStatus.APPROVED)

    def test_supplier_quotation_requires_submission_before_approval(self) -> None:
        quotation = SupplierQuotation(rfq_id="RFQ-1", supplier_id="SUP-1")
        quotation.add_item(
            SupplierQuotationItem(
                product_id="P-1",
                quantity=4,
                unit_price=15,
                lead_time_days=2,
            )
        )
        quotation.submit()
        quotation.approve()
        self.assertEqual(quotation.status, DocumentStatus.APPROVED)

    def test_supplier_quotation_rejects_approval_from_draft(self) -> None:
        quotation = SupplierQuotation(rfq_id="RFQ-1", supplier_id="SUP-1")

        with self.assertRaises(DomainError):
            quotation.approve()


if __name__ == "__main__":
    unittest.main()
