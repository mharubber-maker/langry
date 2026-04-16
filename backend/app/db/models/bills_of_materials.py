from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class BillOfMaterialModel(Base, TimestampedModel):
    __tablename__ = "bills_of_materials"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    version_no: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    base_quantity: Mapped[float] = mapped_column(Float, nullable=False, default=1)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    effective_from: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    effective_to: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    items: Mapped[list["BillOfMaterialItemModel"]] = relationship(
        back_populates="bill_of_material",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_bills_of_materials_product_active", "product_id", "is_active"),
    )


class BillOfMaterialItemModel(Base):
    __tablename__ = "bill_of_material_items"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    bill_of_material_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("bills_of_materials.id"),
        nullable=False,
    )
    component_product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    scrap_factor: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    bill_of_material: Mapped[BillOfMaterialModel] = relationship(back_populates="items")
