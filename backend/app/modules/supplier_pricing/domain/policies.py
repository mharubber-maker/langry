from collections import defaultdict

from app.core.exceptions import DomainError
from app.modules.supplier_pricing.domain.entities import SourcingDecision, SourcingQuote


class SupplierSourcingPolicy:
    @staticmethod
    def choose_best_single_supplier(
        requested_items: list[dict],
        available_quotes: list[SourcingQuote],
    ) -> SourcingDecision:
        if not requested_items:
            raise DomainError("Cannot source an empty request.", code="empty_sourcing_request")

        requested_by_product: dict[str, float] = defaultdict(float)
        for item in requested_items:
            requested_by_product[item["product_id"]] += item["quantity"]
        quotes_by_supplier: dict[str, dict[str, SourcingQuote]] = defaultdict(dict)

        for quote in available_quotes:
            if quote.product_id not in requested_by_product:
                continue
            if quote.minimum_order_qty > requested_by_product[quote.product_id]:
                continue
            existing = quotes_by_supplier[quote.supplier_id].get(quote.product_id)
            if existing is None or (quote.unit_price, quote.lead_time_days) < (
                existing.unit_price,
                existing.lead_time_days,
            ):
                quotes_by_supplier[quote.supplier_id][quote.product_id] = quote

        candidates: list[SourcingDecision] = []
        for supplier_id, quotes_map in quotes_by_supplier.items():
            if set(quotes_map) != set(requested_by_product):
                continue
            quotes = [quotes_map[product_id] for product_id in requested_by_product]
            currencies = {quote.currency_code for quote in quotes}
            if len(currencies) != 1:
                continue
            candidates.append(
                SourcingDecision(
                    supplier_id=supplier_id,
                    currency_code=quotes[0].currency_code,
                    quotes=quotes,
                )
            )

        if not candidates:
            raise DomainError(
                "No active supplier pricing can cover all requested items.",
                code="sourcing_coverage_not_found",
            )

        candidates.sort(key=lambda candidate: (candidate.total_amount, candidate.max_lead_time_days, candidate.supplier_id))
        return candidates[0]
