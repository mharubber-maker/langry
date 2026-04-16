from app.core.exceptions import DomainError
from app.db.repositories.commercial import SQLAlchemyPurchaseReceiptRepository
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.modules.accounting.application.runtime import AccountingPostingRuntimeService
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.modules.purchase_receipts.domain.entities import PurchaseReceipt, PurchaseReceiptItem
from app.shared.enums.document_status import DocumentStatus


class PurchaseReceiptRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyPurchaseReceiptRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)
        self.posting_runtime = AccountingPostingRuntimeService(session)

    def create(self, payload: dict):
        receipt = PurchaseReceipt(
            purchase_order_id=payload["purchase_order_id"],
            warehouse_id=payload["warehouse_id"],
            supplier_id=payload["supplier_id"],
        )
        for item in payload["items"]:
            receipt.add_item(PurchaseReceiptItem(**item))

        row = self.repository.add(receipt, receipt_no=generate_document_code("PR"))
        self.status_history.add(build_initial_status_change("PURCHASE_RECEIPT", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def post(self, receipt_id: str, actor_id: str | None = None):
        row = self.repository.get(receipt_id)
        if row is None:
            raise DomainError("Purchase receipt was not found.", code="purchase_receipt_not_found")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft purchase receipts can be posted.", code="invalid_purchase_receipt_state")
        if not row.items:
            raise DomainError("Purchase receipt cannot be posted without items.", code="empty_purchase_receipt")

        total_amount = sum(item.quantity_received * item.unit_cost for item in row.items)
        journal = self.posting_runtime.post_document(
            document_type="PURCHASE_RECEIPT",
            event_code="STOCK_IN",
            source_id=row.id,
            reference=f"JE-{row.receipt_no}",
            amount=total_amount,
        )
        self.repository.update_status(row, DocumentStatus.POSTED.value)
        self.status_history.add(
            build_status_change(
                "PURCHASE_RECEIPT",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.POSTED,
                actor_id=actor_id,
            )
        )
        return row, journal
