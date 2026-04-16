from datetime import UTC, datetime
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.models.inventory import (
    StockTransferItemModel,
    StockTransferModel,
)
from app.modules.inventory.domain.entities import StockTransfer


class SQLAlchemyStockTransferRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, transfer: StockTransfer, transfer_date: datetime | None = None) -> StockTransferModel:
        row = StockTransferModel(
            id=str(uuid4()),
            transfer_no=transfer.reference,
            from_warehouse_id=transfer.from_warehouse_id,
            to_warehouse_id=transfer.to_warehouse_id,
            status=transfer.status.value,
            transfer_date=transfer_date or datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in transfer.items:
            self.session.add(
                StockTransferItemModel(
                    id=str(uuid4()),
                    stock_transfer_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                )
            )

        return row

    def get(self, transfer_id: str) -> StockTransferModel | None:
        stmt = (
            select(StockTransferModel)
            .options(selectinload(StockTransferModel.items))
            .where(StockTransferModel.id == transfer_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()
