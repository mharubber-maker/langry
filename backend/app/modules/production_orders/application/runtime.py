from app.core.exceptions import DomainError
from app.db.repositories.production import SQLAlchemyProductionOrderRepository
from app.modules.operational_support import generate_document_code
from app.modules.production_orders.domain.entities import ProductionOrder
from app.shared.enums.production import ProductionOrderStatus


class ProductionOrderRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyProductionOrderRepository(session)

    def create(self, payload: dict):
        order = ProductionOrder(
            product_id=payload["product_id"],
            warehouse_id=payload["warehouse_id"],
            planned_quantity=payload["planned_quantity"],
        )
        return self.repository.add(order, order_no=generate_document_code("MO"))

    def list_all(self):
        return self.repository.list_all()

    def get(self, order_id: str):
        row = self.repository.get(order_id)
        if row is None:
            raise DomainError("Production order was not found.", code="production_order_not_found")
        return row

    def release(self, order_id: str):
        row = self.get(order_id)
        if row.status != ProductionOrderStatus.DRAFT.value:
            raise DomainError("Only draft production orders can be released.", code="invalid_production_order_state")
        if row.planned_quantity <= 0:
            raise DomainError("Production order must have positive planned quantity.", code="invalid_qty")

        self.repository.update_status(row, ProductionOrderStatus.RELEASED.value)
        return row

    def register_receipt(self, order_id: str, quantity: float):
        row = self.get(order_id)
        domain = ProductionOrder(
            product_id=row.product_id,
            warehouse_id=row.warehouse_id,
            planned_quantity=row.planned_quantity,
            status=ProductionOrderStatus(row.status),
            received_quantity=row.received_quantity,
        )
        domain.receive(quantity)
        return self.repository.update_received_quantity(
            row,
            received_quantity=domain.received_quantity,
            status=domain.status.value,
        )
