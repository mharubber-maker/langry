from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class SupplierQuotationModel(Base, TimestampedModel):
    __tablename__ = "supplier_quotations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    rfq_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("request_for_quotations.id"),
        nullable=False,
    )
    supplier_id: Mapped[str] = mapped_column(String(36), ForeignKey("suppliers.id"), nullable=False)
    quotation_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="EGP")
    quoted_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["SupplierQuotationItemModel"]] = relationship(
        back_populates="quotation",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_supplier_quotations_rfq_supplier_status", "rfq_id", "supplier_id", "status"),
    )


class SupplierQuotationItemModel(Base):
    __tablename__ = "supplier_quotation_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    supplier_quotation_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("supplier_quotations.id"),
        nullable=False,
    )
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    unit_price: Mapped[float] = mapped_column(Float, nullable=False)
    lead_time_days: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    quotation: Mapped[SupplierQuotationModel] = relationship(back_populates="items")


class SupplierQuotationNegotiationRoundModel(Base, TimestampedModel):
    __tablename__ = "supplier_quotation_negotiation_rounds"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    supplier_quotation_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("supplier_quotations.id"),
        nullable=False,
    )
    round_no: Mapped[int] = mapped_column(Integer, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    negotiated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    negotiated_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["SupplierQuotationNegotiationRoundItemModel"]] = relationship(
        back_populates="round",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index(
            "ix_supplier_quotation_negotiation_rounds_quote_round",
            "supplier_quotation_id",
            "round_no",
            unique=True,
        ),
    )


class SupplierQuotationNegotiationRoundItemModel(Base):
    __tablename__ = "supplier_quotation_negotiation_round_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    negotiation_round_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("supplier_quotation_negotiation_rounds.id"),
        nullable=False,
    )
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    unit_price: Mapped[float] = mapped_column(Float, nullable=False)
    lead_time_days: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    round: Mapped[SupplierQuotationNegotiationRoundModel] = relationship(back_populates="items")


class SupplierQuotationAwardModel(Base, TimestampedModel):
    __tablename__ = "supplier_quotation_awards"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    rfq_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("request_for_quotations.id"),
        nullable=False,
    )
    supplier_quotation_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("supplier_quotations.id"),
        nullable=False,
    )
    price_score: Mapped[float] = mapped_column(Float, nullable=False)
    lead_time_score: Mapped[float] = mapped_column(Float, nullable=False)
    total_score: Mapped[float] = mapped_column(Float, nullable=False)
    award_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    awarded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    awarded_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index("ix_supplier_quotation_awards_rfq", "rfq_id", unique=True),
        Index("ix_supplier_quotation_awards_quotation", "supplier_quotation_id", unique=True),
    )
