from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class ProductionReceiptModel(Base, TimestampedModel):
    __tablename__ = "production_receipts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    branch_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("branches.id"), nullable=True)
    production_order_id: Mapped[str] = mapped_column(String(36), ForeignKey("production_orders.id"), nullable=False)
    warehouse_id: Mapped[str] = mapped_column(String(36), ForeignKey("warehouses.id"), nullable=False)
    receipt_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    receipt_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["ProductionReceiptItemModel"]] = relationship(
        back_populates="production_receipt",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_production_receipts_branch_status", "branch_id", "status"),
    )


class ProductionReceiptItemModel(Base):
    __tablename__ = "production_receipt_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    production_receipt_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("production_receipts.id"),
        nullable=False,
    )
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity_received: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    production_receipt: Mapped[ProductionReceiptModel] = relationship(back_populates="items")
