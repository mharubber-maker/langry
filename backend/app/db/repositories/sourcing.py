from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.models.request_for_quotations import (
    RequestForQuotationItemModel,
    RequestForQuotationModel,
)
from app.db.models.supplier_quotations import (
    SupplierQuotationAwardModel,
    SupplierQuotationItemModel,
    SupplierQuotationNegotiationRoundItemModel,
    SupplierQuotationNegotiationRoundModel,
    SupplierQuotationModel,
)
from app.modules.request_for_quotations.domain.entities import RequestForQuotation
from app.modules.supplier_quotations.domain.entities import SupplierQuotation
from app.shared.utils import generate_uuid


class SQLAlchemyRequestForQuotationRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, rfq: RequestForQuotation, rfq_no: str) -> RequestForQuotationModel:
        row = RequestForQuotationModel(
            id=generate_uuid(),
            purchase_request_id=rfq.purchase_request_id,
            rfq_no=rfq_no,
            status=rfq.status.value,
            issue_date=None,
        )
        self.session.add(row)
        self.session.flush()

        for item in rfq.items:
            self.session.add(
                RequestForQuotationItemModel(
                    id=generate_uuid(),
                    rfq_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                )
            )
        self.session.flush()
        return row

    def get(self, rfq_id: str) -> RequestForQuotationModel | None:
        stmt = (
            select(RequestForQuotationModel)
            .options(selectinload(RequestForQuotationModel.items))
            .where(RequestForQuotationModel.id == rfq_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[RequestForQuotationModel]:
        stmt = (
            select(RequestForQuotationModel)
            .options(selectinload(RequestForQuotationModel.items))
            .order_by(RequestForQuotationModel.created_at.desc(), RequestForQuotationModel.rfq_no.desc())
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(
        self,
        rfq: RequestForQuotationModel,
        status: str,
        issue_date: datetime | None = None,
    ) -> RequestForQuotationModel:
        rfq.status = status
        if issue_date is not None:
            rfq.issue_date = issue_date
        return rfq


class SQLAlchemySupplierQuotationRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, quotation: SupplierQuotation, quotation_no: str) -> SupplierQuotationModel:
        row = SupplierQuotationModel(
            id=generate_uuid(),
            rfq_id=quotation.rfq_id,
            supplier_id=quotation.supplier_id,
            quotation_no=quotation_no,
            status=quotation.status.value,
            currency_code=quotation.currency_code,
            quoted_date=datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for item in quotation.items:
            self.session.add(
                SupplierQuotationItemModel(
                    id=generate_uuid(),
                    supplier_quotation_id=row.id,
                    product_id=item.product_id,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    lead_time_days=item.lead_time_days,
                )
            )
        self.session.flush()
        return row

    def get(self, quotation_id: str) -> SupplierQuotationModel | None:
        stmt = (
            select(SupplierQuotationModel)
            .options(selectinload(SupplierQuotationModel.items))
            .where(SupplierQuotationModel.id == quotation_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def list_all(self) -> list[SupplierQuotationModel]:
        stmt = (
            select(SupplierQuotationModel)
            .options(selectinload(SupplierQuotationModel.items))
            .order_by(SupplierQuotationModel.quoted_date.desc(), SupplierQuotationModel.quotation_no.desc())
        )
        return list(self.session.execute(stmt).scalars().all())

    def list_by_rfq(self, rfq_id: str) -> list[SupplierQuotationModel]:
        stmt = (
            select(SupplierQuotationModel)
            .options(selectinload(SupplierQuotationModel.items))
            .where(SupplierQuotationModel.rfq_id == rfq_id)
            .order_by(SupplierQuotationModel.quoted_date.asc(), SupplierQuotationModel.quotation_no.asc())
        )
        return list(self.session.execute(stmt).scalars().all())

    def update_status(self, quotation: SupplierQuotationModel, status: str) -> SupplierQuotationModel:
        quotation.status = status
        return quotation

    def replace_items(
        self,
        quotation: SupplierQuotationModel,
        revised_items_by_product: dict[str, dict[str, float | int]],
    ) -> SupplierQuotationModel:
        for item in quotation.items:
            revised = revised_items_by_product[item.product_id]
            item.unit_price = float(revised["unit_price"])
            item.lead_time_days = int(revised["lead_time_days"])
        return quotation


class SQLAlchemySupplierQuotationNegotiationRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def list_rounds(self, quotation_id: str) -> list[SupplierQuotationNegotiationRoundModel]:
        stmt = (
            select(SupplierQuotationNegotiationRoundModel)
            .options(selectinload(SupplierQuotationNegotiationRoundModel.items))
            .where(SupplierQuotationNegotiationRoundModel.supplier_quotation_id == quotation_id)
            .order_by(SupplierQuotationNegotiationRoundModel.round_no.asc())
        )
        return list(self.session.execute(stmt).scalars().all())

    def add_round(
        self,
        *,
        quotation_id: str,
        round_no: int,
        items: list[dict[str, float | int | str]],
        note: str | None,
        negotiated_by: str | None,
    ) -> SupplierQuotationNegotiationRoundModel:
        row = SupplierQuotationNegotiationRoundModel(
            id=generate_uuid(),
            supplier_quotation_id=quotation_id,
            round_no=round_no,
            note=note,
            negotiated_at=datetime.now(UTC),
            negotiated_by=negotiated_by,
        )
        self.session.add(row)
        self.session.flush()

        for item in items:
            self.session.add(
                SupplierQuotationNegotiationRoundItemModel(
                    id=generate_uuid(),
                    negotiation_round_id=row.id,
                    product_id=str(item["product_id"]),
                    unit_price=float(item["unit_price"]),
                    lead_time_days=int(item["lead_time_days"]),
                )
            )
        return row


class SQLAlchemySupplierQuotationAwardRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_by_rfq(self, rfq_id: str) -> SupplierQuotationAwardModel | None:
        stmt = select(SupplierQuotationAwardModel).where(SupplierQuotationAwardModel.rfq_id == rfq_id)
        return self.session.execute(stmt).scalar_one_or_none()

    def get_by_quotation(self, quotation_id: str) -> SupplierQuotationAwardModel | None:
        stmt = select(SupplierQuotationAwardModel).where(
            SupplierQuotationAwardModel.supplier_quotation_id == quotation_id
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def add(
        self,
        *,
        rfq_id: str,
        quotation_id: str,
        price_score: float,
        lead_time_score: float,
        total_score: float,
        award_reason: str | None,
        awarded_by: str | None,
    ) -> SupplierQuotationAwardModel:
        row = SupplierQuotationAwardModel(
            id=generate_uuid(),
            rfq_id=rfq_id,
            supplier_quotation_id=quotation_id,
            price_score=price_score,
            lead_time_score=lead_time_score,
            total_score=total_score,
            award_reason=award_reason,
            awarded_at=datetime.now(UTC),
            awarded_by=awarded_by,
        )
        self.session.add(row)
        self.session.flush()
        return row
