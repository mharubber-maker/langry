from datetime import UTC, datetime

from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemyPurchaseRequestRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.db.repositories.sourcing import SQLAlchemyRequestForQuotationRepository
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.request_for_quotations.domain.entities import (
    RequestForQuotation,
    RequestForQuotationItem,
)
from app.shared.enums.document_status import DocumentStatus


class RequestForQuotationRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyRequestForQuotationRepository(session)
        self.purchase_requests = SQLAlchemyPurchaseRequestRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)

    def create_from_purchase_request(self, purchase_request_id: str):
        request = self.purchase_requests.get(purchase_request_id)
        if request is None:
            raise DomainError("Purchase request was not found.", code="purchase_request_not_found")
        if request.status != DocumentStatus.APPROVED.value:
            raise DomainError(
                "Only approved purchase requests can be converted to RFQs.",
                code="invalid_purchase_request_state",
            )

        rfq = RequestForQuotation(purchase_request_id=purchase_request_id)
        for item in request.items:
            rfq.add_item(RequestForQuotationItem(product_id=item.product_id, quantity=item.quantity))

        row = self.repository.add(rfq, rfq_no=generate_document_code("RFQ"))
        self.status_history.add(build_initial_status_change("RFQ", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def get(self, rfq_id: str):
        row = self.repository.get(rfq_id)
        if row is None:
            raise DomainError("RFQ was not found.", code="rfq_not_found")
        return row

    def issue(self, rfq_id: str, actor_id: str | None = None):
        row = self.get(rfq_id)
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft RFQs can be issued.", code="invalid_rfq_state")
        if not row.items:
            raise DomainError("RFQ cannot be issued without items.", code="empty_rfq")

        self.repository.update_status(
            row,
            DocumentStatus.APPROVED.value,
            issue_date=datetime.now(UTC),
        )
        self.status_history.add(
            build_status_change(
                "RFQ",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.APPROVED,
                actor_id=actor_id,
            )
        )
        return row
