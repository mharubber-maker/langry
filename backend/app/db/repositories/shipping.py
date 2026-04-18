from datetime import datetime, UTC
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.models.shipping import ShippingOrderModel
from app.shared.utils import generate_uuid

class SQLAlchemyShippingRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, shipping_no: str, customer_id: str, sales_invoice_id: str | None = None, shipping_date: datetime | None = None) -> ShippingOrderModel:
        row = ShippingOrderModel(
            id=generate_uuid(),
            shipping_no=shipping_no,
            customer_id=customer_id,
            sales_invoice_id=sales_invoice_id,
            shipping_date=shipping_date or datetime.now(UTC),
            shipping_status="PENDING",
            shipping_cost=0.0
        )
        self.session.add(row)
        return row

    def get(self, shipping_id: str) -> ShippingOrderModel | None:
        stmt = select(ShippingOrderModel).where(ShippingOrderModel.id == shipping_id)
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self):
        stmt = select(ShippingOrderModel).order_by(ShippingOrderModel.shipping_date.desc())
        return self.session.execute(stmt).scalars().all()
