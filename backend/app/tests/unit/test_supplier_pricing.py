import unittest

from app.core.exceptions import DomainError
from app.modules.supplier_pricing.domain.entities import SourcingQuote, SupplierProductPrice
from app.modules.supplier_pricing.domain.policies import SupplierSourcingPolicy


class SupplierPricingTests(unittest.TestCase):
    def test_supplier_price_validates_positive_constraints(self) -> None:
        with self.assertRaises(DomainError):
            SupplierProductPrice(
                supplier_id="SUP-1",
                product_id="P-1",
                unit_price=-1,
            )

    def test_policy_selects_lowest_total_supplier_covering_all_items(self) -> None:
        requested_items = [
            {"product_id": "P-1", "quantity": 2},
            {"product_id": "P-2", "quantity": 1},
        ]
        quotes = [
            SourcingQuote(
                supplier_id="SUP-1",
                product_id="P-1",
                unit_price=10,
                quantity=2,
                currency_code="EGP",
                lead_time_days=3,
                minimum_order_qty=1,
            ),
            SourcingQuote(
                supplier_id="SUP-1",
                product_id="P-2",
                unit_price=15,
                quantity=1,
                currency_code="EGP",
                lead_time_days=3,
                minimum_order_qty=1,
            ),
            SourcingQuote(
                supplier_id="SUP-2",
                product_id="P-1",
                unit_price=8,
                quantity=2,
                currency_code="EGP",
                lead_time_days=6,
                minimum_order_qty=1,
            ),
            SourcingQuote(
                supplier_id="SUP-2",
                product_id="P-2",
                unit_price=20,
                quantity=1,
                currency_code="EGP",
                lead_time_days=6,
                minimum_order_qty=1,
            ),
        ]

        decision = SupplierSourcingPolicy.choose_best_single_supplier(requested_items, quotes)
        self.assertEqual(decision.supplier_id, "SUP-1")
        self.assertEqual(decision.total_amount, 35)

    def test_policy_rejects_partial_coverage(self) -> None:
        requested_items = [{"product_id": "P-1", "quantity": 2}, {"product_id": "P-2", "quantity": 1}]
        quotes = [
            SourcingQuote(
                supplier_id="SUP-1",
                product_id="P-1",
                unit_price=10,
                quantity=2,
                currency_code="EGP",
                lead_time_days=3,
                minimum_order_qty=1,
            )
        ]

        with self.assertRaises(DomainError):
            SupplierSourcingPolicy.choose_best_single_supplier(requested_items, quotes)

    def test_policy_aggregates_duplicate_request_lines(self) -> None:
        requested_items = [{"product_id": "P-1", "quantity": 2}, {"product_id": "P-1", "quantity": 3}]
        quotes = [
            SourcingQuote(
                supplier_id="SUP-1",
                product_id="P-1",
                unit_price=10,
                quantity=5,
                currency_code="EGP",
                lead_time_days=2,
                minimum_order_qty=1,
            )
        ]

        decision = SupplierSourcingPolicy.choose_best_single_supplier(requested_items, quotes)
        self.assertEqual(decision.total_amount, 50)


if __name__ == "__main__":
    unittest.main()
