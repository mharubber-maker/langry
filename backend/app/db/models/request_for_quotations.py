from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class RequestForQuotationModel(Base, TimestampedModel):
    __tablename__ = "request_for_quotations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    purchase_request_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("purchase_requests.id"),
        nullable=False,
    )
    rfq_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    issue_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["RequestForQuotationItemModel"]] = relationship(
        back_populates="rfq",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_request_for_quotations_request_status", "purchase_request_id", "status"),
    )


class RequestForQuotationItemModel(Base):
    __tablename__ = "request_for_quotation_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    rfq_id: Mapped[str] = mapped_column(String(36), ForeignKey("request_for_quotations.id"), nullable=False)
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    rfq: Mapped[RequestForQuotationModel] = relationship(back_populates="items")
