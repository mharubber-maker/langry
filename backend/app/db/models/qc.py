from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.models.base import Base, TimestampedModel


class QcInspectionModel(Base, TimestampedModel):
    __tablename__ = "qc_inspections"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    production_order_id: Mapped[str] = mapped_column(String(36), ForeignKey("production_orders.id"), nullable=False)
    production_receipt_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("production_receipts.id"),
        nullable=True,
    )
    inspection_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    decision: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING")
    accepted_quantity: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    rejected_quantity: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    inspection_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index("ix_qc_inspections_order_decision", "production_order_id", "decision"),
    )
