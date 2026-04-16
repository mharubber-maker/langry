from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.db.models.suppliers import SupplierModel
from app.modules.master_data_runtime import MasterDataRuntimeService, serialize_model
from app.modules.suppliers.api.schemas import SupplierPayload
from app.modules.suppliers.application.services import SupplierPolicyService

router = APIRouter(prefix="/suppliers", tags=["suppliers"])


@router.get("/onboarding-checklist")
def get_supplier_onboarding_checklist() -> dict:
    return success_response(
        SupplierPolicyService().onboarding_checklist(),
        "supplier onboarding checklist",
    )


@router.get("/")
def list_suppliers(
    _: object = Depends(require_permission("master_data:read")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, SupplierModel)
    rows = [
        serialize_model(row, ["id", "code", "name", "phone", "email", "is_active"])
        for row in service.list_all()
    ]
    return success_response(rows, "suppliers")


@router.post("/")
def create_supplier(
    payload: SupplierPayload,
    _: object = Depends(require_permission("master_data:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, SupplierModel)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        serialize_model(row, ["id", "code", "name", "phone", "email", "is_active"]),
        "supplier created",
    )
