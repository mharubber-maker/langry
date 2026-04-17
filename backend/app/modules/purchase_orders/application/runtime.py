from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemyPurchaseOrderRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.purchase_orders.domain.entities import PurchaseOrder, PurchaseOrderItem
from app.shared.enums.document_status import DocumentStatus


class PurchaseOrderRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyPurchaseOrderRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)

    def create(self, payload: dict, actor_id: str | None = None):
        order = PurchaseOrder(supplier_id=payload["supplier_id"])
        for item in payload["items"]:
            order.add_item(PurchaseOrderItem(**item))

        row = self.repository.add(
            order,
            order_no=generate_document_code("PO"),
            purchase_request_id=payload.get("purchase_request_id"),
            supplier_quotation_id=payload.get("supplier_quotation_id"),
        )
        self.status_history.add(build_initial_status_change("PURCHASE_ORDER", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def approve(self, order_id: str, actor_id: str | None = None):
        row = self.repository.get(order_id)
        if row is None:
            raise DomainError("Purchase order was not found.", code="purchase_order_not_found")
        if not row.items:
            raise DomainError("Purchase order cannot be approved without items.", code="empty_purchase_order")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft purchase orders can be approved.", code="invalid_purchase_order_state")

        self.repository.update_status(row, DocumentStatus.APPROVED.value)
        self.status_history.add(
            build_status_change(
                "PURCHASE_ORDER",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.APPROVED,
                actor_id=actor_id,
            )
        )
        return row
