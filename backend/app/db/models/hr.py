from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, String, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models.base import Base, TimestampedModel


class EmployeeModel(Base, TimestampedModel):
    __tablename__ = "employees"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    employee_code: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    department: Mapped[str | None] = mapped_column(String(100), nullable=True)
    hire_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    payments: Mapped[list["EmployeePaymentModel"]] = relationship(
        back_populates="employee",
        cascade="all, delete-orphan",
    )


class EmployeePaymentModel(Base, TimestampedModel):
    __tablename__ = "employee_payments"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    employee_id: Mapped[str] = mapped_column(String(36), ForeignKey("employees.id"), nullable=False)
    brand_id: Mapped[str | None] = mapped_column(String(36), nullable=True) # ForeignKey("brands.id") if exists
    treasury_txn_id: Mapped[str | None] = mapped_column(String(36), nullable=True) # ForeignKey("treasury_txns.id") if exists
    payment_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    payment_type: Mapped[str] = mapped_column(String(50), nullable=False) # e.g., SALARY, ADVANCE, BONUS
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    employee: Mapped[EmployeeModel] = relationship(back_populates="payments")
