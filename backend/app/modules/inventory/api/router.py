from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.modules.inventory.application.services import InventoryBlueprintService

router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.get("/transaction-types")
def list_transaction_types(
    _: object = Depends(require_permission("inventory:read")),
) -> dict:
    service = InventoryBlueprintService()
    rows = [
        {
            "code": item.code,
            "name": item.name,
            "direction": item.direction.value,
            "affects_cost": item.affects_cost,
        }
        for item in service.transaction_types()
    ]
    return success_response(rows, "inventory transaction types")
