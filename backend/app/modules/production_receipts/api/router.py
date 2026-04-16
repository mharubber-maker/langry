from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.production_receipts.api.schemas import ProductionReceiptPayload
from app.modules.production_receipts.application.services import ProductionReceiptWorkflowService
from app.modules.production_receipts.application.runtime import ProductionReceiptRuntimeService

router = APIRouter(prefix="/production-receipts", tags=["production-receipts"])


@router.get("/workflow")
def get_production_receipt_workflow() -> dict:
    return success_response(
        ProductionReceiptWorkflowService().checklist(),
        "production receipt workflow",
    )


@router.get("/")
def list_production_receipts(
    _: UserContext = Depends(require_permission("production:read")),
    session=Depends(get_db_session),
) -> dict:
    service = ProductionReceiptRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "production_order_id": row.production_order_id,
            "warehouse_id": row.warehouse_id,
            "receipt_no": row.receipt_no,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "production receipts")


@router.post("/")
def create_production_receipt(
    payload: ProductionReceiptPayload,
    _: UserContext = Depends(require_permission("production:write")),
    session=Depends(get_db_session),
) -> dict:
    service = ProductionReceiptRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "receipt_no": row.receipt_no,
            "status": row.status,
        },
        "production receipt created",
    )


@router.post("/{receipt_id}/post")
def post_production_receipt(
    receipt_id: str,
    user: UserContext = Depends(require_permission("production:write")),
    session=Depends(get_db_session),
) -> dict:
    service = ProductionReceiptRuntimeService(session)
    row, order = service.post(receipt_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "receipt_no": row.receipt_no,
            "status": row.status,
            "production_order_id": order.id,
            "production_order_status": order.status,
            "received_quantity": order.received_quantity,
        },
        "production receipt posted",
    )
