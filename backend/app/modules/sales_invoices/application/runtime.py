from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemySalesInvoiceRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.modules.accounting.application.runtime import AccountingPostingRuntimeService
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.sales_invoices.domain.entities import SalesInvoice, SalesInvoiceItem
from app.shared.enums.document_status import DocumentStatus


class SalesInvoiceRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemySalesInvoiceRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)
        self.posting_runtime = AccountingPostingRuntimeService(session)

    def create(self, payload: dict):
        invoice = SalesInvoice(
            customer_id=payload["customer_id"],
            sales_order_id=payload.get("sales_order_id"),
            payment_method=payload.get("payment_method"),
            transfer_image_url=payload.get("transfer_image_url"),
        )
        for item in payload["items"]:
            invoice.add_item(SalesInvoiceItem(**item))

        row = self.repository.add(invoice, invoice_no=generate_document_code("SI"))
        self.status_history.add(build_initial_status_change("SALES_INVOICE", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def post(self, invoice_id: str, actor_id: str | None = None):
        row = self.repository.get(invoice_id)
        if row is None:
            raise DomainError("Sales invoice was not found.", code="sales_invoice_not_found")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft sales invoices can be posted.", code="invalid_sales_invoice_state")
        if not row.items:
            raise DomainError("Sales invoice cannot be posted without items.", code="empty_sales_invoice")

        total_amount = sum(item.quantity * item.unit_price for item in row.items)
        journal = self.posting_runtime.post_document(
            document_type="SALES_INVOICE",
            event_code="AR_REVENUE",
            source_id=row.id,
            reference=f"JE-{row.invoice_no}",
            amount=total_amount,
        )
        self.repository.update_status(row, DocumentStatus.POSTED.value)
        self.status_history.add(
            build_status_change(
                "SALES_INVOICE",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.POSTED,
                actor_id=actor_id,
            )
        )
        return row, journal
