from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.models.purchase_requests import PurchaseRequestItemModel, PurchaseRequestModel
from app.db.models.purchase_orders import PurchaseOrderItemModel, PurchaseOrderModel
from app.db.models.purchase_receipts import PurchaseReceiptItemModel, PurchaseReceiptModel
from app.db.models.sales_invoices import SalesInvoiceItemModel, SalesInvoiceModel
from app.db.models.sales_orders import SalesOrderItemModel, SalesOrderModel
from app.modules.purchase_requests.domain.entities import PurchaseRequest
from app.modules.purchase_orders.domain.entities import PurchaseOrder
from app.modules.purchase_receipts.domain.entities import PurchaseReceipt
from app.modules.sales_invoices.domain.entities import SalesInvoice
from app.modules.sales_orders.domain.entities import SalesOrder
from app.shared.utils import generate_uuid


class SQLAlchemyPurchaseRequestRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, request: PurchaseRequest, request_no: str) -> PurchaseRequestModel:
        row = PurchaseRequestModel(
            id=generate_uuid(),
            requester_id=request.requester_id,
            request_no=request_no,
            status=request.status.value,
            request_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in request.items:
            self.session.add(
                PurchaseRequestItemModel(
                    id=generate_uuid(),
                    purchase_request_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                )
            )

        self.session.flush()
        return row

    def get(self, request_id: str) -> PurchaseRequestModel | None:
        stmt = (
            select(PurchaseRequestModel)
            .options(selectinload(PurchaseRequestModel.items))
            .where(PurchaseRequestModel.id == request_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[PurchaseRequestModel]:
        stmt = select(PurchaseRequestModel).options(selectinload(PurchaseRequestModel.items)).order_by(
            PurchaseRequestModel.request_date.desc(),
            PurchaseRequestModel.request_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, request: PurchaseRequestModel, status: str) -> PurchaseRequestModel:
        request.status = status
        return request


class SQLAlchemySalesOrderRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, order: SalesOrder, order_no: str) -> SalesOrderModel:
        row = SalesOrderModel(
            id=generate_uuid(),
            customer_id=order.customer_id,
            order_no=order_no,
            status=order.status.value,
            order_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in order.items:
            self.session.add(
                SalesOrderItemModel(
                    id=generate_uuid(),
                    sales_order_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                )
            )

        self.session.flush()
        return row

    def get(self, order_id: str) -> SalesOrderModel | None:
        stmt = (
            select(SalesOrderModel)
            .options(selectinload(SalesOrderModel.items))
            .where(SalesOrderModel.id == order_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[SalesOrderModel]:
        stmt = select(SalesOrderModel).options(selectinload(SalesOrderModel.items)).order_by(
            SalesOrderModel.order_date.desc(),
            SalesOrderModel.order_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, order: SalesOrderModel, status: str) -> SalesOrderModel:
        order.status = status
        return order


class SQLAlchemyPurchaseOrderRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(
        self,
        order: PurchaseOrder,
        order_no: str,
        purchase_request_id: str | None = None,
        supplier_quotation_id: str | None = None,
    ) -> PurchaseOrderModel:
        row = PurchaseOrderModel(
            id=generate_uuid(),
            supplier_id=order.supplier_id,
            purchase_request_id=purchase_request_id,
            supplier_quotation_id=supplier_quotation_id,
            order_no=order_no,
            status=order.status.value,
            order_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in order.items:
            self.session.add(
                PurchaseOrderItemModel(
                    id=generate_uuid(),
                    purchase_order_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    unit_cost=item.unit_cost,
                )
            )

        self.session.flush()
        return row

    def get(self, order_id: str) -> PurchaseOrderModel | None:
        stmt = (
            select(PurchaseOrderModel)
            .options(selectinload(PurchaseOrderModel.items))
            .where(PurchaseOrderModel.id == order_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[PurchaseOrderModel]:
        stmt = select(PurchaseOrderModel).options(selectinload(PurchaseOrderModel.items)).order_by(
            PurchaseOrderModel.order_date.desc(),
            PurchaseOrderModel.order_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, order: PurchaseOrderModel, status: str) -> PurchaseOrderModel:
        order.status = status
        return order


class SQLAlchemyPurchaseReceiptRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, receipt: PurchaseReceipt, receipt_no: str) -> PurchaseReceiptModel:
        row = PurchaseReceiptModel(
            id=generate_uuid(),
            purchase_order_id=receipt.purchase_order_id,
            warehouse_id=receipt.warehouse_id,
            supplier_id=receipt.supplier_id,
            receipt_no=receipt_no,
            status=receipt.status.value,
            receipt_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in receipt.items:
            self.session.add(
                PurchaseReceiptItemModel(
                    id=generate_uuid(),
                    purchase_receipt_id=row.id,
                    product_id=item.product_id,
                    quantity_received=item.quantity_received,
                    unit_cost=item.unit_cost,
                )
            )

        self.session.flush()
        return row

    def get(self, receipt_id: str) -> PurchaseReceiptModel | None:
        stmt = (
            select(PurchaseReceiptModel)
            .options(selectinload(PurchaseReceiptModel.items))
            .where(PurchaseReceiptModel.id == receipt_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[PurchaseReceiptModel]:
        stmt = select(PurchaseReceiptModel).options(selectinload(PurchaseReceiptModel.items)).order_by(
            PurchaseReceiptModel.receipt_date.desc(),
            PurchaseReceiptModel.receipt_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, receipt: PurchaseReceiptModel, status: str) -> PurchaseReceiptModel:
        receipt.status = status
        return receipt


class SQLAlchemySalesInvoiceRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, invoice: SalesInvoice, invoice_no: str) -> SalesInvoiceModel:
        row = SalesInvoiceModel(
            id=generate_uuid(),
            customer_id=invoice.customer_id,
            sales_order_id=invoice.sales_order_id,
            invoice_no=invoice_no,
            status=invoice.status.value,
            invoice_date=datetime.now(UTC),
            payment_method=invoice.payment_method,
            transfer_image_url=invoice.transfer_image_url,
        )
        self.session.add(row)
        self.session.flush()

        for item in invoice.items:
            self.session.add(
                SalesInvoiceItemModel(
                    id=generate_uuid(),
                    sales_invoice_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    design_image_url=item.design_image_url,
                )
            )

        self.session.flush()
        return row

    def get(self, invoice_id: str) -> SalesInvoiceModel | None:
        stmt = (
            select(SalesInvoiceModel)
            .options(selectinload(SalesInvoiceModel.items))
            .where(SalesInvoiceModel.id == invoice_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[SalesInvoiceModel]:
        stmt = select(SalesInvoiceModel).options(selectinload(SalesInvoiceModel.items)).order_by(
            SalesInvoiceModel.invoice_date.desc(),
            SalesInvoiceModel.invoice_no.desc(),
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, invoice: SalesInvoiceModel, status: str) -> SalesInvoiceModel:
        invoice.status = status
        return invoice
