from app.db.repositories.supplier_pricing import SQLAlchemySupplierProductPriceRepository
from app.modules.supplier_pricing.domain.entities import (
    SourcingQuote,
    SupplierProductPrice,
)
from app.modules.supplier_pricing.domain.policies import SupplierSourcingPolicy


class SupplierPricingRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemySupplierProductPriceRepository(session)

    def create(self, payload: dict):
        price = SupplierProductPrice(**payload)
        return self.repository.add(price)

    def list_active(self):
        return self.repository.list_active()

    def recommend_supplier(self, requested_items: list[dict]):
        quantities_by_product = self._aggregate_quantities(requested_items)
        rows = self.repository.find_active_prices(
            product_ids=list(quantities_by_product),
        )
        quotes = [
            SourcingQuote(
                supplier_id=row.supplier_id,
                product_id=row.product_id,
                unit_price=row.unit_price,
                quantity=quantities_by_product[row.product_id],
                currency_code=row.currency_code,
                lead_time_days=row.lead_time_days,
                minimum_order_qty=row.minimum_order_qty,
            )
            for row in rows
        ]
        aggregated_items = [
            {"product_id": product_id, "quantity": quantity}
            for product_id, quantity in quantities_by_product.items()
        ]
        return SupplierSourcingPolicy.choose_best_single_supplier(aggregated_items, quotes)

    def resolve_supplier_quotes(self, supplier_id: str, requested_items: list[dict]):
        quantities_by_product = self._aggregate_quantities(requested_items)
        rows = self.repository.find_active_prices(
            product_ids=list(quantities_by_product),
            supplier_id=supplier_id,
        )
        quotes = [
            SourcingQuote(
                supplier_id=row.supplier_id,
                product_id=row.product_id,
                unit_price=row.unit_price,
                quantity=quantities_by_product[row.product_id],
                currency_code=row.currency_code,
                lead_time_days=row.lead_time_days,
                minimum_order_qty=row.minimum_order_qty,
            )
            for row in rows
        ]
        aggregated_items = [
            {"product_id": product_id, "quantity": quantity}
            for product_id, quantity in quantities_by_product.items()
        ]
        return SupplierSourcingPolicy.choose_best_single_supplier(aggregated_items, quotes)

    @staticmethod
    def _aggregate_quantities(requested_items: list[dict]) -> dict[str, float]:
        quantities_by_product: dict[str, float] = {}
        for item in requested_items:
            quantities_by_product[item["product_id"]] = (
                quantities_by_product.get(item["product_id"], 0) + item["quantity"]
            )
        return quantities_by_product
