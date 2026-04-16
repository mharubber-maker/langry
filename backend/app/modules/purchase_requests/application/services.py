from app.shared.enums.document_status import DocumentStatus


class PurchaseRequestWorkflowService:
    def checklist(self) -> list[dict[str, str]]:
        return [
            {"step": "draft", "status": DocumentStatus.DRAFT.value},
            {"step": "manager-approval", "status": DocumentStatus.PENDING_APPROVAL.value},
            {"step": "convert-to-po", "status": DocumentStatus.APPROVED.value},
            {"step": "receipt-and-posting", "status": DocumentStatus.POSTED.value},
        ]
