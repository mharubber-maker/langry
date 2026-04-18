from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.models.bills_of_materials import BillOfMaterialItemModel, BillOfMaterialModel
from app.db.models.material_issues import MaterialIssueItemModel, MaterialIssueModel
from app.db.models.production_orders import ProductionOrderModel
from app.db.models.production_receipts import ProductionReceiptItemModel, ProductionReceiptModel
from app.db.models.production_routings import ProductionRoutingModel, ProductionRoutingStepModel
from app.modules.bills_of_materials.domain.entities import BillOfMaterial
from app.modules.material_issues.domain.entities import MaterialIssue
from app.modules.production_orders.domain.entities import ProductionOrder
from app.modules.production_receipts.domain.entities import ProductionReceipt
from app.modules.production_routings.domain.entities import ProductionRouting
from app.shared.utils import generate_uuid


class SQLAlchemyProductionOrderRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, order: ProductionOrder, order_no: str) -> ProductionOrderModel:
        row = ProductionOrderModel(
            id=generate_uuid(),
            order_no=order_no,
            product_id=order.product_id,
            warehouse_id=order.warehouse_id,
            status=order.status.value,
            planned_quantity=order.planned_quantity,
            received_quantity=order.received_quantity,
            order_date=datetime.now(UTC),
        )
        self.session.add(row)
        return row

    def get(self, order_id: str) -> ProductionOrderModel | None:
        stmt = select(ProductionOrderModel).where(ProductionOrderModel.id == order_id)
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[ProductionOrderModel]:
        stmt = select(ProductionOrderModel).order_by(
            ProductionOrderModel.order_date.desc(),
            ProductionOrderModel.order_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, order: ProductionOrderModel, status: str) -> ProductionOrderModel:
        order.status = status
        return order

    def update_received_quantity(
        self,
        order: ProductionOrderModel,
        received_quantity: float,
        status: str,
    ) -> ProductionOrderModel:
        order.received_quantity = received_quantity
        order.status = status
        return order


class SQLAlchemyMaterialIssueRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, issue: MaterialIssue, issue_no: str) -> MaterialIssueModel:
        row = MaterialIssueModel(
            id=generate_uuid(),
            production_order_id=issue.production_order_id,
            warehouse_id=issue.warehouse_id,
            issue_no=issue_no,
            status=issue.status.value,
            issue_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in issue.items:
            self.session.add(
                MaterialIssueItemModel(
                    id=generate_uuid(),
                    material_issue_id=row.id,
                    product_id=item.product_id,
                    quantity_issued=item.quantity_issued,
                )
            )

        self.session.flush()
        return row

    def get(self, issue_id: str) -> MaterialIssueModel | None:
        stmt = (
            select(MaterialIssueModel)
            .options(selectinload(MaterialIssueModel.items))
            .where(MaterialIssueModel.id == issue_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[MaterialIssueModel]:
        stmt = select(MaterialIssueModel).options(selectinload(MaterialIssueModel.items)).order_by(
            MaterialIssueModel.issue_date.desc(),
            MaterialIssueModel.issue_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, issue: MaterialIssueModel, status: str) -> MaterialIssueModel:
        issue.status = status
        return issue


class SQLAlchemyProductionReceiptRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, receipt: ProductionReceipt, receipt_no: str) -> ProductionReceiptModel:
        row = ProductionReceiptModel(
            id=generate_uuid(),
            production_order_id=receipt.production_order_id,
            warehouse_id=receipt.warehouse_id,
            receipt_no=receipt_no,
            status=receipt.status.value,
            receipt_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in receipt.items:
            self.session.add(
                ProductionReceiptItemModel(
                    id=generate_uuid(),
                    production_receipt_id=row.id,
                    product_id=item.product_id,
                    quantity_received=item.quantity_received,
                )
            )

        self.session.flush()
        return row

    def get(self, receipt_id: str) -> ProductionReceiptModel | None:
        stmt = (
            select(ProductionReceiptModel)
            .options(selectinload(ProductionReceiptModel.items))
            .where(ProductionReceiptModel.id == receipt_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[ProductionReceiptModel]:
        stmt = (
            select(ProductionReceiptModel)
            .options(selectinload(ProductionReceiptModel.items))
            .order_by(
                ProductionReceiptModel.receipt_date.desc(),
                ProductionReceiptModel.receipt_no.desc(),
            )
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, receipt: ProductionReceiptModel, status: str) -> ProductionReceiptModel:
        receipt.status = status
        return receipt


class SQLAlchemyBillOfMaterialRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, bom: BillOfMaterial) -> BillOfMaterialModel:
        row = BillOfMaterialModel(
            id=generate_uuid(),
            product_id=bom.product_id,
            code=bom.code,
            base_quantity=bom.base_quantity,
            is_active=True,
        )
        self.session.add(row)
        self.session.flush()

        for item in bom.items:
            self.session.add(
                BillOfMaterialItemModel(
                    id=generate_uuid(),
                    bill_of_material_id=row.id,
                    component_product_id=item.component_product_id,
                    quantity=item.quantity,
                    scrap_factor=item.scrap_factor,
                )
            )

        return row

    def get_active_for_product(self, product_id: str) -> BillOfMaterialModel | None:
        stmt = (
            select(BillOfMaterialModel)
            .options(selectinload(BillOfMaterialModel.items))
            .where(BillOfMaterialModel.product_id == product_id)
            .where(BillOfMaterialModel.is_active.is_(True))
        )
        return self.session.execute(stmt).scalar_one_or_none()


class SQLAlchemyProductionRoutingRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, routing: ProductionRouting) -> ProductionRoutingModel:
        row = ProductionRoutingModel(
            id=generate_uuid(),
            product_id=routing.product_id,
            code=routing.code,
            is_active=True,
        )
        self.session.add(row)
        self.session.flush()

        for step in routing.steps:
            self.session.add(
                ProductionRoutingStepModel(
                    id=generate_uuid(),
                    production_routing_id=row.id,
                    sequence_no=step.sequence_no,
                    step_code=step.step_code,
                    step_name=step.step_name,
                    setup_minutes=step.setup_minutes,
                    run_minutes=step.run_minutes,
                )
            )

        return row

    def get_active_for_product(self, product_id: str) -> ProductionRoutingModel | None:
        stmt = (
            select(ProductionRoutingModel)
            .options(selectinload(ProductionRoutingModel.steps))
            .where(ProductionRoutingModel.product_id == product_id)
            .where(ProductionRoutingModel.is_active.is_(True))
        )
        return self.session.execute(stmt).scalar_one_or_none()
