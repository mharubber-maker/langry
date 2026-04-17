from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.purchase_orders.api.schemas import PurchaseOrderPayload
from app.modules.purchase_orders.application.services import PurchaseOrderWorkflowService
from app.modules.purchase_orders.application.runtime import PurchaseOrderRuntimeService

router = APIRouter(prefix="/purchase-orders", tags=["purchase-orders"])


@router.get("/workflow")
def get_purchase_order_workflow() -> dict:
    return success_response(PurchaseOrderWorkflowService().checklist(), "purchase order workflow")


@router.get("/")
def list_purchase_orders(
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseOrderRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "supplier_id": row.supplier_id,
            "supplier_quotation_id": row.supplier_quotation_id,
            "order_no": row.order_no,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "purchase orders")


@router.post("/")
def create_purchase_order(
    payload: PurchaseOrderPayload,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseOrderRuntimeService(session)
    row = service.create(payload.model_dump(), actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "supplier_id": row.supplier_id,
            "supplier_quotation_id": row.supplier_quotation_id,
            "order_no": row.order_no,
            "status": row.status,
        },
        "purchase order created",
    )


@router.post("/{order_id}/approve")
def approve_purchase_order(
    order_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseOrderRuntimeService(session)
    row = service.approve(order_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "order_no": row.order_no,
            "supplier_quotation_id": row.supplier_quotation_id,
            "status": row.status,
        },
        "purchase order approved",
    )
