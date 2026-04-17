from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.security import UserContext
from app.modules.supplier_quotations.api.schemas import (
    NegotiationRoundPayload,
    SupplierQuotationAwardPayload,
    SupplierQuotationPayload,
)
from app.modules.supplier_quotations.application.runtime import SupplierQuotationRuntimeService
from app.modules.supplier_quotations.application.services import SupplierQuotationWorkflowService

router = APIRouter(prefix="/supplier-quotations", tags=["supplier-quotations"])


@router.get("/workflow")
def get_supplier_quotation_workflow() -> dict:
    return success_response(
        SupplierQuotationWorkflowService().checklist(),
        "supplier quotation workflow",
    )


@router.get("/")
def list_supplier_quotations(
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierQuotationRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "rfq_id": row.rfq_id,
            "supplier_id": row.supplier_id,
            "quotation_no": row.quotation_no,
            "status": row.status,
            "currency_code": row.currency_code,
            "items_count": len(row.items),
        }
        for row in service.list_all()
    ]
    return success_response(rows, "supplier quotations")


@router.post("/rfqs/{rfq_id}")
def create_supplier_quotation(
    rfq_id: str,
    payload: SupplierQuotationPayload,
    _: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierQuotationRuntimeService(session)
    row = service.create_from_rfq(rfq_id, payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "quotation_no": row.quotation_no,
            "status": row.status,
            "supplier_id": row.supplier_id,
        },
        "supplier quotation created",
    )


@router.post("/{quotation_id}/submit")
def submit_supplier_quotation(
    quotation_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierQuotationRuntimeService(session)
    row = service.submit(quotation_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "quotation_no": row.quotation_no,
            "status": row.status,
        },
        "supplier quotation submitted",
    )


@router.post("/{quotation_id}/approve")
def approve_supplier_quotation(
    quotation_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierQuotationRuntimeService(session)
    row = service.approve(quotation_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": row.id,
            "quotation_no": row.quotation_no,
            "status": row.status,
        },
        "supplier quotation approved",
    )


@router.get("/{quotation_id}/negotiation-rounds")
def list_negotiation_rounds(
    quotation_id: str,
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    rows = SupplierQuotationRuntimeService(session).list_negotiation_rounds(quotation_id)
    return success_response(
        [
            {
                "id": row.id,
                "round_no": row.round_no,
                "negotiated_at": row.negotiated_at.isoformat(),
                "negotiated_by": row.negotiated_by,
                "note": row.note,
                "items": [
                    {
                        "product_id": item.product_id,
                        "unit_price": item.unit_price,
                        "lead_time_days": item.lead_time_days,
                    }
                    for item in row.items
                ],
            }
            for row in rows
        ],
        "supplier quotation negotiation rounds",
    )


@router.post("/{quotation_id}/negotiation-rounds")
def create_negotiation_round(
    quotation_id: str,
    payload: NegotiationRoundPayload,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    row = SupplierQuotationRuntimeService(session).record_negotiation_round(
        quotation_id,
        payload.model_dump(),
        actor_id=user.user_id,
    )
    session.commit()
    return success_response(
        {
            "id": row.id,
            "round_no": row.round_no,
            "negotiated_at": row.negotiated_at.isoformat(),
        },
        "negotiation round recorded",
    )


@router.post("/{quotation_id}/award")
def award_supplier_quotation(
    quotation_id: str,
    payload: SupplierQuotationAwardPayload,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    award = SupplierQuotationRuntimeService(session).award(
        quotation_id,
        actor_id=user.user_id,
        reason=payload.reason,
    )
    session.commit()
    return success_response(
        {
            "id": award.id,
            "quotation_id": award.supplier_quotation_id,
            "rfq_id": award.rfq_id,
            "price_score": award.price_score,
            "lead_time_score": award.lead_time_score,
            "total_score": award.total_score,
        },
        "supplier quotation awarded",
    )


@router.post("/{quotation_id}/convert-to-purchase-order")
def convert_supplier_quotation_to_purchase_order(
    quotation_id: str,
    user: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierQuotationRuntimeService(session)
    order = service.convert_to_purchase_order(quotation_id, actor_id=user.user_id)
    session.commit()
    return success_response(
        {
            "id": order.id,
            "supplier_id": order.supplier_id,
            "supplier_quotation_id": order.supplier_quotation_id,
            "purchase_request_id": order.purchase_request_id,
            "order_no": order.order_no,
            "status": order.status,
        },
        "purchase order created from supplier quotation",
    )
