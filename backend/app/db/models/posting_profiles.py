from sqlalchemy import BigInteger, Boolean, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.models.base import Base, TimestampedModel


class DocumentAccountingProfileModel(Base, TimestampedModel):
    __tablename__ = "document_accounting_profiles"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    document_type: Mapped[str] = mapped_column(String(50), nullable=False)
    event_code: Mapped[str] = mapped_column(String(50), nullable=False)
    debit_account_id: Mapped[str] = mapped_column(String(36), ForeignKey("accounts.id"), nullable=False)
    credit_account_id: Mapped[str] = mapped_column(String(36), ForeignKey("accounts.id"), nullable=False)
    cost_center_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    posting_key: Mapped[str] = mapped_column(String(100), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index(
            "ix_document_accounting_profiles_lookup",
            "document_type",
            "event_code",
            "is_active",
        ),
    )
