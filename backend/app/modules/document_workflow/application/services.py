from app.modules.document_workflow.domain.entities import (
    DocumentNumberSeries,
    DocumentStatusChange,
)
from app.modules.document_workflow.domain.policies import DocumentTransitionPolicy
from app.shared.enums.document_status import DocumentStatus


class DocumentWorkflowService:
    def issue_document_number(self, series: DocumentNumberSeries) -> str:
        return series.reserve_number()

    def change_status(
        self,
        document_type: str,
        document_id: str,
        current_status: DocumentStatus | None,
        target_status: DocumentStatus,
        actor_id: str | None = None,
        reason: str | None = None,
    ) -> DocumentStatusChange:
        DocumentTransitionPolicy.ensure_allowed(current_status, target_status)
        return DocumentStatusChange(
            document_type=document_type,
            document_id=document_id,
            old_status=current_status,
            new_status=target_status,
            changed_by=actor_id,
            reason=reason,
        )
