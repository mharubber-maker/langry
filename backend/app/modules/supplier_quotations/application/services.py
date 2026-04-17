from app.shared.enums.document_status import DocumentStatus


class SupplierQuotationWorkflowService:
    def checklist(self) -> list[dict[str, str]]:
        return [
            {"step": "draft", "status": DocumentStatus.DRAFT.value},
            {"step": "negotiation-rounds", "status": DocumentStatus.DRAFT.value},
            {"step": "submit-for-review", "status": DocumentStatus.PENDING_APPROVAL.value},
            {"step": "approve-award", "status": DocumentStatus.APPROVED.value},
            {"step": "comparison-award", "status": DocumentStatus.APPROVED.value},
            {"step": "convert-to-po", "status": DocumentStatus.APPROVED.value},
        ]
