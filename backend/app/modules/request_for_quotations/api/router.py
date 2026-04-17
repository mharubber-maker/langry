from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.request_for_quotations.application.runtime import RequestForQuotationRuntimeService
from app.modules.request_for_quotations.application.services import RequestForQuotationWorkflowService
from app.modules.supplier_quotations.application.runtime import SupplierQuotationRuntimeService

router = APIRouter(prefix="/rfqs", tags=["rfqs"])


@router.get("/workflow")
def get_rfq_workflow() -> dict:
    return success_response(RequestForQuotationWorkflowService().checklist(), "rfq workflow")


@router.get("/")
def list_rfqs(
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    service = RequestForQuotationRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "purchase_request_id": row.purchase_request_id,
            "rfq_no": row.rfq_no,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "rfqs")


@router.post("/{rfq_id}/issue")
def issue_rfq(
    rfq_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = RequestForQuotationRuntimeService(session)
    row = service.issue(rfq_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "rfq_no": row.rfq_no,
            "status": row.status,
        },
        "rfq issued",
    )


@router.get("/{rfq_id}/comparison")
def get_rfq_comparison(
    rfq_id: str,
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    rows = SupplierQuotationRuntimeService(session).comparison_matrix(rfq_id)
    return success_response(
        [
            {
                "quotation_id": row.quotation_id,
                "supplier_id": row.supplier_id,
                "total_amount": row.total_amount,
                "max_lead_time_days": row.max_lead_time_days,
                "price_score": row.price_score,
                "lead_time_score": row.lead_time_score,
                "total_score": row.total_score,
                "rank": row.rank,
            }
            for row in rows
        ],
        "rfq comparison matrix",
    )
