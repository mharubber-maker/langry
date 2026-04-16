from fastapi import APIRouter

from app.api.response import success_response
from app.modules.accounting.application.services import AccountingPostingService

router = APIRouter(prefix="/accounting", tags=["accounting"])


@router.get("/posting-sequence")
def get_posting_sequence() -> dict:
    return success_response(AccountingPostingService().posting_sequence(), "posting sequence")
