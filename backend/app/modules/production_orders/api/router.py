from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.production_orders.api.schemas import ProductionOrderPayload
from app.modules.production_orders.application.services import ProductionOrderWorkflowService
from app.modules.production_orders.application.runtime import ProductionOrderRuntimeService

router = APIRouter(prefix="/production-orders", tags=["production-orders"])


@router.get("/workflow")
def get_production_order_workflow(
    _: UserContext = Depends(require_permission("production:read")),
) -> dict:
    return success_response(
        ProductionOrderWorkflowService().checklist(),
        "production order workflow",
    )


@router.get("/")
def list_production_orders(
    _: UserContext = Depends(require_permission("production:read")),
    session=Depends(get_db_session),
) -> dict:
    service = ProductionOrderRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "order_no": row.order_no,
            "product_id": row.product_id,
            "warehouse_id": row.warehouse_id,
            "planned_quantity": row.planned_quantity,
            "received_quantity": row.received_quantity,
            "status": row.status,
        }
        for row in service.list_all()
    ]
    return success_response(rows, "production orders")


@router.post("/")
def create_production_order(
    payload: ProductionOrderPayload,
    _: UserContext = Depends(require_permission("production:write")),
    session=Depends(get_db_session),
) -> dict:
    service = ProductionOrderRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "order_no": row.order_no,
            "status": row.status,
        },
        "production order created",
    )


@router.post("/{order_id}/release")
def release_production_order(
    order_id: str,
    _: UserContext = Depends(require_permission("production:write")),
    session=Depends(get_db_session),
) -> dict:
    service = ProductionOrderRuntimeService(session)
    row = service.release(order_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "order_no": row.order_no,
            "status": row.status,
        },
        "production order released",
    )
