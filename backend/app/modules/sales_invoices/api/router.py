from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.sales_invoices.api.schemas import SalesInvoicePayload
from app.modules.sales_invoices.application.services import SalesInvoiceWorkflowService
from app.modules.sales_invoices.application.runtime import SalesInvoiceRuntimeService

router = APIRouter(prefix="/sales-invoices", tags=["sales-invoices"])


@router.get("/workflow")
def get_sales_invoice_workflow() -> dict:
    return success_response(SalesInvoiceWorkflowService().checklist(), "sales invoice workflow")


@router.get("/")
def list_sales_invoices(
    _: UserContext = Depends(require_permission("sales:read")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesInvoiceRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "customer_id": row.customer_id,
            "sales_order_id": row.sales_order_id,
            "invoice_no": row.invoice_no,
            "status": row.status,
            "items_count": len(row.items),
            "payment_method": row.payment_method,
            "transfer_image_url": row.transfer_image_url,
        }
        for row in service.list_all()
    ]
    return success_response(rows, "sales invoices")


@router.post("/")
def create_sales_invoice(
    payload: SalesInvoicePayload,
    _: UserContext = Depends(require_permission("sales:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesInvoiceRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "invoice_no": row.invoice_no,
            "status": row.status,
            "payment_method": row.payment_method,
            "transfer_image_url": row.transfer_image_url,
        },
        "sales invoice created",
    )


@router.post("/{invoice_id}/post")
def post_sales_invoice(
    invoice_id: str,
    user: UserContext = Depends(require_permission("sales:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SalesInvoiceRuntimeService(session)
    row, journal = service.post(invoice_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "invoice_no": row.invoice_no,
            "status": row.status,
            "journal_entry_id": journal.id,
            "journal_entry_no": journal.entry_no,
        },
        "sales invoice posted",
    )
