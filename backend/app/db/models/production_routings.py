from datetime import datetime

from sqlalchemy import BigInteger, Boolean, DateTime, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class ProductionRoutingModel(Base, TimestampedModel):
    __tablename__ = "production_routings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    product_id: Mapped[str] = mapped_column(String(36), ForeignKey("products.id"), nullable=False)
    code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    version_no: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    effective_from: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    effective_to: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    row_version: Mapped[int] = mapped_column(BigInteger, nullable=False, default=1)

    steps: Mapped[list["ProductionRoutingStepModel"]] = relationship(
        back_populates="routing",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        Index("ix_production_routings_product_active", "product_id", "is_active"),
    )


class ProductionRoutingStepModel(Base):
    __tablename__ = "production_routing_steps"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    production_routing_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("production_routings.id"),
        nullable=False,
    )
    sequence_no: Mapped[int] = mapped_column(Integer, nullable=False)
    step_code: Mapped[str] = mapped_column(String(50), nullable=False)
    step_name: Mapped[str] = mapped_column(String(150), nullable=False)
    work_center_code: Mapped[str | None] = mapped_column(String(50), nullable=True)
    setup_minutes: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    run_minutes: Mapped[float] = mapped_column(Float, nullable=False, default=0)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    routing: Mapped[ProductionRoutingModel] = relationship(back_populates="steps")
