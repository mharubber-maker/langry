from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.db.models.branches import BranchModel
from app.modules.branches.application.services import BranchCatalogService
from app.modules.branches.api.schemas import BranchPayload
from app.modules.master_data_runtime import MasterDataRuntimeService, serialize_model

router = APIRouter(prefix="/branches", tags=["branches"])


@router.get("/blueprint")
def get_branch_blueprint(
    _: object = Depends(require_permission("master_data:read")),
) -> dict:
    service = BranchCatalogService()
    return success_response(service.blueprint(), "branch blueprint")


@router.get("/")
def list_branches(
    _: object = Depends(require_permission("master_data:read")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, BranchModel)
    rows = [
        serialize_model(
            row,
            ["id", "company_id", "code", "name", "branch_type", "phone", "address", "is_active"],
        )
        for row in service.list_all()
    ]
    return success_response(rows, "branches")


@router.post("/")
def create_branch(
    payload: BranchPayload,
    _: object = Depends(require_permission("master_data:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, BranchModel)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        serialize_model(row, ["id", "company_id", "code", "name", "branch_type", "is_active"]),
        "branch created",
    )
