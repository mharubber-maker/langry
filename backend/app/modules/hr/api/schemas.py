from datetime import datetime
from pydantic import BaseModel, ConfigDict
from typing import Optional, List


class EmployeeBase(BaseModel):
    employee_code: str
    full_name: str
    department: Optional[str] = None
    hire_date: Optional[datetime] = None
    is_active: bool = True


class EmployeeCreate(EmployeeBase):
    pass


class Employee(EmployeeBase):
    id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class EmployeePaymentBase(BaseModel):
    employee_id: str
    brand_id: Optional[str] = None
    treasury_txn_id: Optional[str] = None
    payment_date: datetime
    amount: float
    payment_type: str
    notes: Optional[str] = None


class EmployeePaymentCreate(EmployeePaymentBase):
    pass


class EmployeePayment(EmployeePaymentBase):
    id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
