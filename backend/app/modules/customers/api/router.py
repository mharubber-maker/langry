from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.db.models.customers import CustomerModel
from app.modules.customers.api.schemas import CustomerPayload
from app.modules.customers.application.services import CustomerPolicyService
from app.modules.master_data_runtime import MasterDataRuntimeService, serialize_model

router = APIRouter(prefix="/customers", tags=["customers"])


@router.get("/onboarding-checklist")
def get_customer_onboarding_checklist(
    _: object = Depends(require_permission("master_data:read")),
) -> dict:
    return success_response(
        CustomerPolicyService().onboarding_checklist(),
        "customer onboarding checklist",
    )


@router.get("/")
def list_customers(
    _: object = Depends(require_permission("master_data:read")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, CustomerModel)
    rows = [
        serialize_model(row, ["id", "code", "name", "phone", "email", "is_active"])
        for row in service.list_all()
    ]
    return success_response(rows, "customers")


@router.post("/")
def create_customer(
    payload: CustomerPayload,
    _: object = Depends(require_permission("master_data:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, CustomerModel)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        serialize_model(row, ["id", "code", "name", "phone", "email", "is_active"]),
        "customer created",
    )
