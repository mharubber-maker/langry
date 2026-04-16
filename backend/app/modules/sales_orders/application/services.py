from app.shared.enums.document_status import DocumentStatus


class SalesOrderWorkflowService:
    def checklist(self) -> list[dict[str, str]]:
        return [
            {"step": "draft", "status": DocumentStatus.DRAFT.value},
            {"step": "approval", "status": DocumentStatus.PENDING_APPROVAL.value},
            {"step": "allocation", "status": DocumentStatus.APPROVED.value},
            {"step": "invoice-posting", "status": DocumentStatus.POSTED.value},
            {"step": "closure", "status": DocumentStatus.CLOSED.value},
        ]
