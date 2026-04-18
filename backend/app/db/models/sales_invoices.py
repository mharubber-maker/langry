from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class SalesInvoiceModel(Base, TimestampedModel):
    __tablename__ = "sales_invoices"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    branch_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("branches.id"), nullable=True)
    sales_order_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("sales_orders.id"), nullable=True)
    customer_id: Mapped[str] = mapped_column(String(36), ForeignKey("customers.id"), nullable=False)
    invoice_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    invoice_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    due_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    # حقول جديدة للدفع وصورة التحويل
    payment_method: Mapped[str | None] = mapped_column(String(50), nullable=True)
    transfer_image_url: Mapped[str | None] = mapped_column(Text, nullable=True)

    items: Mapped[list["SalesInvoiceItemModel"]] = relationship(
        back_populates="sales_invoice",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_sales_invoices_branch_status", "branch_id", "status"),
    )


class SalesInvoiceItemModel(Base):
    __tablename__ = "sales_invoice_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    sales_invoice_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("sales_invoices.id"),
        nullable=False,
    )
    sales_order_item_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("sales_order_items.id"),
        nullable=True,
    )
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    unit_price: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    # حقل جديد لصورة التصميم/الصنف
    design_image_url: Mapped[str | None] = mapped_column(Text, nullable=True)

    sales_invoice: Mapped[SalesInvoiceModel] = relationship(back_populates="items")
