from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class PurchaseRequestModel(Base, TimestampedModel):
    __tablename__ = "purchase_requests"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    branch_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("branches.id"), nullable=True)
    request_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    requester_id: Mapped[str] = mapped_column(String(36), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    request_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["PurchaseRequestItemModel"]] = relationship(
        back_populates="purchase_request",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_purchase_requests_branch_status", "branch_id", "status"),
    )


class PurchaseRequestItemModel(Base):
    __tablename__ = "purchase_request_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    purchase_request_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("purchase_requests.id"),
        nullable=False,
    )
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    purchase_request: Mapped[PurchaseRequestModel] = relationship(back_populates="items")
