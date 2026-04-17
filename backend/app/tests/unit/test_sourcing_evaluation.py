import unittest

from app.core.exceptions import DomainError
from app.modules.supplier_quotations.domain.evaluation import (
    NegotiatedQuotationItem,
    SupplierQuotationComparisonCandidate,
)
from app.modules.supplier_quotations.domain.policies import SupplierQuotationComparisonPolicy


class SourcingEvaluationTests(unittest.TestCase):
    def test_comparison_policy_ranks_best_quote(self) -> None:
        rows = SupplierQuotationComparisonPolicy.compare(
            [
                SupplierQuotationComparisonCandidate(
                    quotation_id="Q-1",
                    supplier_id="SUP-1",
                    total_amount=100,
                    max_lead_time_days=4,
                ),
                SupplierQuotationComparisonCandidate(
                    quotation_id="Q-2",
                    supplier_id="SUP-2",
                    total_amount=110,
                    max_lead_time_days=2,
                ),
            ]
        )

        self.assertEqual(rows[0].quotation_id, "Q-2")
        self.assertEqual(rows[0].rank, 1)
        self.assertGreater(rows[0].total_score, rows[1].total_score)

    def test_comparison_policy_requires_candidates(self) -> None:
        with self.assertRaises(DomainError):
            SupplierQuotationComparisonPolicy.compare([])

    def test_negotiated_item_rejects_negative_values(self) -> None:
        with self.assertRaises(DomainError):
            NegotiatedQuotationItem(product_id="P-1", unit_price=-1, lead_time_days=0)


if __name__ == "__main__":
    unittest.main()
