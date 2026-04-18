from fastapi import APIRouter, Depends
from typing import List

from app.modules.shipping.api import schemas

router = APIRouter(prefix="/shipping", tags=["Shipping"])


@router.get("/orders", response_model=List[schemas.ShippingOrder])
def list_shipping_orders():
    # Placeholder
    return []


@router.post("/orders", response_model=schemas.ShippingOrder)
def create_shipping_order(order: schemas.ShippingOrderCreate):
    # Placeholder
    pass
