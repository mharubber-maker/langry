from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class AccountTypeModel(Base, TimestampedModel):
    __tablename__ = "account_types"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    code: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    normal_balance: Mapped[str] = mapped_column(String(10), nullable=False)


class AccountModel(Base, TimestampedModel):
    __tablename__ = "accounts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    account_type_id: Mapped[str] = mapped_column(String(36), ForeignKey("account_types.id"), nullable=False)
    parent_account_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("accounts.id"),
        nullable=True,
    )
    account_code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    account_name: Mapped[str] = mapped_column(String(150), nullable=False)
    account_name_en: Mapped[str | None] = mapped_column(String(150), nullable=True)
    account_level: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    is_leaf: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    allow_posting: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    currency_code: Mapped[str | None] = mapped_column(String(10), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    account_type: Mapped[AccountTypeModel] = relationship()


class JournalEntryModel(Base, TimestampedModel):
    __tablename__ = "journal_entries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    entry_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    source_type: Mapped[str] = mapped_column(String(50), nullable=False)
    source_id: Mapped[str] = mapped_column(String(36), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    entry_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    reversal_of_entry_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("journal_entries.id"),
        nullable=True,
    )
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    lines: Mapped[list["JournalEntryLineModel"]] = relationship(
        back_populates="journal_entry",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_journal_entries_source", "source_type", "source_id"),
    )


class JournalEntryLineModel(Base):
    __tablename__ = "journal_entry_lines"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    journal_entry_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("journal_entries.id"),
        nullable=False,
    )
    account_id: Mapped[str] = mapped_column(String(36), ForeignKey("accounts.id"), nullable=False)
    cost_center_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    debit: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    credit: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    memo: Mapped[str | None] = mapped_column(Text, nullable=True)

    journal_entry: Mapped[JournalEntryModel] = relationship(back_populates="lines")
    account: Mapped[AccountModel] = relationship()
