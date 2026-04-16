from fastapi import APIRouter

from app.api.response import success_response
from app.modules.bills_of_materials.application.services import BillOfMaterialWorkflowService

router = APIRouter(prefix="/bills-of-materials", tags=["bills-of-materials"])


@router.get("/workflow")
def get_bom_workflow() -> dict:
    return success_response(BillOfMaterialWorkflowService().checklist(), "bom workflow")
