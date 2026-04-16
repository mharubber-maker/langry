from fastapi import APIRouter

from app.api.response import success_response
from app.modules.costing.application.services import CostingBlueprintService

router = APIRouter(prefix="/costing", tags=["costing"])


@router.get("/elements")
def get_costing_elements() -> dict:
    return success_response(CostingBlueprintService().cost_elements(), "cost elements")
