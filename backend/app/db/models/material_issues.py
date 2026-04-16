from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class MaterialIssueModel(Base, TimestampedModel):
    __tablename__ = "material_issues"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    branch_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("branches.id"), nullable=True)
    production_order_id: Mapped[str] = mapped_column(String(36), ForeignKey("production_orders.id"), nullable=False)
    warehouse_id: Mapped[str] = mapped_column(String(36), ForeignKey("warehouses.id"), nullable=False)
    issue_no: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="DRAFT")
    issue_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["MaterialIssueItemModel"]] = relationship(
        back_populates="material_issue",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_material_issues_branch_status", "branch_id", "status"),
    )


class MaterialIssueItemModel(Base):
    __tablename__ = "material_issue_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    material_issue_id: Mapped[str] = mapped_column(String(36), ForeignKey("material_issues.id"), nullable=False)
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity_issued: Mapped[float] = mapped_column(Float, nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    material_issue: Mapped[MaterialIssueModel] = relationship(back_populates="items")
