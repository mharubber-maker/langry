from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.db.models.warehouses import WarehouseModel
from app.modules.master_data_runtime import MasterDataRuntimeService, serialize_model
from app.modules.warehouses.api.schemas import WarehousePayload
from app.modules.warehouses.application.services import WarehouseBlueprintService

router = APIRouter(prefix="/warehouses", tags=["warehouses"])


@router.get("/blueprint")
def get_warehouse_blueprint(
    _: object = Depends(require_permission("master_data:read")),
) -> dict:
    return success_response(WarehouseBlueprintService().blueprint(), "warehouse blueprint")


@router.get("/")
def list_warehouses(
    _: object = Depends(require_permission("master_data:read")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, WarehouseModel)
    rows = [
        serialize_model(row, ["id", "branch_id", "code", "name", "warehouse_type", "is_active"])
        for row in service.list_all()
    ]
    return success_response(rows, "warehouses")


@router.post("/")
def create_warehouse(
    payload: WarehousePayload,
    _: object = Depends(require_permission("master_data:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, WarehouseModel)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        serialize_model(row, ["id", "branch_id", "code", "name", "warehouse_type", "is_active"]),
        "warehouse created",
    )
