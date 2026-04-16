from app.core.exceptions import DomainError
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.db.repositories.production import (
    SQLAlchemyProductionOrderRepository,
    SQLAlchemyProductionReceiptRepository,
)
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.production_orders.application.runtime import ProductionOrderRuntimeService
from app.modules.production_receipts.domain.entities import (
    ProductionReceipt,
    ProductionReceiptItem,
)
from app.shared.enums.document_status import DocumentStatus
from app.shared.enums.production import ProductionOrderStatus


class ProductionReceiptRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyProductionReceiptRepository(session)
        self.production_orders = SQLAlchemyProductionOrderRepository(session)
        self.order_runtime = ProductionOrderRuntimeService(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)

    def create(self, payload: dict):
        order = self.production_orders.get(payload["production_order_id"])
        if order is None:
            raise DomainError("Production order was not found.", code="production_order_not_found")
        if order.status not in {
            ProductionOrderStatus.RELEASED.value,
            ProductionOrderStatus.IN_PROGRESS.value,
        }:
            raise DomainError(
                "Production receipts require a released production order.",
                code="invalid_production_order_state",
            )

        receipt = ProductionReceipt(
            production_order_id=payload["production_order_id"],
            warehouse_id=payload["warehouse_id"],
        )
        for item in payload["items"]:
            receipt.add_item(ProductionReceiptItem(**item))

        row = self.repository.add(receipt, receipt_no=generate_document_code("GRN"))
        self.status_history.add(build_initial_status_change("PRODUCTION_RECEIPT", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def post(self, receipt_id: str, actor_id: str | None = None):
        row = self.repository.get(receipt_id)
        if row is None:
            raise DomainError("Production receipt was not found.", code="production_receipt_not_found")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError(
                "Only draft production receipts can be posted.",
                code="invalid_production_receipt_state",
            )
        if not row.items:
            raise DomainError(
                "Production receipt cannot be posted without items.",
                code="empty_production_receipt",
            )

        total_received = sum(item.quantity_received for item in row.items)
        order = self.order_runtime.register_receipt(row.production_order_id, total_received)
        self.repository.update_status(row, DocumentStatus.POSTED.value)
        self.status_history.add(
            build_status_change(
                "PRODUCTION_RECEIPT",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.POSTED,
                actor_id=actor_id,
            )
        )
        return row, order
