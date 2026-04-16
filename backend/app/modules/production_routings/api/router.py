from fastapi import APIRouter

from app.api.response import success_response
from app.modules.production_routings.application.services import ProductionRoutingWorkflowService

router = APIRouter(prefix="/production-routings", tags=["production-routings"])


@router.get("/workflow")
def get_routing_workflow() -> dict:
    return success_response(
        ProductionRoutingWorkflowService().checklist(),
        "production routing workflow",
    )
