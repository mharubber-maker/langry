from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.models.base import Base, TimestampedModel


class DocumentNumberSeriesModel(Base, TimestampedModel):
    __tablename__ = "document_number_series"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    brand_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)
    branch_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)
    document_type: Mapped[str] = mapped_column(String(50), nullable=False)
    series_code: Mapped[str] = mapped_column(String(50), nullable=False)
    prefix: Mapped[str | None] = mapped_column(String(30), nullable=True)
    suffix: Mapped[str | None] = mapped_column(String(30), nullable=True)
    padding_length: Mapped[int] = mapped_column(Integer, nullable=False, default=6)
    next_number: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)
    reset_policy: Mapped[str] = mapped_column(String(20), nullable=False, default="YEARLY")
    fiscal_year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    deleted_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    delete_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index(
            "ix_document_number_series_lookup",
            "brand_id",
            "branch_id",
            "document_type",
            "is_active",
        ),
    )


class DocumentStatusHistoryModel(Base, TimestampedModel):
    __tablename__ = "document_status_history"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    brand_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    document_type: Mapped[str] = mapped_column(String(50), nullable=False)
    document_id: Mapped[str] = mapped_column(String(36), nullable=False)
    old_status: Mapped[str | None] = mapped_column(String(30), nullable=True)
    new_status: Mapped[str] = mapped_column(String(30), nullable=False)
    change_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    changed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    changed_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    created_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    deleted_by: Mapped[str | None] = mapped_column(String(36), nullable=True)
    delete_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index(
            "ix_document_status_history_doc",
            "document_type",
            "document_id",
            "changed_at",
        ),
        Index("ix_document_status_history_brand", "brand_id", "changed_at"),
    )
