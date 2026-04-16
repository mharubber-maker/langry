from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class PurchaseReceiptModel(Base, TimestampedModel):
    __tablename__ = "purchase_receipts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    branch_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("branches.id"), nullable=True)
    purchase_order_id: Mapped[str] = mapped_column(String(36), ForeignKey("purchase_orders.id"), nullable=False)
    warehouse_id: Mapped[str] = mapped_column(String(36), ForeignKey("warehouses.id"), nullable=False)
    supplier_id: Mapped[str] = mapped_column(String(36), ForeignKey("suppliers.id"), nullable=False)
    receipt_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    receipt_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["PurchaseReceiptItemModel"]] = relationship(
        back_populates="purchase_receipt",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_purchase_receipts_branch_status", "branch_id", "status"),
    )


class PurchaseReceiptItemModel(Base):
    __tablename__ = "purchase_receipt_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    purchase_receipt_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("purchase_receipts.id"),
        nullable=False,
    )
    purchase_order_item_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("purchase_order_items.id"),
        nullable=True,
    )
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity_received: Mapped[float] = mapped_column(Float, nullable=False)
    unit_cost: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    purchase_receipt: Mapped[PurchaseReceiptModel] = relationship(back_populates="items")
