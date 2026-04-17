from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemyPurchaseRequestRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.db.repositories.sourcing import (
    SQLAlchemyRequestForQuotationRepository,
    SQLAlchemySupplierQuotationAwardRepository,
    SQLAlchemySupplierQuotationNegotiationRepository,
    SQLAlchemySupplierQuotationRepository,
)
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.supplier_quotations.domain.evaluation import (
    NegotiatedQuotationItem,
    SupplierQuotationComparisonCandidate,
)
from app.modules.purchase_orders.application.runtime import PurchaseOrderRuntimeService
from app.modules.supplier_quotations.domain.policies import SupplierQuotationComparisonPolicy
from app.modules.supplier_pricing.application.runtime import SupplierPricingRuntimeService
from app.modules.supplier_quotations.domain.entities import (
    SupplierQuotation,
    SupplierQuotationItem,
)
from app.shared.enums.document_status import DocumentStatus


class SupplierQuotationRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemySupplierQuotationRepository(session)
        self.negotiations = SQLAlchemySupplierQuotationNegotiationRepository(session)
        self.awards = SQLAlchemySupplierQuotationAwardRepository(session)
        self.rfqs = SQLAlchemyRequestForQuotationRepository(session)
        self.purchase_requests = SQLAlchemyPurchaseRequestRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)
        self.supplier_pricing = SupplierPricingRuntimeService(session)

    def list_all(self):
        return self.repository.list_all()

    def get(self, quotation_id: str):
        row = self.repository.get(quotation_id)
        if row is None:
            raise DomainError("Supplier quotation was not found.", code="supplier_quotation_not_found")
        return row

    def list_negotiation_rounds(self, quotation_id: str):
        self.get(quotation_id)
        return self.negotiations.list_rounds(quotation_id)

    def create_from_rfq(self, rfq_id: str, payload: dict):
        rfq = self.rfqs.get(rfq_id)
        if rfq is None:
            raise DomainError("RFQ was not found.", code="rfq_not_found")
        if rfq.status != DocumentStatus.APPROVED.value:
            raise DomainError(
                "Supplier quotations require an issued RFQ.",
                code="invalid_rfq_state",
            )

        quotation = SupplierQuotation(
            rfq_id=rfq.id,
            supplier_id=payload["supplier_id"],
            currency_code=payload.get("currency_code", "EGP"),
        )

        rfq_items = self._aggregate_rfq_items(rfq.items)
        if payload.get("use_supplier_catalog", True):
            decision = self.supplier_pricing.resolve_supplier_quotes(payload["supplier_id"], rfq_items)
            for quote in decision.quotes:
                quotation.add_item(
                    SupplierQuotationItem(
                        product_id=quote.product_id,
                        quantity=quote.quantity,
                        unit_price=quote.unit_price,
                        lead_time_days=quote.lead_time_days,
                    )
                )
        else:
            manual_items = payload.get("items") or []
            manual_by_product = {item["product_id"]: item for item in manual_items}
            expected_products = {item["product_id"] for item in rfq_items}
            if set(manual_by_product) != expected_products:
                raise DomainError(
                    "Manual quotation items must cover all RFQ products exactly once.",
                    code="invalid_supplier_quotation_items",
                )
            for rfq_item in rfq_items:
                quoted = manual_by_product[rfq_item["product_id"]]
                quotation.add_item(
                    SupplierQuotationItem(
                        product_id=rfq_item["product_id"],
                        quantity=rfq_item["quantity"],
                        unit_price=quoted["unit_price"],
                        lead_time_days=quoted.get("lead_time_days", 0),
                    )
                )

        row = self.repository.add(quotation, quotation_no=generate_document_code("SQ"))
        self.status_history.add(build_initial_status_change("SUPPLIER_QUOTATION", row.id))
        return row

    def submit(self, quotation_id: str, actor_id: str | None = None):
        row = self.get(quotation_id)
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError(
                "Only draft supplier quotations can be submitted.",
                code="invalid_supplier_quotation_state",
            )
        if not row.items:
            raise DomainError(
                "Supplier quotation cannot be submitted without items.",
                code="empty_supplier_quotation",
            )

        self.repository.update_status(row, DocumentStatus.PENDING_APPROVAL.value)
        self.status_history.add(
            build_status_change(
                "SUPPLIER_QUOTATION",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.PENDING_APPROVAL,
                actor_id=actor_id,
            )
        )
        return row

    def approve(self, quotation_id: str, actor_id: str | None = None):
        row = self.get(quotation_id)
        if row.status != DocumentStatus.PENDING_APPROVAL.value:
            raise DomainError(
                "Only submitted supplier quotations can be approved.",
                code="invalid_supplier_quotation_state",
            )

        self.repository.update_status(row, DocumentStatus.APPROVED.value)
        self.status_history.add(
            build_status_change(
                "SUPPLIER_QUOTATION",
                row.id,
                current_status=DocumentStatus.PENDING_APPROVAL.value,
                target_status=DocumentStatus.APPROVED,
                actor_id=actor_id,
            )
        )
        return row

    def comparison_matrix(self, rfq_id: str):
        rfq = self.rfqs.get(rfq_id)
        if rfq is None:
            raise DomainError("RFQ was not found.", code="rfq_not_found")
        quotations = [
            quotation
            for quotation in self.repository.list_by_rfq(rfq_id)
            if quotation.status in {DocumentStatus.APPROVED.value, DocumentStatus.PENDING_APPROVAL.value}
        ]
        if not quotations:
            raise DomainError(
                "RFQ has no comparable supplier quotations yet.",
                code="supplier_quotation_comparison_not_ready",
            )

        candidates = [
            SupplierQuotationComparisonCandidate(
                quotation_id=quotation.id,
                supplier_id=quotation.supplier_id,
                total_amount=sum(item.quantity * item.unit_price for item in quotation.items),
                max_lead_time_days=max((item.lead_time_days for item in quotation.items), default=0),
            )
            for quotation in quotations
        ]
        return SupplierQuotationComparisonPolicy.compare(candidates)

    def record_negotiation_round(
        self,
        quotation_id: str,
        payload: dict,
        actor_id: str | None = None,
    ):
        row = self.get(quotation_id)
        if self.awards.get_by_quotation(quotation_id) is not None:
            raise DomainError(
                "Awarded supplier quotations cannot be renegotiated.",
                code="supplier_quotation_already_awarded",
            )
        if row.status not in {DocumentStatus.DRAFT.value, DocumentStatus.PENDING_APPROVAL.value}:
            raise DomainError(
                "Negotiation rounds are only allowed for draft or submitted quotations.",
                code="invalid_supplier_quotation_state",
            )

        revised_items = [NegotiatedQuotationItem(**item) for item in payload["items"]]
        revised_by_product = {item.product_id: item for item in revised_items}
        quotation_products = {item.product_id for item in row.items}
        if set(revised_by_product) != quotation_products:
            raise DomainError(
                "Negotiation round items must cover the quotation products exactly once.",
                code="invalid_negotiation_round_items",
            )

        next_round_no = len(self.negotiations.list_rounds(quotation_id)) + 1
        round_row = self.negotiations.add_round(
            quotation_id=quotation_id,
            round_no=next_round_no,
            items=[
                {
                    "product_id": item.product_id,
                    "unit_price": item.unit_price,
                    "lead_time_days": item.lead_time_days,
                }
                for item in revised_items
            ],
            note=payload.get("note"),
            negotiated_by=actor_id,
        )
        self.repository.replace_items(
            row,
            {
                item.product_id: {
                    "unit_price": item.unit_price,
                    "lead_time_days": item.lead_time_days,
                }
                for item in revised_items
            },
        )
        if row.status == DocumentStatus.PENDING_APPROVAL.value:
            self.repository.update_status(row, DocumentStatus.DRAFT.value)
            self.status_history.add(
                build_status_change(
                    "SUPPLIER_QUOTATION",
                    row.id,
                    current_status=DocumentStatus.PENDING_APPROVAL.value,
                    target_status=DocumentStatus.DRAFT,
                    actor_id=actor_id,
                    reason="Negotiation round reopened the quotation for repricing.",
                )
            )
        return round_row

    def award(
        self,
        quotation_id: str,
        actor_id: str | None = None,
        reason: str | None = None,
    ):
        row = self.get(quotation_id)
        if row.status != DocumentStatus.APPROVED.value:
            raise DomainError(
                "Only approved supplier quotations can be awarded.",
                code="invalid_supplier_quotation_state",
            )
        if self.awards.get_by_quotation(quotation_id) is not None:
            raise DomainError(
                "This supplier quotation is already awarded.",
                code="supplier_quotation_already_awarded",
            )
        if self.awards.get_by_rfq(row.rfq_id) is not None:
            raise DomainError(
                "An award already exists for this RFQ.",
                code="rfq_award_already_exists",
            )

        comparison = self.comparison_matrix(row.rfq_id)
        selected = next((item for item in comparison if item.quotation_id == quotation_id), None)
        if selected is None:
            raise DomainError(
                "Selected quotation is not part of the comparison matrix.",
                code="supplier_quotation_not_in_comparison",
            )

        return self.awards.add(
            rfq_id=row.rfq_id,
            quotation_id=row.id,
            price_score=selected.price_score,
            lead_time_score=selected.lead_time_score,
            total_score=selected.total_score,
            award_reason=reason,
            awarded_by=actor_id,
        )

    def convert_to_purchase_order(self, quotation_id: str, actor_id: str | None = None):
        row = self.get(quotation_id)
        if row.status != DocumentStatus.APPROVED.value:
            raise DomainError(
                "Only approved supplier quotations can be converted to purchase orders.",
                code="invalid_supplier_quotation_state",
            )
        if self.awards.get_by_quotation(quotation_id) is None:
            raise DomainError(
                "Supplier quotation must be awarded before conversion to purchase order.",
                code="supplier_quotation_not_awarded",
            )
        rfq = self.rfqs.get(row.rfq_id)
        if rfq is None:
            raise DomainError("RFQ was not found.", code="rfq_not_found")
        purchase_request = self.purchase_requests.get(rfq.purchase_request_id)
        if purchase_request is None:
            raise DomainError("Purchase request was not found.", code="purchase_request_not_found")

        payload = {
            "supplier_id": row.supplier_id,
            "purchase_request_id": purchase_request.id,
            "supplier_quotation_id": row.id,
            "items": [
                {
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "unit_cost": item.unit_price,
                }
                for item in row.items
            ],
        }
        return PurchaseOrderRuntimeService(self.session).create(payload, actor_id=actor_id)

    @staticmethod
    def _aggregate_rfq_items(items) -> list[dict]:
        quantities_by_product: dict[str, float] = {}
        for item in items:
            quantities_by_product[item.product_id] = quantities_by_product.get(item.product_id, 0) + item.quantity
        return [
            {"product_id": product_id, "quantity": quantity}
            for product_id, quantity in quantities_by_product.items()
        ]
