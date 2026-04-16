from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemyPurchaseRequestRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.purchase_orders.application.runtime import PurchaseOrderRuntimeService
from app.modules.purchase_requests.domain.entities import PurchaseRequest, PurchaseRequestItem
from app.modules.supplier_pricing.application.runtime import SupplierPricingRuntimeService
from app.shared.enums.document_status import DocumentStatus


class PurchaseRequestRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyPurchaseRequestRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)
        self.supplier_pricing = SupplierPricingRuntimeService(session)

    def create(self, payload: dict):
        request = PurchaseRequest(requester_id=payload["requester_id"])
        for item in payload["items"]:
            request.add_item(PurchaseRequestItem(**item))

        row = self.repository.add(request, request_no=generate_document_code("PR"))
        self.status_history.add(build_initial_status_change("PURCHASE_REQUEST", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def submit(self, request_id: str, actor_id: str | None = None):
        row = self.repository.get(request_id)
        if row is None:
            raise DomainError("Purchase request was not found.", code="purchase_request_not_found")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft purchase requests can be submitted.", code="invalid_purchase_request_state")
        if not row.items:
            raise DomainError("Purchase request cannot be submitted without items.", code="empty_purchase_request")

        self.repository.update_status(row, DocumentStatus.PENDING_APPROVAL.value)
        self.status_history.add(
            build_status_change(
                "PURCHASE_REQUEST",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.PENDING_APPROVAL,
                actor_id=actor_id,
            )
        )
        return row

    def approve(self, request_id: str, actor_id: str | None = None):
        row = self.repository.get(request_id)
        if row is None:
            raise DomainError("Purchase request was not found.", code="purchase_request_not_found")
        if row.status != DocumentStatus.PENDING_APPROVAL.value:
            raise DomainError(
                "Only submitted purchase requests can be approved.",
                code="invalid_purchase_request_state",
            )

        self.repository.update_status(row, DocumentStatus.APPROVED.value)
        self.status_history.add(
            build_status_change(
                "PURCHASE_REQUEST",
                row.id,
                current_status=DocumentStatus.PENDING_APPROVAL.value,
                target_status=DocumentStatus.APPROVED,
                actor_id=actor_id,
            )
        )
        return row

    def convert_to_purchase_order(
        self,
        request_id: str,
        *,
        supplier_id: str | None,
        actor_id: str | None = None,
    ):
        row = self.repository.get(request_id)
        if row is None:
            raise DomainError("Purchase request was not found.", code="purchase_request_not_found")
        if row.status != DocumentStatus.APPROVED.value:
            raise DomainError(
                "Only approved purchase requests can be converted to purchase orders.",
                code="invalid_purchase_request_state",
            )

        requested_items = [
            {
                "product_id": item.product_id,
                "quantity": item.quantity,
            }
            for item in row.items
        ]
        decision = (
            self.supplier_pricing.resolve_supplier_quotes(supplier_id, requested_items)
            if supplier_id
            else self.supplier_pricing.recommend_supplier(requested_items)
        )
        payload = {
            "supplier_id": decision.supplier_id,
            "purchase_request_id": row.id,
            "items": [
                {
                    "product_id": quote.product_id,
                    "quantity": quote.quantity,
                    "unit_cost": quote.unit_price,
                }
                for quote in decision.quotes
            ],
        }
        return PurchaseOrderRuntimeService(self.session).create(payload, actor_id=actor_id)
