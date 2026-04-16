from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.purchase_receipts.api.schemas import PurchaseReceiptPayload
from app.modules.purchase_receipts.application.services import PurchaseReceiptWorkflowService
from app.modules.purchase_receipts.application.runtime import PurchaseReceiptRuntimeService

router = APIRouter(prefix="/purchase-receipts", tags=["purchase-receipts"])


@router.get("/workflow")
def get_purchase_receipt_workflow() -> dict:
    return success_response(
        PurchaseReceiptWorkflowService().checklist(),
        "purchase receipt workflow",
    )


@router.get("/")
def list_purchase_receipts(
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseReceiptRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "purchase_order_id": row.purchase_order_id,
            "warehouse_id": row.warehouse_id,
            "supplier_id": row.supplier_id,
            "receipt_no": row.receipt_no,
            "status": row.status,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "purchase receipts")


@router.post("/")
def create_purchase_receipt(
    payload: PurchaseReceiptPayload,
    _: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseReceiptRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "receipt_no": row.receipt_no,
            "status": row.status,
        },
        "purchase receipt created",
    )


@router.post("/{receipt_id}/post")
def post_purchase_receipt(
    receipt_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = PurchaseReceiptRuntimeService(session)
    row, journal = service.post(receipt_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "receipt_no": row.receipt_no,
            "status": row.status,
            "journal_entry_id": journal.id,
            "journal_entry_no": journal.entry_no,
        },
        "purchase receipt posted",
    )
