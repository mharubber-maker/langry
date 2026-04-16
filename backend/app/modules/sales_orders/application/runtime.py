from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemySalesOrderRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.sales_invoices.application.runtime import SalesInvoiceRuntimeService
from app.modules.sales_orders.domain.entities import SalesOrder, SalesOrderItem
from app.shared.enums.document_status import DocumentStatus


class SalesOrderRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemySalesOrderRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)

    def create(self, payload: dict):
        order = SalesOrder(customer_id=payload["customer_id"])
        for item in payload["items"]:
            order.add_item(SalesOrderItem(**item))

        row = self.repository.add(order, order_no=generate_document_code("SO"))
        self.status_history.add(build_initial_status_change("SALES_ORDER", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def approve(self, order_id: str, actor_id: str | None = None):
        row = self.repository.get(order_id)
        if row is None:
            raise DomainError("Sales order was not found.", code="sales_order_not_found")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft sales orders can be approved.", code="invalid_sales_order_state")
        if not row.items:
            raise DomainError("Sales order cannot be approved without items.", code="empty_sales_order")

        self.repository.update_status(row, DocumentStatus.APPROVED.value)
        self.status_history.add(
            build_status_change(
                "SALES_ORDER",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.APPROVED,
                actor_id=actor_id,
            )
        )
        return row

    def convert_to_invoice(self, order_id: str, actor_id: str | None = None):
        row = self.repository.get(order_id)
        if row is None:
            raise DomainError("Sales order was not found.", code="sales_order_not_found")
        if row.status not in {DocumentStatus.APPROVED.value, DocumentStatus.POSTED.value}:
            raise DomainError(
                "Only approved sales orders can be converted to invoices.",
                code="invalid_sales_order_state",
            )

        payload = {
            "customer_id": row.customer_id,
            "sales_order_id": row.id,
            "items": [
                {
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "unit_price": item.unit_price,
                }
                for item in row.items
            ],
        }
        return SalesInvoiceRuntimeService(self.session).create(payload)
