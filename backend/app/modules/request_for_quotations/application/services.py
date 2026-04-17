from app.shared.enums.document_status import DocumentStatus


class RequestForQuotationWorkflowService:
    def checklist(self) -> list[dict[str, str]]:
        return [
            {"step": "draft", "status": DocumentStatus.DRAFT.value},
            {"step": "issue-to-suppliers", "status": DocumentStatus.APPROVED.value},
            {"step": "collect-quotations", "status": DocumentStatus.APPROVED.value},
        ]
