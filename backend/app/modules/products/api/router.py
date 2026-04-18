from fastapi import APIRouter, Depends

from app.api.dependencies import require_permission
from app.api.response import success_response
from app.core.database import get_db_session
from app.db.models.products import ProductModel
from app.modules.master_data_runtime import MasterDataRuntimeService, serialize_model
from app.modules.products.api.schemas import ProductPayload
from app.modules.products.application.services import ProductBlueprintService

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/types")
def get_product_types(
    _: object = Depends(require_permission("master_data:read")),
) -> dict:
    return success_response(ProductBlueprintService().types(), "product types")


@router.get("/")
def list_products(
    _: object = Depends(require_permission("master_data:read")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, ProductModel)
    rows = [
        serialize_model(row, ["id", "sku", "name", "product_type", "default_uom", "is_active"])
        for row in service.list_all()
    ]
    return success_response(rows, "products")


@router.post("/")
def create_product(
    payload: ProductPayload,
    _: object = Depends(require_permission("master_data:write")),
    session=Depends(get_db_session),
) -> dict:
    service = MasterDataRuntimeService(session, ProductModel)
    row = service.create(payload.model_dump())
    session.commit()
    return success_response(
        serialize_model(row, ["id", "sku", "name", "product_type", "default_uom", "is_active"]),
        "product created",
    )
