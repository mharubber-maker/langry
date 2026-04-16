from fastapi import APIRouter

from app.api.response import success_response
from app.shared.enums.document_status import DocumentStatus

router = APIRouter(prefix="/document-workflow", tags=["document-workflow"])


@router.get("/statuses")
def list_statuses() -> dict:
    return success_response([status.value for status in DocumentStatus], "document statuses")
