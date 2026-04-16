from fastapi import APIRouter

from app.api.response import success_response
from app.modules.qc.application.services import QcWorkflowService

router = APIRouter(prefix="/qc", tags=["qc"])


@router.get("/workflow")
def get_qc_workflow() -> dict:
    return success_response(QcWorkflowService().checklist(), "qc workflow")
