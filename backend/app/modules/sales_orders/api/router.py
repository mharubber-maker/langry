from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.sales_orders.api.schemas import SalesOrderPayload
from app.modules.sales_orders.application.services import SalesOrderWorkflowService
from app.modules.sales_orders.application.runtime import SalesOrderRuntimeService

router = APIRouter(prefix="/sales-orders", tags=["sales-orders"])


@router.get("/workflow")
def get_sales_order_workflow() -> dict:
    return success_response(SalesOrderWorkflowService().checklist(), "sales order workflow")


@router.get("/")
def list_sales_orders(
    _: UserContext = Depends(require_permission("sales:read")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesOrderRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "order_no": row.order_no,
            "customer_id": row.customer_id,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "sales orders")


@router.post("/")
def create_sales_order(
    payload: SalesOrderPayload,
    _: UserContext = Depends(require_permission("sales:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesOrderRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "order_no": row.order_no,
            "status": row.status,
        },
        "sales order created",
    )


@router.post("/{order_id}/approve")
def approve_sales_order(
    order_id: str,
    user: UserContext = Depends(require_permission("sales:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesOrderRuntimeService(session)
    row = service.approve(order_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "order_no": row.order_no,
            "status": row.status,
        },
        "sales order approved",
    )


@router.post("/{order_id}/convert-to-invoice")
def convert_sales_order_to_invoice(
    order_id: str,
    user: UserContext = Depends(require_permission("sales:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesOrderRuntimeService(session)
    invoice = service.convert_to_invoice(order_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": invoice.id,
            "sales_order_id": invoice.sales_order_id,
            "invoice_no": invoice.invoice_no,
            "status": invoice.status,
        },
        "sales invoice created from order",
    )
