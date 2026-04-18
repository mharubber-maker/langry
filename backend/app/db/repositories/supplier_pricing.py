from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.supplier_pricing import SupplierProductPriceModel
from app.modules.supplier_pricing.domain.entities import SupplierProductPrice
from app.shared.utils import generate_uuid


class SQLAlchemySupplierProductPriceRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, price: SupplierProductPrice) -> SupplierProductPriceModel:
        row = SupplierProductPriceModel(
            id=generate_uuid(),
            supplier_id=price.supplier_id,
            product_id=price.product_id,
            unit_price=price.unit_price,
            currency_code=price.currency_code,
            minimum_order_qty=price.minimum_order_qty,
            lead_time_days=price.lead_time_days,
            is_active=price.is_active,
            valid_from=price.valid_from,
            valid_to=price.valid_to,
            note=price.note,
        )
        self.session.add(row)
        self.session.flush()
        return row

    def list_active(self) -> list[SupplierProductPriceModel]:
        stmt = (
            select(SupplierProductPriceModel)
            .where(SupplierProductPriceModel.is_active.is_(True))
            .order_by(
                SupplierProductPriceModel.product_id.asc(),
                SupplierProductPriceModel.unit_price.asc(),
                SupplierProductPriceModel.supplier_id.asc(),
            )
        )
        return list(self.session.execute(stmt).scalars().all())

    def find_active_prices(
        self,
        *,
        product_ids: list[str],
        supplier_id: str | None = None,
        as_of: datetime | None = None,
    ) -> list[SupplierProductPriceModel]:
        if not product_ids:
            return []

        reference_time = as_of or datetime.now(UTC)
        stmt = (
            select(SupplierProductPriceModel)
            .where(SupplierProductPriceModel.product_id.in_(product_ids))
            .where(SupplierProductPriceModel.is_active.is_(True))
            .where(
                (SupplierProductPriceModel.valid_from.is_(None))
                | (SupplierProductPriceModel.valid_from <= reference_time)
            )
            .where(
                (SupplierProductPriceModel.valid_to.is_(None))
                | (SupplierProductPriceModel.valid_to >= reference_time)
            )
            .order_by(
                SupplierProductPriceModel.product_id.asc(),
                SupplierProductPriceModel.unit_price.asc(),
                SupplierProductPriceModel.lead_time_days.asc(),
            )
        )
        if supplier_id is not None:
            stmt = stmt.where(SupplierProductPriceModel.supplier_id == supplier_id)
        return list(self.session.execute(stmt).scalars().all())
