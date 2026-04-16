from fastapi import APIRouter, Depends, Query

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.core.exceptions import DomainError
from app.core.security import UserContext
from app.modules.supplier_pricing.api.schemas import SupplierProductPricePayload
from app.modules.supplier_pricing.application.runtime import SupplierPricingRuntimeService

router = APIRouter(prefix="/supplier-prices", tags=["supplier-prices"])


@router.get("/")
def list_supplier_prices(
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierPricingRuntimeService(session)
    rows = [
        {
            "id": row.id,
            "supplier_id": row.supplier_id,
            "product_id": row.product_id,
            "unit_price": row.unit_price,
            "currency_code": row.currency_code,
            "minimum_order_qty": row.minimum_order_qty,
            "lead_time_days": row.lead_time_days,
            "is_active": row.is_active,
        }
        for row in service.list_active()
    ]
    return success_response(rows, "supplier prices")


@router.post("/")
def create_supplier_price(
    payload: SupplierProductPricePayload,
    _: UserContext = Depends(require_permission("purchasing:write")),
    session=Depends(get_db_session),
) -> dict:
    service = SupplierPricingRuntimeService(session)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        {
            "id": row.id,
            "supplier_id": row.supplier_id,
            "product_id": row.product_id,
            "unit_price": row.unit_price,
            "currency_code": row.currency_code,
        },
        "supplier price created",
    )


@router.get("/recommend")
def recommend_supplier(
    product_id: list[str] = Query(default=[]),
    quantity: list[float] = Query(default=[]),
    _: UserContext = Depends(require_permission("purchasing:read")),
    session=Depends(get_db_session),
) -> dict:
    if len(product_id) != len(quantity):
        raise DomainError(
            "product_id and quantity must have the same length.",
            code="invalid_supplier_recommendation_query",
        )

    items = [
        {"product_id": product, "quantity": qty}
        for product, qty in zip(product_id, quantity, strict=True)
    ]
    service = SupplierPricingRuntimeService(session)
    decision = service.recommend_supplier(items)
    return success_response(
        {
            "supplier_id": decision.supplier_id,
            "currency_code": decision.currency_code,
            "total_amount": decision.total_amount,
            "max_lead_time_days": decision.max_lead_time_days,
            "quotes": [
                {
                    "product_id": quote.product_id,
                    "quantity": quote.quantity,
                    "unit_price": quote.unit_price,
                    "line_total": quote.line_total,
                    "lead_time_days": quote.lead_time_days,
                }
                for quote in decision.quotes
            ],
        },
        "supplier recommendation",
    )
