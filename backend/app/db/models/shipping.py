from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class ShippingOrderModel(Base, TimestampedModel):
    __tablename__ = "shipping_orders"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    brand_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    sales_invoice_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("sales_invoices.id"), nullable=True)
    customer_id: Mapped[str] = mapped_column(String(36), ForeignKey("customers.id"), nullable=False)
    
    shipping_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    shipping_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    shipping_status: Mapped[str] = mapped_column(String(30), nullable=False, default="PENDING")
    shipping_cost: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)
