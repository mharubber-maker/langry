from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, Float, ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.models.base import Base, TimestampedModel


class CostCenterModel(Base, TimestampedModel):
    __tablename__ = "cost_centers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    code: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    parent_cost_center_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("cost_centers.id"),
        nullable=True,
    )
    cost_center_type: Mapped[str] = mapped_column(String(30), nullable=False, default="PRODUCTION")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index("ix_cost_centers_type_active", "cost_center_type", "is_active"),
    )


class CostElementModel(Base, TimestampedModel):
    __tablename__ = "cost_elements"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    code: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    element_type: Mapped[str] = mapped_column(String(30), nullable=False, default="MATERIAL")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index("ix_cost_elements_type_active", "element_type", "is_active"),
    )


class ProductionCostModel(Base, TimestampedModel):
    __tablename__ = "production_costs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    production_order_id: Mapped[str] = mapped_column(String(36), ForeignKey("production_orders.id"), nullable=False)
    cost_center_id: Mapped[str] = mapped_column(String(36), ForeignKey("cost_centers.id"), nullable=False)
    cost_element_id: Mapped[str] = mapped_column(String(36), ForeignKey("cost_elements.id"), nullable=False)
    journal_entry_line_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("journal_entry_lines.id"),
        nullable=True,
    )
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    cost_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    __table_args__ = (
        Index("ix_production_costs_order_date", "production_order_id", "cost_date"),
    )


class ProductCostSnapshotModel(Base, TimestampedModel):
    __tablename__ = "product_cost_snapshots"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    production_order_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("production_orders.id"),
        nullable=True,
    )
    snapshot_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    quantity_basis: Mapped[float] = mapped_column(Float, nullable=False)
    material_cost: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    labor_cost: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    overhead_cost: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    waste_cost: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    total_cost: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    cost_per_unit: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    costing_method: Mapped[str] = mapped_column(String(30), nullable=False, default="ACTUAL")
    version_no: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    __table_args__ = (
        Index("ix_product_cost_snapshots_product_date", "product_id", "snapshot_date"),
    )
