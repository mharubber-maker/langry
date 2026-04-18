from fastapi import APIRouter, Depends
from typing import List

from app.modules.hr.api import schemas

router = APIRouter(prefix="/hr", tags=["HR"])


@router.get("/employees", response_model=List[schemas.Employee])
def list_employees():
    return []


@router.post("/employees", response_model=schemas.Employee)
def create_employee(employee: schemas.EmployeeCreate):
    pass


@router.get("/payments", response_model=List[schemas.EmployeePayment])
def list_payments():
    return []


@router.post("/payments", response_model=schemas.EmployeePayment)
def create_payment(payment: schemas.EmployeePaymentCreate):
    pass
