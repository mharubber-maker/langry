from app.core.exceptions import DomainError
from app.modules.supplier_quotations.domain.evaluation import (
    SupplierQuotationComparisonCandidate,
    SupplierQuotationComparisonRow,
)


class SupplierQuotationComparisonPolicy:
    @staticmethod
    def compare(
        candidates: list[SupplierQuotationComparisonCandidate],
        *,
        price_weight: float = 0.7,
        lead_time_weight: float = 0.3,
    ) -> list[SupplierQuotationComparisonRow]:
        if not candidates:
            raise DomainError("Cannot compare an empty quotation set.", code="empty_supplier_quotation_set")
        if round(price_weight + lead_time_weight, 6) != 1:
            raise DomainError("Comparison weights must total 1.", code="invalid_comparison_weights")

        min_amount = min(candidate.total_amount for candidate in candidates)
        min_lead_time = min(candidate.max_lead_time_days for candidate in candidates)
        lead_time_denominator = min_lead_time if min_lead_time > 0 else 1

        scored_rows = [
            SupplierQuotationComparisonRow(
                quotation_id=candidate.quotation_id,
                supplier_id=candidate.supplier_id,
                total_amount=candidate.total_amount,
                max_lead_time_days=candidate.max_lead_time_days,
                price_score=100.0 if candidate.total_amount == 0 else (min_amount / candidate.total_amount) * 100,
                lead_time_score=(
                    100.0
                    if candidate.max_lead_time_days == 0
                    else (lead_time_denominator / candidate.max_lead_time_days) * 100
                ),
                total_score=0,
                rank=0,
            )
            for candidate in candidates
        ]

        sorted_rows = sorted(
            (
                SupplierQuotationComparisonRow(
                    quotation_id=row.quotation_id,
                    supplier_id=row.supplier_id,
                    total_amount=row.total_amount,
                    max_lead_time_days=row.max_lead_time_days,
                    price_score=round(row.price_score, 2),
                    lead_time_score=round(row.lead_time_score, 2),
                    total_score=round((row.price_score * price_weight) + (row.lead_time_score * lead_time_weight), 2),
                    rank=0,
                )
                for row in scored_rows
            ),
            key=lambda row: (-row.total_score, row.total_amount, row.max_lead_time_days, row.supplier_id),
        )

        return [
            SupplierQuotationComparisonRow(
                quotation_id=row.quotation_id,
                supplier_id=row.supplier_id,
                total_amount=row.total_amount,
                max_lead_time_days=row.max_lead_time_days,
                price_score=row.price_score,
                lead_time_score=row.lead_time_score,
                total_score=row.total_score,
                rank=index,
            )
            for index, row in enumerate(sorted_rows, start=1)
        ]
