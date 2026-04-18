from datetime import datetime, UTC
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.models.hr import EmployeeModel, EmployeePaymentModel
from app.shared.utils import generate_uuid

class SQLAlchemyHRRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add_employee(self, employee_code: str, full_name: str, department: str | None = None) -> EmployeeModel:
        row = EmployeeModel(
            id=generate_uuid(),
            employee_code=employee_code,
            full_name=full_name,
            department=department,
            is_active=True
        )
        self.session.add(row)
        return row

    def get_employee(self, employee_id: str) -> EmployeeModel | None:
        stmt = select(EmployeeModel).where(EmployeeModel.id == employee_id)
        return self.session.execute(stmt).scalar_one_or_none()

    def list_employees(self):
        stmt = select(EmployeeModel).order_by(EmployeeModel.full_name)
        return self.session.execute(stmt).scalars().all()

    def add_payment(self, employee_id: str, amount: float, payment_type: str, payment_date: datetime | None = None) -> EmployeePaymentModel:
        row = EmployeePaymentModel(
            id=generate_uuid(),
            employee_id=employee_id,
            amount=amount,
            payment_type=payment_type,
            payment_date=payment_date or datetime.now(UTC)
        )
        self.session.add(row)
        return row
