from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.purchase_requests.api.schemas import (
    PurchaseRequestPayload,
    PurchaseRequestToOrderPayload,
)
from app.modules.purchase_requests.application.services import PurchaseRequestWorkflowService
from app.modules.purchase_requests.application.runtime import PurchaseRequestRuntimeService
from app.modules.request_for_quotations.application.runtime import RequestForQuotationRuntimeService

router = APIRouter(prefix="/purchase-requests", tags=["purchase-requests"])


@router.get("/workflow")
def get_purchase_request_workflow() -> dict:
    return success_response(
        PurchaseRequestWorkflowService().checklist(),
        "purchase request workflow",
    )


@router.get("/")
def list_purchase_requests(
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseRequestRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "request_no": row.request_no,
            "requester_id": row.requester_id,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "purchase requests")


@router.post("/")
def create_purchase_request(
    payload: PurchaseRequestPayload,
    _: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseRequestRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "request_no": row.request_no,
            "status": row.status,
        },
        "purchase request created",
    )


@router.post("/{request_id}/submit")
def submit_purchase_request(
    request_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseRequestRuntimeService(session)
    row = service.submit(request_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "request_no": row.request_no,
            "status": row.status,
        },
        "purchase request submitted",
    )


@router.post("/{request_id}/approve")
def approve_purchase_request(
    request_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseRequestRuntimeService(session)
    row = service.approve(request_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "request_no": row.request_no,
            "status": row.status,
        },
        "purchase request approved",
    )


@router.post("/{request_id}/convert-to-purchase-order")
def convert_purchase_request_to_order(
    request_id: str,
    payload: PurchaseRequestToOrderPayload,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseRequestRuntimeService(session)
    order = service.convert_to_purchase_order(
        request_id,
        supplier_id=payload.supplier_id,
        actor_id=user.user_id,
    )
    session.commit()
    return success_response(
        {
            "id": order.id,
            "supplier_id": order.supplier_id,
            "purchase_request_id": order.purchase_request_id,
            "order_no": order.order_no,
            "status": order.status,
        },
        "purchase order created from request",
    )


@router.post("/{request_id}/convert-to-rfq")
def convert_purchase_request_to_rfq(
    request_id: str,
    _: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = RequestForQuotationRuntimeService(session)
    row = service.create_from_purchase_request(request_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "purchase_request_id": row.purchase_request_id,
            "rfq_no": row.rfq_no,
            "status": row.status,
        },
        "rfq created from purchase request",
    )
